#!/usr/bin/python3
import rclpy
from rclpy.action import ActionClient
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from geometry_msgs.msg import Pose2D
from custom_action_interfaces.action import Coordinate


class CoordinateClient(Node):

    def __init__(self):
        super().__init__('coord_client')
        self._action_client = ActionClient(self, Coordinate, 'coordinate')

    def send_goal(self): #random arbitrary vals, just for checking it actually updated the pose(it does)
        msg_pose = Coordinate.Goal()
        msg_pose.target_pose = Pose2D()
        msg_pose.target_pose.x = 0.0
        msg_pose.target_pose.y = 1.0
        msg_pose.target_pose.theta = 35.58

        self._action_client.wait_for_server()

        self._send_goal_future = self._action_client.send_goal_async(msg_pose, feedback_callback=self.feedback_callback)

        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected ')
            return

        self.get_logger().info('Goal accepted')

        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info('Result: {0}'.format(result.result_msg))
        rclpy.shutdown()

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info('Received feedback: {0}'.format(feedback.fb_msg))


def main(args=None):
    try:
            rclpy.init(args=args)
            action_client = CoordinateClient()

            action_client.send_goal()

            rclpy.spin(action_client)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()