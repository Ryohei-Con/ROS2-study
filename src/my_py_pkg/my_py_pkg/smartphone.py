import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class Smartphone(Node):
    def __init__(self):
        super().__init__("smartphone")
        self.get_logger().info("Initialized")
        self.timer_ = self.create_subscription(
            String,
            "/robot_news",
            self.callback_robot_news,
            10
        )

    def callback_robot_news(self, msg: String):
        self.get_logger().info(f"received: {msg.data}")

def main():
    rclpy.init()
    node = Smartphone()
    rclpy.spin(node)
    rclpy.shutdown()
