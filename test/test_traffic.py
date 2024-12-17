import pytest
from unittest.mock import MagicMock
import rclpy
from ks_msgs.msg import SignalState, EgoSignalState
from geometry_msgs.msg import PoseStamped
from ks_traffic_light_responder.responder_file import TrafficLightResponder  

@pytest.fixture
def mock_node():
    # Initialize rclpy and create a node for testing
    rclpy.init()
    node = TrafficLightResponder()
    yield node
    node.destroy_node()
    rclpy.shutdown()


@pytest.fixture
def mock_publisher(mock_node):
    # Mock the publisher for testing
    mock_node.state_change_publisher = MagicMock()
    return mock_node.state_change_publisher


@pytest.fixture
def mock_node():
    rclpy.init()
    node = TrafficLightResponder()
    
    # Set up signal group boundaries for testing
    node.signal_group_boundaries = {
        1: {
            2: {'xmin': 0, 'xmax': 10, 'ymin': 0, 'ymax': 20}
        }
    }
    
    # Mock the publisher for testing
    node.state_change_publisher = MagicMock()
    
    # Ensure that the publisher is set up correctly
    node.create_publisher(EgoSignalState, '/signal_state5', 10)  # Adjust topic name and QoS as needed
    node.state_change_publisher = MagicMock()  # Mock the publisher again if needed
    
    yield node
    node.destroy_node()
    rclpy.shutdown()

@pytest.fixture
def mock_pose_message():
    # Create a sample PoseStamped message for ego vehicle position
    pose_msg = PoseStamped()
    pose_msg.pose.position.x = 5.0
    pose_msg.pose.position.y = 10.0
    pose_msg.pose.position.z = 0.0
    return pose_msg


@pytest.fixture
def mock_signal_state_message():
    # Create a sample SignalState message
    signal_state_msg = SignalState()
    signal_state_msg.intersection_id = 1
    signal_state_msg.signal_group = 2
    signal_state_msg.event_state = 6  # Example event state as integer 6
    return signal_state_msg


def test_pose_callback(mock_node, mock_pose_message):
    mock_node.pose_callback(mock_pose_message)
    assert mock_node.ego_position == (5.0, 10.0)


def test_traffic_light_callback(mock_node, mock_pose_message, mock_signal_state_message, mock_publisher):
    mock_node.pose_callback(mock_pose_message)
    mock_node.traffic_light_callback(mock_signal_state_message)
    
    # Check that the state change publisher was called with the correct signal state
    mock_publisher.publish.assert_called_once()
    # Extract the published message
    published_message = mock_publisher.publish.call_args[0][0]
    
    # Check that the message has the correct values
    assert published_message.intersection_id == 1
    assert published_message.signal_group == 2
    assert published_message.event_state == 6


def test_signal_group_identification(mock_node, mock_pose_message, mock_signal_state_message, mock_publisher):

    mock_pose_message.pose.position.x = 3.5
    mock_pose_message.pose.position.y = 1.0
    mock_node.pose_callback(mock_pose_message)

    mock_node.traffic_light_callback(mock_signal_state_message)
    mock_publisher.publish.assert_called_once()

    published_message = mock_publisher.publish.call_args[0][0]
    assert published_message.signal_group == 2

def test_traffic_light_responder(mock_node, mock_pose_message, mock_signal_state_message):
    # Step 1: Publish position data for the ego vehicle
    mock_node.pose_callback(mock_pose_message)
    
    # Step 2: Publish signal state data
    mock_node.traffic_light_callback(mock_signal_state_message)
    
    # Step 3: Check that the state change publisher was called with the correct signal state
    mock_node.state_change_publisher.publish.assert_called_once()
   
    # Extract the published message
    published_message = mock_node.state_change_publisher.publish.call_args[0][0]
    
    # Expected result: Check that the published message has the correct values
    assert published_message.intersection_id == 1
    assert published_message.signal_group == 2
    assert published_message.event_state == 6


if __name__ == "__main__":
    pytest.main()

