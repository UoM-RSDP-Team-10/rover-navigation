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
- vcstool
- rosdep

## Installation

Current version assumes you have all the right dependencies. Working on this.

Clone the repo
`git clone https://github.com/UoM-RSDP-Team-10/rover-navigation.git `

Navigate to the root directory
`cd rover-navigation`

Run the setup scripts
`./scripts/setup.sh`

This setup script: Downloads the required Leo repos using dependencies.repos
Installs ROS dependencies using rosdep
Colcon builds the workspace

### The setup script only need to be run once!!

## Running basic mapping simulation
To run the basic mapping simulation with human-operator navigation, you need 4 terminals. One to run gazebo, one to run Rviz2, one to run the controller gui, and one to run SLAM toolbox. This is implemented as a launch file

### Step 1 - Launch with a Launch file
`./scripts/sim_env.sh`

`ros2 launch leo_navigation_sim leo_slam_sim.launch.py use_sim_time:=true`



### Step 2 - Set up Rviz
In rviz set Fixed Frame to "map"

Then Add the Robot Model and set the Description topic to "/robot_description"

Then Add the LaserScan and set the topic to "/scan"

Then Add the Map and set the topic to "/map". The update topic should then automatically change to "update_map". 

Wait a few seconds for the map to appear, the topic doesn't update as frequently as you might expect

### Step 3 - Saving a map
To save a generated SLAM map, run (in another properly sourced terminal `bash scripts/sim_env.sh`)
run

`ros2 run nav2_map_server map_saver_cli -f ~/leo_flat_obstacle_map`

To produce an image and yaml file of the map

## Running Basic Autonomous Navigation in simulation
To run autonomus navigation *within a provided map*, you need 3 terminals. One to run gazebo, one to run Rviz2, and one the run nav2. This is implemented as a launch file

### Step 1 - Launch with a launch file
`./scripts/sim_env.sh`

`ros2 launch leo_navigation_sim leo_slam_sim.launch.py`

This launches rviz2. Set the fixed frame to map. Add the RobotModel and change the description topic to robotdescription from the dropdown menu as before.
This will *not* cause the robot to appear properly. 

From the toolbar select 2D pose estimate. 

Click and hold on the centre of the robot and draw an arrow forward (left from your perspective) then release. 

This will set the pose of the robot in nav2 (I will fix this to happen automatically). The robot model should now appear (and the stream of messages in terminal (b) should stop),

Add the LaserScan if you like

Add a map and set the topic to /global_costmap/costmap

Add a second map and set the topic to /local_costmap/costmap

This will overlay 2 maps. Currently the algorithm used is Dijkstra with a potential function to increase the cost of moving towards the obstacles.

*This is not a permanent decision it is just the default in nav2*

To navigate the robot, click 2d goal pose in the tool bar, and draw an arrow in the desired location. The robot will then navigate to that position. You can watch the progress in rviz or in gazebo.

## Running Autonomous Navigation and SLAM simulataneously

`./scripts/sim_env.sh`

`ros2 launch leo_navigation_sim leo_nav_slam_sim.launch.py`

This launches Gazebo. Press play.

Then after an 8 second wait (to allow everything to launch properly #TODO: This needs a permanent solution) launches rviz2, slam_toolbox, and nav2. You will see a map generated, as well as the local and global costmap. The rover can then navigate through the environment autonomously. Click "2D Goal pose" in RViz, then click a position on the map somewhere and drag for a direction. The rover will automously navigate.

## Exploration

TODO

## Issues on your machine?
Hopefully I (and GPT) have been clever enough to make all this code portable. Inevitably this won't be true. Ping me a message when you get dependency issues, even if you figure out how to solve them, and I'll sort it out here so it can happen automagically.

## Videos of the code:
Videos of the code working (in case any of this wasn't clear!) can be found on the OneDrive in the SLAM folder. Here's a way too long link:
https://livemanchesterac-my.sharepoint.com/:f:/r/personal/george_chamberlain_postgrad_manchester_ac_uk/Documents/RSDPGroup10/SLAM/Videos?d=w6544239283de48da86871a5c8ccaa68a&csf=1&web=1&e=W8OAs6


