import rclpy
from rclpy.node import Node
from ks_msgs.msg import TrafficLightDetector, TrafficLightStateChange  # Import the updated message type
from std_msgs.msg import Int32
import time

class TrafficLightResponder(Node):
    def __init__(self):
        super().__init__('traffic_light_responder')
        
        # Create a subcription to the 'traffic_light_detector' topic
        self.subscription = self.create_subscription(
            TrafficLightDetector,
            'traffic_light_detector',
            self.traffic_light_callback,
            10)
        # Create a publisher for the 'traffic_light_state_change' topic
        self.state_change_publisher = self.create_publisher(
            TrafficLightStateChange,
            'traffic_light_state_change',
            10)
            
        # Initialize the last state and last change time variables
        self.last_state = None
        self.last_change_time = None

    def traffic_light_callback(self, msg):
        current_time = int(time.time() * 1000)  # Current time in milliseconds

        if self.last_state is not None:# and self.last_state != msg.event_state:
            if self.last_state != msg.event_state:
                print("\n\n\n\n\n")
            state_change_msg = TrafficLightStateChange()
            state_change_msg.previous_state = self.last_state
            state_change_msg.current_state = msg.event_state
            state_change_msg.time_of_change = msg.start_time
            # Determine action for platoon networks
            if self.last_state in [5,6] and msg.event_state==6:
                state_change_msg.state_to_platoon = 2  # Signal to start moving
                self.get_logger().info('Signal to start moving') 
            elif self.last_state in [5, 6] and msg.event_state == 3:
                state_change_msg.state_to_platoon = 0  # Disband platoons
                self.get_logger().info('Disbanding platoons')
            elif msg.event_state == 3:
                state_change_msg.state_to_platoon = 1  # Form new platoons
                self.get_logger().info('Creating new platoons')    
            elif self.last_state == 3 and msg.event_state in [5, 6]:
                state_change_msg.state_to_platoon = 2  # Signal to start moving
                self.get_logger().info('Signal to start moving')   
            
            # Publish the state change message              
            self.state_change_publisher.publish(state_change_msg)
            self.get_logger().info('Published Traffic Light State Change message:')
            self.get_logger().info(f'Previous State: {state_change_msg.previous_state}')
            self.get_logger().info(f'Current State: {state_change_msg.current_state}')
            self.get_logger().info(f'Time of Change: {state_change_msg.time_of_change}')
            self.get_logger().info(f'State to Platoon: {state_change_msg.state_to_platoon}')
            print('\n')
        # Update the last state and last change time 
        self.last_state = msg.event_state
        self.last_change_time = current_time
        
        # Log received message details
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

