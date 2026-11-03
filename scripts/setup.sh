#!/usr/bin/env bash

# ============================================================
# Leo Rover Navigation - Setup Script
#
# 1. Check required tools
# 2. Import external Leo Rover repositories
# 3. Install ROS dependencies
# 4. Build the workspace
#
# ROS Distribution: Jazzy
# ============================================================

set -e

# Find the repository directory.
REPO_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"

# Define the workspace.
WORKSPACE="$REPO_DIR/ros2_ws"
SRC_DIR="$WORKSPACE/src"
DEPENDENCIES_FILE="$REPO_DIR/dependencies.repos"

echo "=========================================="
echo "Leo Rover Navigation Setup"
echo "=========================================="

# Check ROS 2 installation.
if [ ! -f /opt/ros/jazzy/setup.bash ]; then
    echo "ERROR: ROS 2 Jazzy is not installed."
    exit 1
fi

source /opt/ros/jazzy/setup.bash

# Check required commands.
for cmd in vcs rosdep colcon; do
    if ! command -v "$cmd" >/dev/null 2>&1; then
        echo "ERROR: $cmd is not installed."
        echo "Install it using:"
        echo "sudo apt install python3-vcstool python3-rosdep python3-colcon-common-extensions"
        exit 1
    fi
done

# Check dependency manifest.
if [ ! -f "$DEPENDENCIES_FILE" ]; then
    echo "ERROR: dependencies.repos not found."
    exit 1
fi

# Create workspace source directory.
mkdir -p "$SRC_DIR"

# Import external Leo Rover repositories if needed.
if [ ! -d "$SRC_DIR/leo_common-ros2/.git" ] || \
   [ ! -d "$SRC_DIR/leo_simulator-ros2/.git" ]; then

    echo "Importing external Leo Rover repositories..."

    vcs import "$SRC_DIR" < "$DEPENDENCIES_FILE"

else
    echo "External Leo Rover repositories already exist."
    echo "Skipping import."
fi

# Update rosdep.
echo "Updating rosdep database..."
rosdep update

# Install dependencies.
echo "Installing ROS dependencies..."

rosdep install \
    --from-paths "$SRC_DIR" \
    --ignore-src \
    --rosdistro jazzy \
    -r -y

# Build workspace.
echo "Building ROS 2 workspace..."

cd "$WORKSPACE"

colcon build --symlink-install

echo
echo "=========================================="
echo "Setup completed successfully!"
echo "=========================================="
echo
echo "To use the workspace, run:"
echo "source $WORKSPACE/install/setup.bash"
