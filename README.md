# Traffic Light Responder Component
Integrates traffic light data from sensors and V2X input to stop at signals or pass through the intersection

## Description
|     Component     |     Traffic Light Responder                                                                                                                                                                                                                                                                                                    |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     Author        |     Sam Schwartz Arul Agastus                                                                                                                                                                                                                                                                                                  |
|     Input         |     Information of current and upcoming states of  Traffic light is been received                                                                                                                                                                                                                                              |
|     Processing    |     Through V2I Communication,    <div> If the signal is red, the   vehicle stop at the signal</div>    <div> If the signal is green, the   vehicle pass the intersection with or without platoon network </div>                                                                                                                                     |
|     Output        |     <div>Environment Mapper - Create a mapping of the surroundings based   on the detection module, V2X information, and localization.          </div><div> Platoon Planner - A platoon network is created based on traffic light information,   vehicle location, orientation, direction headed, and user input through V2V   Communication.</div>   |

### Input
|              |     Topic                   |     Message    |     Description                        |
|--------------|-----------------------------|----------------|----------------------------------------|
|     Input    |     /traffic_light_state    |                |     Traffic light   status received    |

### Output
|               |     Topic                  |     Message    |     Description                                              |
|---------------|----------------------------|----------------|--------------------------------------------------------------|
|     Output    |     /environment_update    |                |     Mapping the environment   with the help of sensor fusion    |
|     Output    |     /platoon_network       |                |     Form a   platoon network based on traffic lights         |