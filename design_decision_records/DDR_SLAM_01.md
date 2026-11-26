# DDR-SLAM-01 - Selection of SLAM Sensor Fusion

| Property               | Value                          |
|------------------------|--------------------------------|
| Decision ID            | DDR-SLAM-01                    |
| Decision Title         | Selection of SLAM Sensor Fusion|
| Proposal Date          | 10/11/26                       |
| Status                 | Pending                        |
| Date Accepted/Rejected | Pending                        |
| Accepted/Rejected by   | Pending                        |

## 1. Summary

SLAM Stands for Simultaneous Localisation And Mapping. It refers to the task of generating a representation of the environment the robot resides in while simultaneously estimating the robot's position within that map. This is done with a combination of external sensors such as LiDAR and Cameras, and internal sensors such as wheel odometry and IMU data. Which sensors (especially external sensors) has a large impact on the capability of the SLAM, the computation required, and the resulting map. This DDR goes over the key options available to this project and aims to choose the most appropriate.

Given the hardware provided for this project, there are 4 options for SLAM that have been identified:
- A: 2D LiDAR SLAM using the RPLIDAR provided
- B: Pure visual SLAM using the RGB camera in-built camera
- C: RGB-D visual SLAM using the RealSense depth camera provided
- D: LiDAR-visual SLAM that uses sensor fusion to combine multiple sensors

## 2. Requirements

| ID         | Requirement                                                                        | Priority   |
|------------|------------------------------------------------------------------------------------|------------|
| SLAM-01-01 | The SLAM system needs to generate a 2D occupancy grid representing the environment | Required   |
| SLAM-01-02 | The robot's position shall be estimated only from sensor measurement and odometry  | Required   |
| SLAM-01-03 | The SLAM system should aim to minimise localisation and mapping errors             | Required   |
| SLAM-01-04 | The system should support feedback to minimise drift                               | Preferable |
| SLAM-01-05 | The system must operate in real time on the computing hardware                     | Required   |
| SLAM-01-06 | The system must integrate with ROS2                                                | Required   |


## 3. Assumptions and constraints

#### Assumptions
- The operating environment consists of static obstacles and foamcore walls
- The lighting conditions of the lab are bright enough for visual SLAM to work (i.e. the lights are on)

#### Constraints
- All computation must be done on the Intel NUC or the Jetson

## 4. Options considered

#### A: 2D LiDAR SLAM

Use 2D laser scans from the LiDAR, odometry, and imu data to construct a map of the environment as the rover explores.

##### Advantages
- Existing libary (SLAM Toolbox) with good ROS2 integration
- Directly supports 2D Occupancy grids
- Can support feedback (loop closure)
- Relatively low computational requirements

##### Disadvantages
- Limited to observable geometry of the LiDAR - view could be blocked by other components such as the manipulator
- Can experience ambiguity if the geometry is not distinctive enough
- Does not exploit readily available camera information

#### B: Pure visual (RGB) SLAM

Use the front-facing RGB camera in built to the rover for visual SLAM

##### Advantages
- Can exploit visual features not represented by LiDAR geometry

##### Disadvantages
- No depth information causes scale ambiguity
- Depends on distinctive visual features
- Sensitive to illumination
- Requires additional processing to generate a 2D occupancy map
- Less established ROS2 integration

#### C: Visual depth (RGB-D) SLAM

Use the RealSense depth camera for visual SLAM

##### Advantages
- Can exploit visual features not represented by LiDAR geometry
- Provides 3D mapping capability

##### Disadvantages
- Relatively larger computational requirements from image processing
- Depends on distinctive visual features
- Sensitive to illumination
- Requires additional processing to generate a 2D occupancy map
- Less established ROS2 integration

#### D: LiDAR-visual SLAM via sensor fusion

##### Advantages
- Combines geometric and visual information
- Exploits multiple sensors which will already be available anyway
- Can provide more robust loop closure

##### Disadvantages
- Greater computational requirements
- Requires additional sensor calibration
- Increased number of failure nodes
- Highest computational cost
- Environment may not be complicated enough to warrant a more capable system

## 5. Evaluation

The following criteria and weightings were chosen for evaluation. The weighting is scored between 1 and 5 and is included in brackets after each criterion

- Mapping suitability (5)
- Localisation reliability (5)
- Feedback capability (4)
- Computational efficiency (4)
- ROS2 integration (3)
- Implementation complecity (2)

The evaluation was done via a Pugh matrix, where scores were assigned to each option for each criteria. The results are given below:

| Option                    | Weighting | A   | B  | C  | D  |
|---------------------------|-----------|-----|----|----|----|
| Mapping Suitability       | 5         | 5   | 3  | 3  | 5  |
| Localisation reliability  | 5         | 4   | 3  | 3  | 5  |
| Feedback capability       | 4         | 4   | 4  | 4  | 5  |
| Computational efficiency  | 4         | 5   | 4  | 3  | 2  |
| ROS2 integration          | 3         | 5   | 4  | 3  | 3  |
| Implementation complexity | 2         | 5   | 4  | 3  | 3  |
| Total                     |           | 106 | 87 | 73 | 93 |

## 6. Conclusion
As a result of this analysis, 2D LiDAR SLAM will be the method taken forward. At this stage it is deemed that the visual SLAM does not provide any clear cut advantages over LiDAR SLAM, and incorporating the two does not provide additional benefit to warrant the increased complexity of the system.

## 7. Review considerations
This decision is subject to review if the following conditions occur: 
- LiDAR only SLAM proves to be insufficient to map the environment
- LiDAR only SLAM gives insufficient localisation for downstream tasks such as navigation
- If occupancy mapping proves to be insufficient
- There is a clear and demonstrable improvement when incorporating visual information into the SLAM

## 8. References
1. SLAM Toolbox: https://github.com/SteveMacenski/slam_toolbox
2. RTAB-Map: https://github.com/introlab/rtabmap_ros
3. ORB-SLAM3: https://doi.org/10.1109/TRO.2021.3075644
4. Nav2: https://docs.nav2.org/

_This Design Decision was Written by George Chamberlain on 10/11/26_ <br>
_This Design Decision was Approved by PENDING on PENDING_