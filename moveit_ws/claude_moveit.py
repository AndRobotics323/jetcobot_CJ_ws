import rclpy
from rclpy.node import Node
from moveit_msgs.srv import GetPositionIK
from moveit_msgs.msg import PositionIKRequest
from geometry_msgs.msg import PoseStamped
from sensor_msgs.msg import JointState
from pymycobot.mycobot import MyCobot
import math

# from tf_transformations import quaternion_from_euler



class IKServiceClient(Node):
    def __init__(self, port="/dev/ttyJETCOBOT", baudrate=1000000):
        super().__init__('ik_service_client')

        # pymycobot 연결
        self.mc = MyCobot(port, baudrate)

        # IK 서비스 클라이언트 생성
        self.ik_client = self.create_client(GetPositionIK, 'compute_ik')
        while not self.ik_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('IK service not available, waiting...')

    def get_current_joint_state(self):
        """pymycobot에서 현재 관절 값을 읽어서 JointState 메시지로 변환"""
        angles_deg = self.mc.get_angles()  # degree list
        if not angles_deg or len(angles_deg) < 6:
            raise RuntimeError("로봇 관절 값을 읽을 수 없습니다.")

        joint_state = JointState()
        joint_state.name = [
            '1_Joint', '2_Joint', '3_Joint',
            '4_Joint', '5_Joint', '6_Joint'
        ]
        joint_state.position = [math.radians(a) for a in angles_deg]

        print(f"Current joint angles (rad): {joint_state.position}")
        return joint_state

    # ------------------ 변경된 부분: 좌표를 m 단위로 변환 ------------------
    def get_current_coords_m(self):
        """현재 엔드이펙터 좌표를 m 단위로 반환"""
        coords_mm = self.mc.get_coords()  # mm 단위
        if not coords_mm or len(coords_mm) < 3:
            raise RuntimeError("로봇 좌표를 읽을 수 없습니다.")
        return [c / 1000.0 for c in coords_mm[:3]]  # m 단위로 변환
    # -------------------------------------------------------------------

    def compute_ik(self, target_pose, group_name="arm_group"):
        """IK 계산"""
        # 현재 관절 상태 가져오기
        current_joint_state = self.get_current_joint_state()

        # IK 요청 생성
        ik_request = PositionIKRequest()
        ik_request.group_name = group_name
        ik_request.pose_stamped = target_pose
        ik_request.timeout.sec = 5
        # ik_request.avoid_collisions = False  # ------------------ 변경: 테스트용 False
        ik_request.avoid_collisions = True  # ------------------ 변경: 테스트용 False

        ik_request.robot_state.joint_state = current_joint_state  # 현재 로봇 상태 추가

        request = GetPositionIK.Request()
        request.ik_request = ik_request

        future = self.ik_client.call_async(request)
        rclpy.spin_until_future_complete(self, future)

        print("IK service call completed.")
        if future.result() is not None:
            response = future.result()
            if response.error_code.val == response.error_code.SUCCESS:
                joint_values = response.solution.joint_state.position
                joint_names = response.solution.joint_state.name
                return dict(zip(joint_names, joint_values))
            else:
                self.get_logger().error(f"IK failed with error code: {response.error_code.val}")
                return None
        else:
            self.get_logger().error("Failed to call IK service")
            return None

def main():
    rclpy.init()
    ik_client = IKServiceClient(port="/dev/ttyJETCOBOT", baudrate=1000000)


    # ------------------ 변경된 부분: 현재 좌표 기반으로 안전하게 목표 포즈 생성 ------------------
    current_coords = ik_client.get_current_coords_m()
    target_x = current_coords[0] + 0.02  # X축 +2cm
    target_y = current_coords[1]         # Y축 그대로
    target_z = current_coords[2] + 0.02  # Z축 +2cm
    # -------------------------------------------------------------------

    target_pose = PoseStamped()
    target_pose.header.frame_id = "base_link"
    target_pose.header.stamp = ik_client.get_clock().now().to_msg()
    target_pose.pose.position.x = target_x
    target_pose.pose.position.y = target_y
    target_pose.pose.position.z = target_z

    # ------------------ 변경된 부분: orientation 고정 (회전 없음) ------------------
    target_pose.pose.orientation.x = 0.0
    target_pose.pose.orientation.y = 0.0
    target_pose.pose.orientation.z = 0.0
    target_pose.pose.orientation.w = 1.0
    # -------------------------------------------------------------------

    joint_solution = ik_client.compute_ik(target_pose)
    if joint_solution:
        print("Joint solution:")
        for name, value in joint_solution.items():
            print(f"  {name}: {value:.4f} rad")
    else:
        print("IK 계산 실패")


    # # 목표 포즈 설정
    # target_pose = PoseStamped()
    # target_pose.header.frame_id = "base_link"
    # target_pose.header.stamp = ik_client.get_clock().now().to_msg()
    # target_pose.pose.position.x = 0.03
    # target_pose.pose.position.y = 0.01
    # target_pose.pose.position.z = 0.04


    # target_pose.pose.orientation.x = 0.0
    # target_pose.pose.orientation.y = 0.0
    # target_pose.pose.orientation.z = 0.0
    # target_pose.pose.orientation.w = 1.0


    # joint_solution = ik_client.compute_ik(target_pose)
    # if joint_solution:
    #     print("Joint solution:")
    #     for name, value in joint_solution.items():
    #         print(f"  {name}: {value:.4f} rad")

    rclpy.shutdown()

if __name__ == '__main__':
    main()
