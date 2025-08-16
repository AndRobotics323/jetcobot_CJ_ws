
import time, math, sys, os, yaml
from ament_index_python.packages import get_package_share_directory

from ruckig import Ruckig, InputParameter, OutputParameter
from pymycobot.mycobot280 import MyCobot280
from pymycobot.genre import Angle, Coord


# original_send_coords = None
original_send_angles = None
dof = 6

def load_yaml(rel):
    # pkg_share = get_package_share_directory('jetcobot_ruckig_test')
    with open(os.path.join( 'config', rel), 'r') as f:
        return yaml.safe_load(f)


def apply_ruckig_patch(mc):
    # global original_send_angles
    # original_send_angles = mc.send_angles  # 원본 백업

    limits = load_yaml('limits.yaml')
    max_vel  = [float(x) for x in limits['max_velocity']]
    max_acc  = [float(x) for x in limits['max_acceleration']]
    max_jerk = [float(x) for x in limits['max_jerk']]


    otg = Ruckig(6, 0.01)  # 제어 주기 50ms


    def ruckig_send_angles(angles, speed=20):

        def deg2rad(lst): return [math.radians(a) for a in lst]
        def rad2deg(lst): return [math.degrees(a) for a in lst]

        current = mc.get_angles()
        target = angles
        
        ip = InputParameter(dof)
        op = OutputParameter(dof)

        ip.current_position = deg2rad(current)
        print(ip.current_position)
        ip.target_position = deg2rad(target)
        print(ip.target_position)

        ip.current_velocity     = [0.0]*dof
        ip.current_acceleration = [0.0]*dof
        ip.max_velocity, ip.max_acceleration, ip.max_jerk = max_vel, max_acc, max_jerk

        # inp.max_velocity = [math.radians(speed)] * 6
        # inp.max_acceleration = [math.radians(speed * 2)] * 6

        print_counter = 0

        while True:
            result = otg.update(ip, op)
            # 반드시 원본 호출
            mc.send_angles(rad2deg(op.new_position), max(speed, 30) )
            ip.current_position     = op.new_position
            ip.current_velocity     = op.new_velocity
            ip.current_acceleration = op.new_acceleration

            # 10회마다 한 번만 출력
            print_counter += 1
            if print_counter % 10 == 0:
                print([round(math.degrees(a),2) for a in ip.current_position])

            if result == 1:
                print('target point reached ')
                break

            time.sleep(0.01)  # 50ms 간격


    mc.new_send_angles = ruckig_send_angles



mc = MyCobot280('/dev/ttyJETCOBOT', 1000000)
apply_ruckig_patch(mc)


mc.send_angles([0,0,0,0,0,0], 10)

time.sleep(2)
print("로봇 위치 초기화.")
mc.new_send_angles([15,15,15,15,15,15], 50)



# mc.thread_lock = True
# print("로봇이 연결되었습니다.")