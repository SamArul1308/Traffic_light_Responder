# Traffic Light Responder Component
Integrates traffic light data from sensors and V2X input to stop at signals and pass through the intersection

## Author
Sam Schwartz Arul Agastus

### Input
|     Topic                   |     Message    |     Description                        |
|-----------------------------|----------------|----------------------------------------|
|     /traffic_light_detector | [ks_msgs/msg/TrafficLightDetector.msg](https://git.hs-coburg.de/KickStart/ks_msgs/src/branch/main/msg/TrafficLightDetector.msg)                      |     Traffic light status received for the specific signal, where the vehicle is headed    |

## Processing
Through V2I Communication, 
- If the signal is red, the vehicle stop at the signal 
- It creates a new platoon with respect to the event state "3".
- If the signal is green, the vehicle pass the intersection with platoon network with respect to the event state "6".
- Upon receiving the messages it compares the current and the previous event state to calculate the time of change between them.

### Output
|     Topic                  |     Message    |     Description                                              |
|----------------------------|----------------|--------------------------------------------------------------|
| /traffic_light_state_change| [ks_msgs/msg/TrafficLightStateChange.msg](https://github.com/ros2/common_interfaces/blob/rolling/std_msgs/msg/String.msg)                                          |     Form a platoon network based on traffic lights status         |

## Block Diagram
<div align="center">
    <img src="Block Diagram.png" width=800 height=100>
</div>


## Installations
Before implementing, we need to clone our ks_msgs, V2x, and ks_traffic_light_responder repository from the GitHub server to the local system using the command below.
```
git clone https://git.hs-coburg.de/KickStart/ks_msgs.git
git clone https://git.hs-coburg.de/KickStart/ks_traffic_light_responder.git
git clone https://git.hs-coburg.de/Autonomous_Driving/v2x.git
```
Next build the packages and source the file
```
colcon build
source intall/setup.bash
```
Run the rosbag file and execute the following commands below for subscribing and publishing messages.
```
ros2 run ks_traffic_light_responder responder 
```
By providing the following command below, you can view the messages that is being published.
```
ros2 topic echo /traffic_light_state_change
```
To visualize the topic name and nodes, run the command below.
```
rqt
```
## Rqt Node Graph
<div align="center">
    <img src="Rqt Node graph.jpg" width=700 height=400>
</div>