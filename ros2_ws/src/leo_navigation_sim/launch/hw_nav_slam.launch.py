import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch import LaunchDescription
from launch import LaunchDescription
from launch.substitutions import Command, LaunchConfiguration
from launch.actions import DeclareLaunchArgument

from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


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
		default_value="false",
		description="Use Gazebo simulation time"
	)
	#launch SLAM toolbox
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

	xacro_file = os.path.join(
        pkg_navigation_sim,
        "urdf",
        "leo_sim_lidar.urdf.xacro"
    )

	robot_description = ParameterValue(
        Command(["xacro ", xacro_file]),
        value_type=str
    )

	robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        name="robot_state_publisher",
        output="screen",
        parameters=[{
            "robot_description": robot_description,
            "use_sim_time": use_sim_time
        }]
    )

	return LaunchDescription([
		declare_sim_time,
		robot_state_publisher,
		slam_toolbox,
		nav2,
		rviz,
	])
