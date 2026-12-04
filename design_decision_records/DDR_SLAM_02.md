# DDR-SLAM-02 - Selection of SLAM Library

| Property               | Value                          |
|------------------------|--------------------------------|
| Decision ID            | DDR-SLAM-02                    |
| Decision Title         | Selection of SLAM Library |
| Proposal Date          | 4/12/26                       |
| Status                 | Pending                        |
| Date Accepted/Rejected | Pending                        |
| Accepted/Rejected by   | Pending                        |

## 1. Summary

There exist a large number of libraries available to use for running SLAM, each with their own merits. This DDR aims to decide the best library for the Leo Rover project. This decision is heavily influenced by the result of DDR-SLAM-01, and should not be accepted until DDR-SLAM-01 is accepted first.


## 2. Requirements

| ID         | Requirement                                                                        | Priority   |
|------------|------------------------------------------------------------------------------------|------------|
| SLAM-02-01 | The SLAM library must integrate with ROS2 | Required   |
| SLAM-02-02 | The SLAM library must support LiDAR SLAM in accordance with DDR-SLAM-01 | Required |
| SLAM-02-03 | The SLAM library should support loop-closure to compensate for odometry-drift | Preferable |
| SLAM-02-04 | The SLAM library should be computationally feasible to run on the hardware provided | Required|
| SLAM-02-05 | The SLAM library should integrate well with available navigation software | If possible |


## 3. Assumptions and constraints

#### Assumptions
- The operating environment consists of static obstacles and foamcore walls
- The lighting conditions of the lab are bright enough for visual SLAM to work (i.e. the lights are on)
- The decision of DDR-SLAM-01 to use LiDAR SLAM is in place.

#### Constraints
- All computation must be done on the Intel NUC or the Jetson

## 4. Options considered

#### A. SLAM Toolbox

SLAM Toolbox uses LiDAR Scans and odometry to create a 2D Occupancy map of its environment, based on the openkarto algorithm.

##### Advantages
- Specifically created for 2D SLAM, which per DDR-SLAM-01 will be used in our project
- Uses scan-matching (compares consecutive LiDAR Scans) to improve estimate of robot movement
- Supports loop closure and pose-graph optimisation to adjust estimated poses based on returning to a previous location
- Well integrated with ROS2 and navigation packages such as Nav2
- High quality documentation
- Can incorporate all LiDAR, IMU, and Odometry data

##### Disadvantages
- The scan-matching approach used may not be appropriate in all environments

#### B. Google Cartogropher

Cartographer is Google's SLAM system, and operates similarly to SLAM toolbox

##### Advantages
- Graph based SLAM architecture
- Also support loop-closure and pose-graph optimisation
- Dedicated ROS2 integration
- Can incorporate all LiDAR, IMU, and Odometry Data

##### Disadvantages
- More complicated to configure than SLAM toolbox
- Less well integrated with Navigation software such as Nav2
- 3D functionality is unnecessary bloat

#### C. MOLA 2D
MOLA (Modular Optimisation framework for Localisation and mApping) is a SLAM package specifically designed for 2D LiDAR SLAM, based on a pose graph

##### Advantages
- Specifically designed for 2D LiDAR SLAM
- Also supports loop-closure and pose-graph optimisation
- Highly configurable
- Dedicated ROS2 integration

##### Disadvantages
- Relatively new software with smaller community means less documentation
- Less well integrated with Navigation software such as Nav2
- Much of the additional functionality in MOLA is not relevant to our project.

#### D. Custom SLAM software
There is also the option to write custom SLAM software for our application. However this option has been ruled out. There exists a wide variety of open source SLAM packages that are suitable for our use case, and as such the time and complexity of writing a custom SLAM package has been ruled out as infeasible for this project. This option consequently does not appear in the Pugh matrix.

## 5. Evaluation

The following criteria and weightings were chosen for evaluation. The weighting is scored between 1 and 5 and is included in brackets after each criterion

- Suitability to 2D LiDAR SLAM (5)
- Feedback/Loop-Closure capability (5)
- ROS2 integration (3)
- Navigation software integration (3)
- Implementation complexity (2)

The evaluation was done via a Pugh matrix, where scores were assigned to each option for each criteria. The results are given below:

| Option                    | Weighting | A   | B  | C  |
|---------------------------|-----------|-----|----|----|
| Suitability to 2D LiDAR SLAM  | 5     | 5   | 5  | 5  |
| Feedback Capability        | 5        | 5   | 5  | 5  |
| ROS2 integration              | 3     | 5   | 5  | 5  |
| Navigation software integration  | 3  | 5   | 3  | 2  |
| Implementation complexity | 2         | 5   | 3  | 2  |
| Total                     |           | 90 | 80 | 75 |


## 6. Conclusion
This analysis shows that SLAM toolbox is the clear choice. This was to be expected as it is extremely well established for robotics tasks and hence highly suitable for our application. The additional features offered by alternative packages are not relevant for our use case, and come at the cost of more complicated integration and implementation.
## 7. Review considerations
This decision is subject to review if the following conditions occur:
- SLAM Toolbox gives poor localisation or mapping 
- SLAM Toolbox does not integrate with other packages used in the project
- Other subsystems in the project require functionality that is not provided by SLAM toolbox

Additionally this DDR must be reviewed if DDR-SLAM-01 is changed, as the decision here directly depends on its result.

## 8. References
1. SLAM Toolbox: https://github.com/SteveMacenski/slam_toolbox
2. Google Cartographer: https://github.com/ros2/cartographer
3. MOLA: https://github.com/MOLAorg/mola_mapper_2d

_This Design Decision was Written by George Chamberlain on 4/12/26_ <br>
_This Design Decision was Approved by PENDING on PENDING_