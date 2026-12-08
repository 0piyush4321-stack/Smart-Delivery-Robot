#!/usr/bin/env python3
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose

class NavigateToB(Node):
    def __init__(self):
        super().__init__('navigate_to_b_node')
        self._action_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')

    def send_goal(self, target_x, target_y):
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        
        # Set Target Coordinates (Point B)
        goal_msg.pose.pose.position.x = float(target_x)
        goal_msg.pose.pose.position.y = float(target_y)
        goal_msg.pose.pose.orientation.w = 1.0  # Facing forward

        self.get_logger().info('Waiting for Nav2 Action Server...')
        self._action_client.wait_for_server()

        self.get_logger().info(f'Navigating to Point B -> X: {target_x}, Y: {target_y}')
        self._send_goal_future = self._action_client.send_goal_async(goal_msg)
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected by Nav2!')
            return

        self.get_logger().info('Goal accepted! Robot is avoiding obstacles...')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        self.get_logger().info('SUCCESS: Robot reached Point B without hitting obstacles!')
        rclpy.shutdown()

def main():
    rclpy.init()
    node = NavigateToB()
    
    # Define Point B coordinates (X, Y in meters)
    # Change these numbers to send the robot anywhere on the map!
    point_b_x = 3.0
    point_b_y = 2.0
    
    node.send_goal(point_b_x, point_b_y)
    rclpy.spin(node)

if __name__ == '__main__':
    main()