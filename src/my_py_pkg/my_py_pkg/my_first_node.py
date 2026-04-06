#! /usr/bin/python3
import rclpy
from rclpy.node import Node

def main(args=None):
    rclpy.init(args=args)
    node = Node("py_test")
    node.get_logger().info("Hello World")
    rclpy.spin(node)
    rclpy.shutdown()
    return

if __name__ == "__main__":
    main()
