import rclpy
from rclpy.node import Node
from ks_msgs.msg import SignalState, EgoSignalState  # Import the updated message type
from geometry_msgs.msg import PoseStamped
import numpy as np

class TrafficLightResponder(Node):
    def __init__(self):
        super().__init__('traffic_light_responder')
        
        # Subscribe to the 'traffic_light_detector' topic
        self.subscription = self.create_subscription(
            SignalState,
            'signal_state',
            self.traffic_light_callback,
            10)
        
        # Subscribe to the 'ego_pose' topic for position information
        self.pose_subscription = self.create_subscription(
            PoseStamped,
            'ego_pose5',
            self.pose_callback,
            10)
        
        # Create a publisher for the 'traffic_light_state_change' topic
        self.state_change_publisher = self.create_publisher(
            EgoSignalState,
            'signal_state5',
            10)

        # Store the ego position
        self.ego_position = None

        # Define boundaries for signal groups within each intersection
        self.signal_group_boundaries = {
            1: {  # Intersection 1
                1: {'xmin': 4.0, 'xmax': 6.5, 'ymin': 2.0, 'ymax': 3.0},  # Signal Group 1
                2: {'xmin': 3.0, 'xmax': 4, 'ymin': 0.0, 'ymax': 2.0},  # Signal Group 2
                3: {'xmin': 1.0, 'xmax': 3.0, 'ymin': 2.0, 'ymax': 2.6},  # Signal Group 3
                4: {'xmin': 3.0, 'xmax': 4.0, 'ymin': 3.0, 'ymax': 5.5},  # Signal Group 4
            },
            2: {  # Intersection 2
                5: {'xmin': 1.0, 'xmax': 3, 'ymin': 2.4, 'ymax': 3.0},  # Signal Group 5
                6: {'xmin': 0.0, 'xmax': 1.0, 'ymin': 0.0, 'ymax': 2.0},  # Signal Group 6
                8: {'xmin': 0.0, 'xmax': 1.0, 'ymin': 3.0, 'ymax': 5.5},  # Signal Group 8
            },
        }

    def pose_callback(self, msg):
        # Update ego position
        self.ego_position = (msg.pose.position.x, msg.pose.position.y)
        self.get_logger().info(f"Ego position updated: {self.ego_position}")

    def traffic_light_callback(self, msg):
        if not self.ego_position:
            self.get_logger().warn("Ego position not available yet.")
            return

        # Extract signal state information
        intersection_id = msg.intersection_id
        signal_group = msg.signal_group
        event_state = msg.event_state

        # Check if intersection ID exists
        if intersection_id not in self.signal_group_boundaries:
            self.get_logger().warn(f"Intersection ID {intersection_id} not defined.")
            return

        # Get signal group boundaries for the intersection
        signal_groups = self.signal_group_boundaries[intersection_id]

        # Identify the signal group based on ego position
        for group_id, boundary in signal_groups.items():
            if (boundary['xmin'] <= self.ego_position[0] <= boundary['xmax'] and
                boundary['ymin'] <= self.ego_position[1] <= boundary['ymax']):
                # Publish the corresponding signal state
                ego_signal_msg = EgoSignalState()
                ego_signal_msg.intersection_id = intersection_id
                ego_signal_msg.signal_group = group_id
                ego_signal_msg.event_state = event_state
                self.state_change_publisher.publish(ego_signal_msg)
                self.get_logger().info(
                    f"Published signal state: Intersection {intersection_id}, "
                    f"Signal Group {group_id}, Event State {event_state}")
                return

def main(args=None):
    rclpy.init(args=args)
    node = TrafficLightResponder()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

