import os
from launch import LaunchDescription
from launch.actions import ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

ROBOT_LAUNCH_YOLU = os.path.expanduser('~/robotik/robot/robot_baslat.launch.py')
SENSOR_YOLU = os.path.expanduser('~/robotik/park/park_sensoru.py')
UYARI_YOLU = os.path.expanduser('~/robotik/park/park_uyari.py')
KLAVYE_YOLU = os.path.expanduser('~/robotik/park/klavye_surucu.py')

def generate_launch_description():
    return LaunchDescription([
        IncludeLaunchDescription(
        PythonLaunchDescriptionSource(ROBOT_LAUNCH_YOLU)
    ),
    
    ExecuteProcess(
        cmd=['python3', '-u', SENSOR_YOLU],
            
    ),
    ExecuteProcess(
        cmd=['python3', '-u', UYARI_YOLU],
        output='screen'
    ),
    ExecuteProcess(
        cmd=['xterm', '-e', 'python3', KLAVYE_YOLU],
    )
    ])