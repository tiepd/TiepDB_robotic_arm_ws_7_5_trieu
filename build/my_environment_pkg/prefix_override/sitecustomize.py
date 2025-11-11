import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/tiepdb/TiepDB_robotic_arm_ws_7_5_trieu/install/my_environment_pkg'
