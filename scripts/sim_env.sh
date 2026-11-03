#!/usr/bin/env bash

REPO_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"

# These paths can be overridden using environment variables.
ROS2_WS="${ROS2_WS:-$REPO_DIR/../ros2_ws}"

source /opt/ros/jazzy/setup.bash
source "$ROS2_WS/install/setup.bash"

export ROS_DOMAIN_ID=11
unset ROS_LOCALHOST_ONLY
