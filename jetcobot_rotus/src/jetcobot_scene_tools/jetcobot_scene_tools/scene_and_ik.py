#!/usr/bin/env python3
import math, time, yaml, os
import rclpy
from rclpy.node import Node
from builtin_interfaces.msg import Duration
from geometry_msgs.msg import Pose, PoseStamped
from moveit_msgs.msg import PlanningScene, CollisionObject, PositionIKRequest
from moveit_msgs.srv import GetPositionIK
from shape_msgs.msg import SolidPrimitive

def yaw_to_quat(yaw_rad: float):
    from math import sin, cos
    qz = math.sin(yaw_rad/2.0)
    qw = math.cos(yaw_rad/2.0)
    o = Pose().orientation; o.z = qz; o.w = qw
    return o

class SceneAndIK(Node):
    def __init__(self):
        super().__init__('scene_and_ik')

        # 기본값 선언
        self.declare_parameter('world_frame', 'dummy')
        self.declare_parameter('shelf_width', 0.60)
        self.declare_parameter('shelf_depth', 0.30)
        self.declare_parameter('shelf_thickness', 0.03)
        self.declare_parameter('shelf_heights', [0.01, 0.175, 0.34])
        self.declare_parameter('shelf_origin', [0.45, 0.0, 0.0])
        self.declare_parameter('shelf_yaw_deg', 0.0)

        self.world_frame   = self.get_parameter('world_frame').value
        self.shelf_width   = float(self.get_parameter('shelf_width').value)
        self.shelf_depth   = float(self.get_parameter('shelf_depth').value)
        self.shelf_thk     = float(self.get_parameter('shelf_thickness').value)
        self.shelf_heights = list(self.get_parameter('shelf_heights').value)
        self.ox, self.oy, self.oz = [float(v) for v in self.get_parameter('shelf_origin').value]
        self.yaw_deg       = float(self.get_parameter('shelf_yaw_deg').value)

        self.scene_pub = self.create_publisher(PlanningScene, 'planning_scene', 10)

        self.ik_client = self.create_client(GetPositionIK, '/compute_ik')
        self.get_logger().info('Waiting /compute_ik ...')
        self.ik_client.wait_for_service()
        self.get_logger().info('IK service is ready.')

        self.add_environment()
        time.sleep(0.4)
        self.solve_ik_example()

    def add_environment(self):
        scene = PlanningScene(); scene.is_diff = True
        objs = []

        # 바닥 (옵션)
        floor = CollisionObject()
        floor.header.frame_id = self.world_frame; floor.id = 'floor'
        p = SolidPrimitive(); p.type = SolidPrimitive.BOX; p.dimensions = [2.0, 2.0, 0.02]
        pose = Pose(); pose.position.z = -0.01; pose.orientation.w = 1.0
        floor.primitives = [p]; floor.primitive_poses = [pose]; floor.operation = CollisionObject.ADD
        objs.append(floor)

        # 선반 보드들(아랫판/중간/윗판) - 중심 높이 리스트 사용
        for i, zc in enumerate(self.shelf_heights, start=1):
            co = CollisionObject(); co.header.frame_id = self.world_frame; co.id = f'shelf_board_{i}'
            prim = SolidPrimitive(); prim.type = SolidPrimitive.BOX
            prim.dimensions = [self.shelf_width, self.shelf_depth, self.shelf_thk]
            pose = Pose()
            pose.position.x = self.ox; pose.position.y = self.oy
            pose.position.z = zc  # 필요 시 oz 오프셋 더하려면: self.oz + zc
            pose.orientation = yaw_to_quat(math.radians(self.yaw_deg))
            co.primitives = [prim]; co.primitive_poses = [pose]; co.operation = CollisionObject.ADD
            objs.append(co)

        scene.world.collision_objects = objs
        self.scene_pub.publish(scene)
        self.get_logger().info(f'Published {len(objs)} collision objects.')

    def solve_ik_example(self):
        # 예시 목표 포즈: 선반 앞쪽 중앙 근처
        target = PoseStamped()
        target.header.frame_id = self.world_frame
        target.pose.position.x = self.ox - 0.05
        target.pose.position.y = self.oy
        target.pose.position.z = self.shelf_heights[1] + 0.05
        target.pose.orientation.w = 1.0

        req = GetPositionIK.Request()
        req.ik_request = PositionIKRequest()
        req.ik_request.group_name = 'arm_group'  # SRDF의 팔 그룹명에 맞춰 필요시 수정
        req.ik_request.pose_stamped = target
        req.ik_request.avoid_collisions = True
        req.ik_request.timeout = Duration(sec=1)

        f = self.ik_client.call_async(req)
        rclpy.spin_until_future_complete(self, f)
        res = f.result()
        if not res:
            self.get_logger().error('IK call failed (no response)')
            return
        if res.error_code.val != res.error_code.SUCCESS:
            self.get_logger().warn(f'IK failed: code={res.error_code.val}')
            return

        names = list(res.solution.joint_state.name)
        positions = list(res.solution.joint_state.position)  # radians
        self.get_logger().info('=== IK (rad) ===')
        for n, v in zip(names, positions):
            self.get_logger().info(f'{n}: {v:.6f}')

def main():
    rclpy.init()
    node = SceneAndIK()
    rclpy.spin_once(node, timeout_sec=0.1)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
