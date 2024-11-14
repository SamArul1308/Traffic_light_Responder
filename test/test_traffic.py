import rclpy
from rclpy.node import Node
from ks_msgs.msg import TrafficLightDetector, TrafficLightStateChange
from unittest.mock import MagicMock
import pytest

# Assuming TrafficLightResponder is imported from your script
from ks_traffic_light_responder.responder_file import TrafficLightResponder

@pytest.fixture(scope="function")
def setup_node():
    # Initialize rclpy and the node
    rclpy.init()
    node = TrafficLightResponder()
    
    # Create a mock publisher to capture the published messages
    mock_publisher = MagicMock()
    node.state_change_publisher = mock_publisher
    
    # Create a subscription to the 'traffic_light_detector' topic
    node.create_subscription(
        TrafficLightDetector,
        'traffic_light_detector',
        lambda msg: None,  # Simple mock callback, just for triggering
        10
    )

    yield node, mock_publisher
    
    # Teardown: shutdown the node and rclpy after the test
    node.destroy_node()
    rclpy.shutdown()


def test_no_state_change(setup_node):
    node, mock_publisher = setup_node
    
    # Simulate no state change (same event_state multiple times)
    msg = TrafficLightDetector()
    msg.event_state = 5  # Green state
    
    # Call the callback directly (as if the message was received)
    node.traffic_light_callback(msg)
    
    # No state change, so no state change message should be published
    mock_publisher.publish.assert_not_called()


def test_state_change_5_to_3(setup_node):
    node, mock_publisher = setup_node
    
    # Simulate state transition 5 -> 3
    msg1 = TrafficLightDetector()
    msg1.event_state = 5  # Green state
    msg1.start_time = 1000
    
    msg2 = TrafficLightDetector()
    msg2.event_state = 3  # Red state
    msg2.start_time = 2000

    # Call the callback for the first state (Green)
    node.traffic_light_callback(msg1)
    
    # Call the callback for the second state (Red)
    node.traffic_light_callback(msg2)

    # Check if the state change message was published
    mock_publisher.publish.assert_called_once()

    # Retrieve the published message
    published_msg = mock_publisher.publish.call_args[0][0]
    
    # Assert the values in the published message
    assert published_msg.previous_state == 5
    assert published_msg.current_state == 3
    assert published_msg.state_to_platoon == 0  # Disbanding platoons


def test_state_change_3_to_6(setup_node):
    node, mock_publisher = setup_node
    
    # Simulate state transition 3 -> 6
    msg1 = TrafficLightDetector()
    msg1.event_state = 3  # Red state
    msg1.start_time = 1000
    
    msg2 = TrafficLightDetector()
    msg2.event_state = 6  # Green, Proceed state
    msg2.start_time = 2000

    # Call the callback for the first state (Red)
    node.traffic_light_callback(msg1)
    
    # Call the callback for the second state (Green, Proceed)
    node.traffic_light_callback(msg2)

    # Check if the state change message was published
    mock_publisher.publish.assert_called_once()

    # Retrieve the published message
    published_msg = mock_publisher.publish.call_args[0][0]
    
    # Assert the values in the published message
    assert published_msg.previous_state == 3
    assert published_msg.current_state == 6
    assert published_msg.state_to_platoon == 2  # Signal to start moving


def test_state_change_6_to_3(setup_node):
    node, mock_publisher = setup_node
    
    # Simulate state transition 6 -> 3
    msg1 = TrafficLightDetector()
    msg1.event_state = 6  # Green, Proceed state
    msg1.start_time = 1000
    
    msg2 = TrafficLightDetector()
    msg2.event_state = 3  # Red state
    msg2.start_time = 2000

    # Call the callback for the first state (Green, Proceed)
    node.traffic_light_callback(msg1)
    
    # Call the callback for the second state (Red)
    node.traffic_light_callback(msg2)

    # Check if the state change message was published
    mock_publisher.publish.assert_called_once()

    # Retrieve the published message
    published_msg = mock_publisher.publish.call_args[0][0]
    
    # Assert the values in the published message
    assert published_msg.previous_state == 6
    assert published_msg.current_state == 3
    assert published_msg.state_to_platoon == 0  # Disbanding platoons


def test_state_change_5_to_6(setup_node):
    node, mock_publisher = setup_node
    
    # Simulate state transition 5 -> 6
    msg1 = TrafficLightDetector()
    msg1.event_state = 5  # Green state
    msg1.start_time = 1000
    
    msg2 = TrafficLightDetector()
    msg2.event_state = 6  # Green, Proceed state
    msg2.start_time = 2000
    
    # Call the callback for the first state (Green)
    node.traffic_light_callback(msg1)
    
    # Call the callback for the second state (Green, Proceed)
    node.traffic_light_callback(msg2)
    
    # Check if the state change message was published
    mock_publisher.publish.assert_called_once()
    
    # Retrieve the published message
    published_msg = mock_publisher.publish.call_args[0][0]
    
    # Assert the values in the published message
    assert published_msg.previous_state == 5
    assert published_msg.current_state == 6
    assert published_msg.state_to_platoon == 2  # Signal to start moving


def test_long_time_without_change(setup_node):
    node, mock_publisher = setup_node
    
    # Simulate long period with no state change (same event_state)
    msg = TrafficLightDetector()
    msg.event_state = 5  # Green state
    
    # Call the callback once for the same state, so no state change should occur
    node.traffic_light_callback(msg)

    # No state change, so no state change message should be published
    mock_publisher.publish.assert_not_called()

    # To ensure publish was not called multiple times, check call count
    assert mock_publisher.publish.call_count == 0


