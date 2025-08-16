import rclpy
from rclpy.node import Node
from moveit_msgs.srv import GetPositionIK
from geometry_msgs.msg import PoseStamped

from moveit_msgs.msg import RobotState
from sensor_msgs.msg import JointState

from pymycobot import MyCobot
from ruckig import Ruckig, InputParameter, OutputParameter
import time
import numpy as np

degree_per_rad = 180.0 / 3.14159265359
num_joints = 6


class MoveItRuckigController(Node):
    def __init__(self):
        super().__init__('moveit_ruckig_controller')
        # MoveIt IK 서비스 클라이언트 생성
        self.ik_client = self.create_client(GetPositionIK, 'compute_ik')
        while not self.ik_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for IK service...')
        # pymycobot 초기화
        self.mc = MyCobot('/dev/ttyJETCOBOT', 1000000)
        # ruckig 초기화 (6 DOF, 10ms 주기)
        self.ruckig = Ruckig(num_joints, 0.01)

        print('init 됨')

    def move_to_pose(self, target_pose: PoseStamped):


        # 현재 로봇 상태 설정
        robot_state = RobotState()
        joint_names = ['1_Joint','2_Joint','3_Joint','4_Joint','5_Joint','6_Joint']  # URDF joint 순서
        robot_state.joint_state = JointState()
        robot_state.joint_state.name = joint_names

        # MyCobot에서 현재 각도를 라디안으로 받기
        current_angles = self.mc.get_radians()  # [rad, rad, ...] 길이 6
        if isinstance(current_angles, (int, float)):
            # 단일 값이면 6개로 복제
            current_angles = [current_angles] * 6

        robot_state.joint_state.position = current_angles


        # IK 요청 생성
        req = GetPositionIK.Request()
        req.ik_request.pose_stamped = target_pose
        req.ik_request.group_name = 'arm_group'
        req.ik_request.robot_state = robot_state


        # IK 서비스 호출
        future = self.ik_client.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        if not future.result():
            self.get_logger().error('IK service failed')
            return
        

        print('moveit한테 IK 요청 보내고 받음')

        # IK 결과 joint angles (라디안)
        joint_angles = future.result().solution.joint_state.position
        # joint_angles = np.array(future.result().solution.joint_state.position, dtype=np.float64)


        print('joint angles:', joint_angles)
        # 현재 각도 읽기 (degree)
        current_angles_deg = self.mc.get_angles()

        if isinstance(current_angles_deg, int):
            current_angles_deg = [current_angles_deg] * num_joints
        current_angles_deg = np.array(current_angles_deg, dtype=np.float64)


        # 각도 → 라디안 변환
        current_angles_rad = [angle * 3.14159265359 / 180.0 for angle in current_angles_deg]
        # ruckig 입력/출력 파라미터 생성
        inp = InputParameter(num_joints)
        out = OutputParameter(num_joints)
        # 현재 상태 세팅 (rad, rad/s, rad/s²)
        inp.current_position = current_angles_rad
        inp.current_velocity = [0.0] * num_joints
        inp.current_acceleration = [0.0] * num_joints
        # 목표 상태 세팅 (rad)
        inp.target_position = list(joint_angles)
        inp.target_velocity = [0.0] * num_joints
        inp.target_acceleration = [0.0] * num_joints

        print('ruckig 쓰기 전')


        # 궤적 실행 루프
        while True:
            result = self.ruckig.update(inp, out)

            next_positions = out.new_position  # rad
            angles_deg = [pos * degree_per_rad for pos in next_positions]
            
            # if len(out.new_position) != num_joints:
            #     print("ERROR: out.new_position length mismatch")
            #     break

            # next_positions = np.array(out.new_position, dtype=np.float64)
            # angles_deg = (next_positions * degree_per_rad).tolist()
            
            
            
            self.mc.send_angles(angles_deg, speed=50)
            if result == 1:  # 궤적 완료
                break
            # 다음 사이클 상태 갱신
            inp.current_position = out.new_position
            inp.current_velocity = out.new_velocity
            inp.current_acceleration = out.new_acceleration


            # inp.current_position = next_positions.tolist()
            # inp.current_velocity = np.array(out.new_velocity, dtype=np.float64).tolist()
            # inp.current_acceleration = np.array(out.new_acceleration, dtype=np.float64).tolist()

            time.sleep(0.01)

        print('ruckig 궤적 완료')




def main(args=None):



    rclpy.init(args=args)
    node = MoveItRuckigController()
    # 목표 PoseStamped 직접 작성 (예시)
    pose = PoseStamped()
    pose.header.frame_id = "base_link"
    pose.pose.position.x = 0.3
    pose.pose.position.y = 0.0
    pose.pose.position.z = 0.3
    pose.pose.orientation.x = 0.0
    pose.pose.orientation.y = 0.0
    pose.pose.orientation.z = 0.0
    pose.pose.orientation.w = 1.0


    node.mc.send_angles([0, 0, 0, 0, 0, 0], speed=20)  # 초기화

    node.move_to_pose(pose)
    rclpy.shutdown()
if __name__ == "__main__":


    # robot = RobotCommander()
    # print(robot.get_joint_names('arm_group'))
    

    main()

