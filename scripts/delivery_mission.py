#!/usr/bin/env python3
import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

START = (-2.16, -2.56)   # same as the spawn position in sim.launch.py
GOAL = (2.21, 2.17)      # red goal zone


def make_pose(navigator, x, y):
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = navigator.get_clock().now().to_msg()
    pose.pose.position.x = x
    pose.pose.position.y = y
    pose.pose.orientation.w = 1.0
    return pose


def main():
    rclpy.init()
    navigator = BasicNavigator()

    navigator.setInitialPose(make_pose(navigator, *START))
    print('[DELIVERY] Waiting for Nav2 to become active...')
    navigator.waitUntilNav2Active(localizer='amcl')

    print(f'[DELIVERY] Going to goal {GOAL}...')
    navigator.goToPose(make_pose(navigator, *GOAL))

    i = 0
    while not navigator.isTaskComplete():
        i += 1
        feedback = navigator.getFeedback()
        if feedback and i % 20 == 0:
            print(f'[STATUS] Distance remaining: {feedback.distance_remaining:.2f} m')

    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        print('=== SUCCESS: Delivery complete, robot reached the goal ===')
    else:
        print(f'=== MISSION FAILED: {result} ===')

    rclpy.shutdown()


if __name__ == '__main__':
    main()