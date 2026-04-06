#! /usr/bin/python3
import rclpy
from rclpy.node import Node


class MyNode(Node):
    def __init__(self, name):
        super().__init__(name)
        self.counter_ = 0
        self.get_logger().info("Hello")
        self.create_timer(5, self.timer_callback)
        return
    
    def timer_callback(self):
        self.get_logger().info("This is a timer!!!" + str(self.counter_))
        self.counter_ += 1


def main(args=None):
    rclpy.init(args=args)
    node = MyNode("py_test_oop")
    node.get_logger().info("Hello World")
    rclpy.spin(node)
    rclpy.shutdown()
    return

if __name__ == "__main__":
    main()
