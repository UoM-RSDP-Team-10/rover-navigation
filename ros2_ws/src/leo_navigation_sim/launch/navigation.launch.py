import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():

	# Locate navigation pkg
	pkg_navigation_sim = get_package_share_directory(
		"leo_navigation_sim"
	)

	# Locate Nav2 pkg
	pkg_nav2_bringup = get_package_share_directory(
		"nav2_bringup"
	)

	# Load map
	default_map = os.path.join(
		pkg_navigation_sim,
		"maps",
		"leo_flat_obstacle_map.yaml",
	)

	default_params = os.path.join(
		pkg_navigation_sim,
		"config",
		"nav2_params.yaml",
	)

	# Launch arguments
	map_file = LaunchConfiguration("map")
	params_file = LaunchConfiguration("params_file")
	use_sim_time = LaunchConfiguration("use_sim_time")

	declare_map = DeclareLaunchArgument(
		"map",
		default_value = default_map,
		description="Path to the occupancy map YAML",
	)

	declare_params_file = DeclareLaunchArgument(
		"params_file",
		default_value=default_params,
		description="Path to teh Nav2 parameter file",
	)

	declare_use_sim_time = DeclareLaunchArgument(
		"use_sim_time",
		default_value="true",
		description="Use Gazebo simulation time",
	)

	#Launch Nav2
	nav2_bringup = IncludeLaunchDescription(
		PythonLaunchDescriptionSource(
			os.path.join(
				pkg_nav2_bringup,
				"launch",
				"bringup_launch.py",
			)
		),
		launch_arguments={
			"map": map_file,
			"params_file": params_file,
			"use_sim_time": use_sim_time,
			"autostart": "true",
			"slam": "False",
			"use_localization": "True",
			"use_composition": "False",
		}.items()
	)

	return LaunchDescription([
		declare_map,
		declare_params_file,
		declare_use_sim_time,
		nav2_bringup,
	])

