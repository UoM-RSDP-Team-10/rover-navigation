#!/usr/bin/env bash

source /opt/ros/jazzy/setup.bash
source ~/Documents/RobotDesignProject/ros2_ws/install/setup.bash

export ROS_DOMAIN_ID=10
unset ROS_LOCALHOST_ONLY

ros2 daemon stop
ros2 daemon start
