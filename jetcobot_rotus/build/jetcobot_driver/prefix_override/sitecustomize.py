import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/jetcobot/CJ_ws/jetcobot_rotus/install/jetcobot_driver'
