"""
Leo Rover Autonomous Navigation Simulation

Starts:
- Gazebo
- Nav2
- Rviz2
"""

from pathlib import Path
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, TimerAction, LogInfo
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    #package paths
    leo_sim_share = Path(get_package_share_directory("leo_navigation_sim"))

    #launch files
    gazebo_launch_file = (leo_sim_share / "launch" / "leo_gz_lidar.launch.py")
    navigation_launch_file = (leo_sim_share / "launch" / "navigation.launch.py")

    #config files

    #Gazebo
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            str(gazebo_launch_file)
        ),
    )

    #Navigation
    navigation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            str(navigation_launch_file)
        ),
    )

    #Rviz2
    rviz = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="screen",
        parameters=[
            {
                "use_sim_time": True,
            }
        ],
    )

    #Delay nodes (other than gazebo) to allow gazebo to initialise
	#Probably not necessary but have had some weird issues in the past and this fixes them
	#Note this isn't waiting for gazebo to be ready, instead simply waiting 5 seconds and assuming gazebo will be ready. Ugly but works

    delayed_nodes = TimerAction(
		period=5.0,
		actions=[
			rviz,
            navigation,
		],
	)

    return LaunchDescription([
        LogInfo(msg="Starting Leo Rover autonomous navigation..."),
        gazebo,
        delayed_nodes,
    ])
