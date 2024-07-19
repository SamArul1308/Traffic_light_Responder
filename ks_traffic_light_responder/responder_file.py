import rclpy
from rclpy.node import Node
from ks_msgs.msg import TrafficLightDetector

class TrafficLightResponder(Node):
    def __init__(self):
        super().__init__('traffic_light_responder')
        self.subscription = self.create_subscription(
            TrafficLightDetector,
            'traffic_light_detector',
            self.traffic_light_callback,
            10)
        self.subscription

    def traffic_light_callback(self, msg):
        self.get_logger().info('Received Traffic Light Responder message:')
        self.get_logger().info(f'Movement Name: {msg.movement_name}')
        self.get_logger().info(f'Signal Group: {msg.signal_group}')
        self.get_logger().info(f'Event State: {msg.event_state}')
        self.get_logger().info(f'Start Time: {msg.start_time}')
        self.get_logger().info(f'Min End Time: {msg.min_end_time}')
        self.get_logger().info(f'Max End Time: {msg.max_end_time}')
        self.get_logger().info(f'Likely Time: {msg.likely_time}')
        print('\n')

def main(args=None):
    rclpy.init(args=args)
    node = TrafficLightResponder()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

