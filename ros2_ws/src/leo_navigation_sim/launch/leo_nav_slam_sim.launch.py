import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch import LaunchDescription

def generate_launch_description():

	#find package
	pkg_navigation_sim = get_package_share_directory(
		"leo_navigation_sim"
	)

	pkg_nav2_bringup = get_package_share_directory(
		"nav2_bringup"
	)

	pkg_slam_toolbox = get_package_share_directory(
		"slam_toolbox"
	)

	#config files

	nav2_params = os.path.join(
		pkg_navigation_sim,
		"config",
		"nav2_params.yaml"
	)

	slam_params = os.path.join(
		pkg_navigation_sim,
		"config",
		"slam_params.yaml"
	)

	#set up toggling using simulation time as an argument
	use_sim_time = LaunchConfiguration("use_sim_time")

	declare_sim_time = DeclareLaunchArgument(
		"use_sim_time",
		default_value="true",
		description="Use Gazebo simulation time"
	)

	gazebo = IncludeLaunchDescription(
		PythonLaunchDescriptionSource(
		str(pkg_navigation_sim) + "/launch/leo_gz_lidar.launch.py"
		),
	)

	slam_toolbox = IncludeLaunchDescription(
    PythonLaunchDescriptionSource(
        os.path.join(
            pkg_slam_toolbox,
            "launch",
            "online_async_launch.py"
        )
    ),
    launch_arguments={
        "use_sim_time": use_sim_time,
        "slam_params_file": slam_params,
        "autostart": "true",
        "use_lifecycle_manager": "false",
    }.items()
	)

	#launch NAV2
	nav2 = IncludeLaunchDescription(

		PythonLaunchDescriptionSource(
			os.path.join(
				pkg_nav2_bringup,
				"launch",
				"bringup_launch.py"
			)
		),

		launch_arguments={
			"use_sim_time": use_sim_time,
			"params_file": nav2_params,
			"autostart": "true",
			"slam": "False", #use SLAM through SLAM toolbox, not the inbuilt nav2 SLAM
			"use_localization": "False", #do not start AMCL
			"use_composition": "False", #do not start Map Server
		}.items()
	)

	rviz = Node(
		package="rviz2",
		executable="rviz2",
		name="rviz2",
		output="screen",
		parameters=[{"use_sim_time": use_sim_time}],
		arguments=["-d", os.path.join(pkg_navigation_sim, "config", "leo_auto_nav.rviz")],
	)

	delayed_nodes = TimerAction(
		period=5.0,
		actions=[
			slam_toolbox,
			rviz,
			nav2,
		],
	)
	return LaunchDescription([
		declare_sim_time,
		gazebo,
		delayed_nodes,
	])
