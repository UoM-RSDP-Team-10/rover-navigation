"""
Leo Rover Autonomous Navigation Simulation

Starts:
- Gazebo
- Nav2
- Rviz2
"""

import os
from pathlib import Path
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, TimerAction, LogInfo
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    #package paths
    leo_sim_share = Path(get_package_share_directory("leo_navigation_sim"))
    pkg_nav2_bringup = get_package_share_directory(
		"nav2_bringup"
	)

    #launch files
    gazebo_launch_file = (leo_sim_share / "launch" / "leo_gz_lidar.launch.py")

    #config files
    nav2_params = os.path.join(
		leo_sim_share,
		"config",
		"nav2_params.yaml"
	)

    #Gazebo
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            str(gazebo_launch_file)
        ),
    )
    use_sim_time = LaunchConfiguration("use_sim_time")

    declare_sim_time = DeclareLaunchArgument(
		"use_sim_time",
		default_value="true",
		description="Use Gazebo simulation time"
	)
    map_file = str(
    leo_sim_share / "maps" / "leo_flat_obstacle_map.yaml"
    )

    #Navigation
    nav2 = IncludeLaunchDescription(

		PythonLaunchDescriptionSource(
			os.path.join(
				pkg_nav2_bringup,
				"launch",
				"bringup_launch.py"
			)
		),

		launch_arguments={
            "map": map_file,
			"use_sim_time": use_sim_time,
			"params_file": nav2_params,
			"autostart": "true",
			"slam": "False",
			"use_localization": "True",
			"use_composition": "False",
		}.items()
	)

    #Rviz2
    rviz = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="screen",
        parameters=[
            {
                "use_sim_time": use_sim_time,
            }
        ],
        arguments=["-d", os.path.join(leo_sim_share, "config", "leo_nav_sim.rviz")]
    )

    #Delay nodes (other than gazebo) to allow gazebo to initialise
	#Probably not necessary but have had some weird issues in the past and this fixes them
	#Note this isn't waiting for gazebo to be ready, instead simply waiting 5 seconds and assuming gazebo will be ready. Ugly but works

    delayed_nodes = TimerAction(
		period=5.0,
		actions=[
			rviz,
            nav2,
		],
	)

    return LaunchDescription([
        LogInfo(msg="Starting Leo Rover autonomous navigation..."),
        declare_sim_time,
        gazebo,
        delayed_nodes,
    ])
