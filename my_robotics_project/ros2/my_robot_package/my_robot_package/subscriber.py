import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class MySubscriber(Node):

    def __init__(self):
        super().__init__('my_subscriber')

        self.subscription = self.create_subscription(
            String,
            'robot_messages',
            self.receive_message,
            10
        )

    def receive_message(self, msg):

        self.get_logger().info(
            f'Received: {msg.data}'
        )


def main():

    rclpy.init()

    node = MySubscriber()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()

