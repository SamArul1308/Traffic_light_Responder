# Traffic Light Responder Component
Integrates traffic light data from sensors and V2X input to stop at signals and pass through the intersection

## Author
Sam Schwartz Arul Agastus

## Installations
Before implementing, we need to clone our ks_msgs, V2x and  ks_traffic_light_responder repository from the GitHub server to the local system, by giving the command below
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
Run the rosbag file and execute by giving the following commands for subcribing spat and publishing cam messages
```
ros2 run ks_traffic_light_responder responder 
```

## Component Interface
<div align="center">
    <img src="Node_Visualization.png" width=800 height=100>
</div>
                                                                                                                                                                                                                                                                                                 



### Input
|     Topic                   |     Message    |     Description                        |
|-----------------------------|----------------|----------------------------------------|
|     /traffic_light_detector | [ks_msgs/msg/TrafficLightDetector.msg](https://git.hs-coburg.de/KickStart/ks_msgs/src/branch/main/msg/TrafficLightDetector.msg)                      |     Traffic light status received for the specific signal, where the vehicle is headed    |

## Processing
Through V2I Communication, <div> If the signal is red, the vehicle stop at the signal</div><div> It creates a new platoon with respect to the event state 3</div><div>If the signal is green, the vehicle pass the intersection with platoon network with respect to the event state 6</div><div>Upon receiving the messages It compares the current event state and the previous event state</div><div>it calculates the time of change between the event states </div> 

### Output
|     Topic                  |     Message    |     Description                                              |
|----------------------------|----------------|--------------------------------------------------------------|
| /traffic_light_state_change| [ks_msgs/msg/TrafficLightStateChange.msg](https://github.com/ros2/common_interfaces/blob/rolling/std_msgs/msg/String.msg)                                          |     Form a platoon network based on traffic lights status         |