"""
Leo rover SLAM only launcher with manual user control

Starts:
- Gazebo
- Rviz2
- Controller GUI
- SLAM toolbox
"""

import os

from launch import LaunchDescription

from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, TimerAction, LogInfo
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from pathlib import Path

def generate_launch_description():

	#package paths
	leo_sim_share = Path(get_package_share_directory("leo_navigation_sim"))
	slam_share = Path(get_package_share_directory("slam_toolbox"))

	#launch files
	gazebo_launch_file = (leo_sim_share / "launch" / "leo_gz_lidar.launch.py")

	#config files
	slam_params_file = (leo_sim_share / "config" / "slam_params.yaml")

	#launch args
	use_sim_time = LaunchConfiguration("use_sim_time")

	declare_sim_time = DeclareLaunchArgument("use_sim_time",
						default_value="true",
						description="Use gazebo sim clock")

	#Gazebo
	gazebo = IncludeLaunchDescription(
		PythonLaunchDescriptionSource(
		str(gazebo_launch_file)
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
				"use_sim_time": use_sim_time,
			}
		],
		arguments=["-d", os.path.join(leo_sim_share, "config", "leo_slam_sim.rviz")]
	)

	#Controller GUI
	gui_controller=Node(
		package="gui_controller_leo",
		executable="gui_controller",
		name="gui_controller",
		output="screen",
	)

	#SLAM toolbox
	slam_toolbox=IncludeLaunchDescription(
		PythonLaunchDescriptionSource(
			str(
				slam_share
				/ "launch"
				/ "online_async_launch.py"
			)
		),
		launch_arguments={
			"use_sim_time": use_sim_time,
			"slam_params_file": str(slam_params_file),
		}.items()
	)

	#Delay nodes (other than gazebo) to allow gazebo to initialise
	#Probably not necessary but have had some weird issues in the past and this fixes them
	#Note this isn't waiting for gazebo to be ready, instead simply waiting 5 seconds and assuming gazebo will be ready. Ugly but works

	delayed_nodes = TimerAction(
		period=5.0,
		actions=[
			rviz,
			gui_controller,
			slam_toolbox,
		],
	)

	return LaunchDescription(
		[
			declare_sim_time,
			LogInfo(msg="Starting Leo Rover SLAM simulation..."),
			gazebo,
			delayed_nodes,
		]
	)
