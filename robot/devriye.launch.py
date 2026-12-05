import os
from launch.actions import ExecuteProcess, IncludeLaunchDescription
from launch import LaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

ROBOT_LAUNCH_YOLU = os.path.expanduser('~/robotik/robot/robot_baslat.launch.py')
DEVRIYE_YOLU = os.path.expanduser('~/robotik/robot/gazebo_devriye.py')

def generate_launch_description():
    return LaunchDescription([
        IncludeLaunchDescription(
        PythonLaunchDescriptionSource(ROBOT_LAUNCH_YOLU)
    ),

    ExecuteProcess(
            cmd=['python3', '-u', DEVRIYE_YOLU],
            output='screen'
                
    ),

    ])