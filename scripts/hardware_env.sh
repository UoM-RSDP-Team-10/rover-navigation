#!/usr/bin/env bash

REPO_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"

# Locate our ROS 2 workspace.
ROS2_WS="$REPO_DIR/ros2_ws"

source /opt/ros/jazzy/setup.bash
source "$ROS2_WS/install/setup.bash"

export ROS_DOMAIN_ID=10
unset ROS_LOCALHOST_ONLY

ros2 daemon stop
ros2 daemon start
