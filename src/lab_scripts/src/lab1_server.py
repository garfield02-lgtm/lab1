#!/usr/bin/python3
import rclpy
from rclpy.action import ActionServer
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.task  import Future
from custom_action_interfaces.action import Coordinate



class CoordinatePublisher(Node):

    def __init__(self):
        super().__init__('coordinate_publisher_server')
        self.poseFuture = None
        self.phase = None
        self.Goalhandle = None
        self.timer = self.create_timer(0.05,self.timer_cb)
        self.timer.cancel()
        self.start = 0.0
        self.phase = 0
        self.msg_1 = "Goal Recieved"
        self.msg_2 = "Halfway  there"
        self.msg_3 = "Reached goal"
        self._action_server = ActionServer(
            self,
            Coordinate,
            'coordinate',
            self.execute_callback)

    def timer_cb(self):
        feedback = Coordinate.Feedback()
       
        if self.poseFuture is None or self.start == 0.0:

            return 
        
        t_diff = (self.get_clock().now() - self.start).nanoseconds /1e9

        if t_diff >5 and self.phase == 0: ##second feedback message (halfway)
         self.get_logger().info("Action server started")
         feedback.fb_msg = "Halfway  there"
         self.Goalhandle.publish_feedback(feedback)
         self.phase = 1
        if t_diff >10 and self.phase == 1: ##second feedback message (halfway)
         feedback.fb_msg ="Reached goal"
         self.Goalhandle.publish_feedback(feedback)
         self.phase = 2
         self.poseFuture.set_result(True)
         self.timer.cancel()
        
    async  def execute_callback(self, handle):
        feedback = Coordinate.Feedback()
        feedback.fb_msg = "Goal Recieved"
        self.Goalhandle = handle
        self.Goalhandle.publish_feedback(feedback)
        self.start = self.get_clock().now()
        self.poseFuture = Future()
        self.timer.reset()
        await self.poseFuture
        self.Goalhandle.succeed()
        result = Coordinate.Result()
        result.result_msg  = "Task success"
        return result


def main(args=None):
    rclpy.init(args=args)
    try:
            coordinate_action_server = CoordinatePublisher()

            rclpy.spin(coordinate_action_server)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        rclpy.shutdown()

if __name__ == '__main__':
    main()