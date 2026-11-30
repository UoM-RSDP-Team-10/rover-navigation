#!/usr/bin/env python3

"""
Leo Rover 1m Square Odometry Test

Commands the rover to drive approximately 1m forwards,
rotate 90 degrees anticlockwise, and repeat four times.

Records initial and final odometry positions to estimate
the accumulated odometry closure error.

IMPORTANT:
- Uses open-loop, time-based movement.
- Does not perform obstacle avoidance.
- Keep the test area clear.
- Ensure an emergency stop is available.
"""

import math
import time

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry


# ============================================================
# TEST PARAMETERS
# ============================================================

LINEAR_SPEED = 0.10       # m/s
ANGULAR_SPEED = 0.30      # rad/s

SIDE_LENGTH = 1.0         # metres
TURN_ANGLE = math.pi / 2  # 90 degrees

# Calculate movement durations.
FORWARD_DURATION = SIDE_LENGTH / LINEAR_SPEED
TURN_DURATION = TURN_ANGLE / ANGULAR_SPEED

# Allow time to prepare before movement starts.
START_DELAY = 5.0

# Command publishing frequency.
CONTROL_FREQUENCY = 20.0


class SquareOdometryTest(Node):

    def __init__(self):
        super().__init__("square_odometry_test")

        # Publisher for rover velocity commands.
        self.cmd_pub = self.create_publisher(
            Twist,
            "/cmd_vel",
            10
        )

        # Subscriber for rover odometry.
        self.odom_sub = self.create_subscription(
            Odometry,
            "/odom",
            self.odom_callback,
            10
        )

        # Store odometry measurements.
        self.initial_pose = None
        self.latest_pose = None

        # Square movement sequence.
        self.segments = []

        for i in range(4):
            self.segments.append(
                ("FORWARD", FORWARD_DURATION)
            )
            self.segments.append(
                ("TURN", TURN_DURATION)
            )

        self.segment_index = 0
        self.segment_start_time = None

        self.start_time = time.monotonic()
        self.started = False
        self.finished = False

        # Periodically execute the controller.
        self.timer = self.create_timer(
            1.0 / CONTROL_FREQUENCY,
            self.control_loop
        )

        self.get_logger().info(
            "Leo Rover Square Odometry Test initialised."
        )

        self.get_logger().info(
            f"Linear speed: {LINEAR_SPEED} m/s"
        )

        self.get_logger().info(
            f"Angular speed: {ANGULAR_SPEED} rad/s"
        )

        self.get_logger().info(
            "Waiting 5 seconds before starting."
        )

    # --------------------------------------------------------
    # ODOMETRY CALLBACK
    # --------------------------------------------------------

    def odom_callback(self, msg):

        position = msg.pose.pose.position
        orientation = msg.pose.pose.orientation

        # Extract yaw from quaternion.
        siny_cosp = 2.0 * (
            orientation.w * orientation.z
            + orientation.x * orientation.y
        )

        cosy_cosp = 1.0 - 2.0 * (
            orientation.y ** 2
            + orientation.z ** 2
        )

        yaw = math.atan2(siny_cosp, cosy_cosp)

        self.latest_pose = (
            position.x,
            position.y,
            yaw
        )

        if self.initial_pose is None:
            self.initial_pose = self.latest_pose

            self.get_logger().info(
                "Initial odometry position recorded."
            )

    # --------------------------------------------------------
    # PUBLISH VELOCITY COMMAND
    # --------------------------------------------------------

    def publish_velocity(self, linear=0.0, angular=0.0):

        msg = Twist()

        msg.linear.x = linear
        msg.angular.z = angular

        self.cmd_pub.publish(msg)

    # --------------------------------------------------------
    # MAIN CONTROL LOOP
    # --------------------------------------------------------

    def control_loop(self):

        now = time.monotonic()

        # Wait until odometry is available.
        if self.initial_pose is None:

            self.publish_velocity()

            if now - self.start_time > 10.0:
                self.get_logger().error(
                    "No odometry received. Aborting test."
                )
                self.finished = True

            return

        # Initial countdown.
        if not self.started:

            self.publish_velocity()

            if now - self.start_time < START_DELAY:
                return

            self.started = True
            self.segment_start_time = now

            self.get_logger().info(
                "STARTING SQUARE TEST"
            )

            self.get_logger().info(
                f"Segment 1: {self.segments[0][0]}"
            )

            return

        # Test has finished.
        if self.finished:

            self.publish_velocity()
            return

        segment_type, duration = self.segments[
            self.segment_index
        ]

        elapsed = now - self.segment_start_time

        # Check whether the current segment has finished.
        if elapsed >= duration:

            # Stop briefly between segments.
            self.publish_velocity()

            self.segment_index += 1

            # All eight segments completed.
            if self.segment_index >= len(self.segments):

                self.finished = True

                self.publish_velocity()

                self.get_logger().info(
                    "SQUARE TEST COMPLETE."
                )

                self.report_results()

                return

            self.segment_start_time = now

            next_segment = self.segments[
                self.segment_index
            ][0]

            self.get_logger().info(
                f"Starting segment "
                f"{self.segment_index + 1}/8: "
                f"{next_segment}"
            )

            return

        # Execute the current movement.
        if segment_type == "FORWARD":

            self.publish_velocity(
                linear=LINEAR_SPEED,
                angular=0.0
            )

        elif segment_type == "TURN":

            self.publish_velocity(
                linear=0.0,
                angular=ANGULAR_SPEED
            )

    # --------------------------------------------------------
    # REPORT ODOMETRY ERROR
    # --------------------------------------------------------

    def report_results(self):

        if self.initial_pose is None or self.latest_pose is None:
            self.get_logger().error(
                "Unable to calculate odometry error."
            )
            return

        x_start, y_start, yaw_start = self.initial_pose
        x_end, y_end, yaw_end = self.latest_pose

        dx = x_end - x_start
        dy = y_end - y_start

        position_error = math.sqrt(
            dx ** 2 + dy ** 2
        )

        yaw_error = math.atan2(
            math.sin(yaw_end - yaw_start),
            math.cos(yaw_end - yaw_start)
        )

        yaw_error_degrees = math.degrees(yaw_error)

        self.get_logger().info(
            "========== ODOMETRY RESULTS =========="
        )

        self.get_logger().info(
            f"Starting position: X={x_start:.3f}, "
            f"Y={y_start:.3f}"
        )

        self.get_logger().info(
            f"Final position:    X={x_end:.3f}, "
            f"Y={y_end:.3f}"
        )

        self.get_logger().info(
            f"Position error: {position_error:.3f} m"
        )

        self.get_logger().info(
            f"X drift: {dx:.3f} m"
        )

        self.get_logger().info(
            f"Y drift: {dy:.3f} m"
        )

        self.get_logger().info(
            f"Heading error: {yaw_error_degrees:.2f} degrees"
        )

        self.get_logger().info(
            "======================================"
        )

    # --------------------------------------------------------
    # STOP ROBOT SAFELY
    # --------------------------------------------------------

    def stop_robot(self):

        zero = Twist()

        for _ in range(5):
            self.cmd_pub.publish(zero)
            time.sleep(0.05)


def main(args=None):

    rclpy.init(args=args)

    node = SquareOdometryTest()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:

        node.get_logger().info(
            "Stopping rover..."
        )

        node.stop_robot()

        node.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()
