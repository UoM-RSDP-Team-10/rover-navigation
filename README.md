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

##Running basic mapping simulation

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

## Running Basic Autonomous Navigation in simulation
For this you need 3 properly sourced terminals (a, b, c), as well as a pre-existing map of the environment.

In (a) run

`ros2 launch leo_navigation_sim leo_gz_lidar.launch.py`

This will launch the gazebo simulation. Press play

in (b) run
`ros2 launch leo_navigation_sim navigation.launch.py`

This will give a stream of messages referring to a non-existent frame transform. I will fix this but for now it can be ignored

in (c) run

`rviz2 --ros-args -p use_sim_time:=true`

This launches rviz2. Set the fixed frame to map. Add the RobotModel and change the description topic to robotdescription from the dropdown menu as before.
This will *not* cause the robot to appear properly. From the toolbar select 2D pose estimate. Click and hold on the centre of the robot and draw an arrow forward (left from your perspective) then release. This will set the pose of the robot in nav2 (I will fix this to happen automatically). The robot model
should now appear (and the stream of messages in terminal (b) should stop),

Add the LaserScan if you like
Add a map and set the topic to /global_costmap/costmap
Add a second map and set the topic to /local_costmap/costmap

This will overlay 2 maps. Currently the algorithm used is Dijkstra with a potential function to increase the cost of moving towards the obstacles.
*This is not a permanent decision it is just the default in nav2*
To navigate the robot, click 2d goal pose in the tool bar, and draw an arrow in the desired location. The robot will then navigate to that position. You can watch the progress in rviz or in gazebo.


