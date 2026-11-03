# rover-navigation

ROS2 navigation, SLAM, and simulation development

This repository currently:

- Simulates the rover (with a LiDAR added on top arbitrarily) in gazebo
- Runs SLAM through the SLAM toolbox
- Has a manual GUI controller
- Visualises the map in Rviz2

TODO:

- Autonomous navigation
- Correct the LiDAR position (full payload)

## Main Packages
- leo_navigation_sim: Contains simulation, LiDAR configurations, SLAM paramters
- gui_controller_leo: Manual Rover controller
- leo_common-ros2: Leo Rover ROS2 packages
- leo_simulator-ros2: Leo Rover gazebo packages

## Requirements
- ROS2 Jazzy
- Gazebo
- git
- vsctool
- rosdep

## Installation

Current version assumes you have all the right dependencies. Working on this.

Clone the repo
`git clone https://github.com/UoM-RSDP-Team-10/rover-navigation.git `
`cd rover-navigation`

Run the setup scripts
`./scripts/setup.sh`

This setup script: Downloads the required Leo repos using dependencies.repos
Installs ROS dependencies using rosdep
Colcon builds the workspace

## Running the simulation

### Step 1
### Option a Launch everything individually
In 4 separate terminals (a,b,c,d), run `source scripts/sim_env.sh`

In a run

`ros2 launch leo_navigation_sim leo_gz_lidar.launch.py`

In b run

`rviz2`

in c run

`ros2 run gui_controller_leo gui_controller`

in d run

```
ros2 launch slam_toolbox online_async_launch.py \
    use_sim_time:=true \
    slam_params_file:="$(ros2 pkg prefix leo_navigation_sim)/share/leo_navigation_sim/config/slam_params.yaml"
```

#### Option b Launch the Complete Environment
In development I was having issues with the ROS_DOMAIN_ID being the same between the hardw>
`sim_env.sh` and `hardware_env.sh` to fix this. These set the ROS_DOMAIN_ID to 11 and 10 r>
`bash ./scripts/sim_env.sh` in all terminals before using simulation (or `bash ./scripts/h>

Run:
`bash ./scripts/start_slam_sim.sh`

This essentially does the same as option 1 automatically

TODO: CHANGE TO USE LAUNCH FILES

### Step 2
In rviz set Fixed Frame to "map"

Then Add the Robot Model and set the Description topic to "/robot_description"

Then Add the LaserScan and set the topic to "/scan"

Then Add the Map and set the topic to "/map". The update topic should then automatically change to "update_map". 

Wait a few seconds for the map to appear, the topic doesn't update as frequently as you might expect

### Saving a map
To save a generated SLAM map, run (in another properly sourced terminal `bash scripts/sim_env.sh`)
run

`ros2 run nav2_map_server map_saver_cli -f ~/leo_flat_obstacle_map`

To produce an image and yaml file of the map

