# Traffic Light Responder Component
Integrates traffic light data from V2X reciever with the position of ego vehicle to know the exact event state that is corresponds to the vehicle based on its pose.

## Author
Saiprakash Reddy Rayavaram

### Input
|     Topic                   |     Message    |     Description                        |
|-----------------------------|----------------|----------------------------------------|
|     /signal_state | [ks_msgs/msg/SignalState.msg](https://git.hs-coburg.de/KickStart/ks_msgs/src/branch/main/msg/SignalState.msg)                      |     Information of Intersection, signal group and event state    |
| /ego_pose5 | [/geometry_msgs/PoseStamped.msg](http://docs.ros.org/en/noetic/api/geometry_msgs/html/msg/PoseStamped.html) | Pose of the ego vehicle in the model city coordinates |

## Processing
- It takes the information of intersection id, signal group and corresponding evenr state to that signal group. and the pose of the vehicle.
- It fiters the signal group based on the boundary boxes assigned to each signal group.
- When the position of the vehicle is the boundary box it takes the corresponding event state of the signal group.
- It publishes the specific intersection id, signal group and the event state with dynamic updates.

### Output
|     Topic                  |     Message    |     Description                                              |
|----------------------------|----------------|--------------------------------------------------------------|
| /signal_state5| [ks_msgs/msg/EgoSignalState.msg](https://git.hs-coburg.de/KickStart/ks_msgs/src/branch/main/msg/EgoSignalState.msg)                                          |     Information of specific intersection id, signal group and event state based on Pose of vehicle.        |

## Block Diagram
<div align="center">
    <img src="https://git.hs-coburg.de/KickStart/ks_traffic_light_responder/src/branch/main/images/Traffic_Light_Responder_Block_Diagram.png" width=800 height=250>
</div>


## Installations
Before implementing, we need to clone our ks_msgs, v2x, and ks_traffic_light_responder repository from the GitHub server to the local system using the command below.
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
ros2 topic echo /signal_state5
```
To visualize the topic name and nodes, run the command below.
```
rqt
```
## Rqt Node Graph
<div align="center">
    <img src="https://git.hs-coburg.de/KickStart/ks_traffic_light_responder/src/branch/main/images/Node%20Graph.png" width=700 height=300>
</div>