#!/usr/bin/env bash

REPO_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"

# Locate the ROS 2 workspaces.
# These paths can be overridden using environment variables.
LEOSIM_WS="${LEOSIM_WS:-$REPO_DIR/../leosim_ws}"
ROS2_WS="${ROS2_WS:-$REPO_DIR/../ros2_ws}"
GUI_WS="${GUI_WS:-$REPO_DIR/../ros2_ws}"

source /opt/ros/jazzy/setup.bash
source "$LEOSIM_WS/install/setup.bash"
source "$ROS2_WS/install/setup.bash"
source "$GUI_WS/install/setup.bash"

export ROS_DOMAIN_ID=11
unset ROS_LOCALHOST_ONLY
