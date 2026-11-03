#!/usr/bin/env bash

# ============================================================
# Leo Rover SLAM Simulation Launcher
#
# 1. Gazebo simulation
# 2. RViz2
# 3. Tkinter controller
# 4. SLAM Toolbox
# 5. Idle development terminal
#
# Simulation domain: 11
# Hardware domain:   10
# ============================================================

set -u

REPO_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
LEOSIM_WS="${LEOSIM_WS:-$REPO_DIR/../leosim_ws}"
ROS2_WS="${ROS2_WS:-$REPO_DIR/ros2_ws}"
GUI_WS="${GUI_WS:-$REPO_DIR/../ros2_ws}"
LIDAR_DIR="$REPO_DIR/simulation"
WORLD_FILE="$LIDAR_DIR/leo_flat_obstacle_world.sdf"
LOG_DIR="$REPO_DIR/logs"

mkdir -p "$LOG_DIR"

# Check that required files exist.
for path in \
    "$LEOSIM_WS/install/setup.bash" \
    "$ROS2_WS/install/setup.bash" \
    "$GUI_WS/install/setup.bash"
do
    if [[ ! -e "$path" ]]; then
        echo "ERROR: Required file not found:"
        echo "  $path"
        exit 1
    fi
done

# Check that GNOME Terminal is available.
if ! command -v gnome-terminal >/dev/null 2>&1; then
    echo "ERROR: gnome-terminal is not installed."
    exit 1
fi

# Open a terminal, execute a command, and keep the terminal open
# after the command exits so errors can be inspected.
open_terminal() {
    local title="$1"
    local logfile="$2"
    local command="$3"

    gnome-terminal \
        --title="$title" \
        -- bash -lc '
            logfile="$1"
            command="$2"

            exec > >(tee -a "$logfile") 2>&1

            echo "=========================================="
            echo "Terminal: '"$title"'"
            echo "Log file: $logfile"
            echo "Started: $(date)"
            echo "=========================================="
            echo

            eval "$command"
            status=$?

            echo
            echo "=========================================="
            echo "Command exited with status: $status"
            echo "Log saved to: $logfile"
            echo "=========================================="

            read -r -p "Press Enter to close this terminal, or inspect the error above..."

            exec bash -i
        ' _ "$logfile" "$command"
}
# Environment shared by simulation processes.
SIM_ENV="source /opt/ros/jazzy/setup.bash && source \"$LEOSIM_WS/install/setup.bash\" && source \"$ROS2_WS/install/setup.bash\" && export ROS_DOMAIN_ID=11 && unset ROS_LOCALHOST_ONLY"

# Environment for the GUI controller.
GUI_ENV="source /opt/ros/jazzy/setup.bash && source \"$LEOSIM_WS/install/setup.bash\" && source \"$ROS2_WS/install/setup.bash\" && source \"$GUI_WS/install/setup.bash\" && export ROS_DOMAIN_ID=11 && unset ROS_LOCALHOST_ONLY"

echo "Starting Leo Rover simulation environment..."
echo "Simulation domain: 11"
echo "Hardware domain:   10"
echo

# 1. Gazebo
open_terminal \
    "1 - LeoSim Gazebo" \
    "$LOG_DIR/gazebo.log" \
    "$SIM_ENV && ros2 launch leo_navigation_sim leo_gz_lidar.launch.py"
# Allow Gazebo time to initialise.
sleep 8

# 2. RViz2
open_terminal \
    "2 - RViz2" \
    "$LOG_DIR/rviz.log" \
    "$SIM_ENV && rviz2 --ros-args -p use_sim_time:=true"

# 3. Tkinter GUI controller
open_terminal \
    "3 - Leo Rover GUI Controller" \
    "$LOG_DIR/gui_controller.log" \
    "$GUI_ENV && ros2 run gui_controller_leo gui_controller"

# 4. SLAM Toolbox
open_terminal \
    "4 - SLAM Toolbox" \
    "$LOG_DIR/slam_toolbox.log" \
    "$SIM_ENV && ros2 launch slam_toolbox online_async_launch.py use_sim_time:=true slam_params_file:=\"$ROS2_WS/install/leo_navigation_sim/share/leo_navigation_sim/config/slam_params.yaml\""
# 5. Idle terminal with LeoSim environment sourced
open_terminal \
    "5 - LeoSim Development Terminal" \
    "$LOG_DIR/development.log" \
    "$SIM_ENV"

echo
echo "Launch commands submitted."
echo "Check each terminal for errors."
echo "Logs are stored in: $LOG_DIR"
