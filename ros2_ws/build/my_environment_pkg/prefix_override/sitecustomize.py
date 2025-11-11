import sys
if sys.prefix == '/home/tiepdb/venvs/rosrl':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/tiepdb/TiepDB_robotic_arm_ws_7_5_trieu/ros2_ws/install/my_environment_pkg'
