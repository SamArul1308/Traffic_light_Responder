# Traffic Light Responder Component
Integrates traffic light data from sensors and V2X input to stop at signals or pass through the intersection

## Description
|     Component     |     Traffic Light Responder                                                                                                                                                                                                                                                                                                    |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|                                                                                                                                                                                                                                                                                                  
|     Input         |     Information of current and upcoming states of  Traffic light is been received                                                                                                                                                                                                                                              |
|     Processing    |     Through V2I Communication,    <div> If the signal is red, the   vehicle stop at the signal</div>    <div> If the signal is green, the   vehicle pass the intersection with or without platoon network </div>                                                                                                                                     |
|     Output        |     <div>Environment Mapper - Create a mapping of the surroundings based   on the detection module, V2X information, and localization.          </div><div> Platoon Planner - A platoon network is created based on traffic light information,   vehicle location, orientation, direction headed, and user input through V2V   Communication.</div>   |

## Author
Sam Schwartz Arul Agastus

### Input
|     Topic                   |     Message    |     Description                        |
|-----------------------------|----------------|----------------------------------------|
|     /traffic_light_detector | [ks_msgs/msg/TrafficLightDetector.msg](https://git.hs-coburg.de/KickStart/ks_msgs/src/branch/main/msg/TrafficLightDetector.msg)                      |     Traffic light status received for the specific signal, where the vehicle is headed    |

### Output
|     Topic                  |     Message    |     Description                                              |
|----------------------------|----------------|--------------------------------------------------------------|
|     /Platoon_planner       | [std_msgs/msg/String.msg](https://github.com/ros2/common_interfaces/blob/rolling/std_msgs/msg/String.msg)                                          |     Form a   platoon network based on traffic lights status         |