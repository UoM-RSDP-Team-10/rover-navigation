# DDR-SLAM-03 - Selection of Navigation Library

| Property               | Value                          |
|------------------------|--------------------------------|
| Decision ID            | DDR-SLAM-02                    |
| Decision Title         | Selection of Navigation Library |
| Proposal Date          | 4/12/26                       |
| Status                 | Pending                        |
| Date Accepted/Rejected | Pending                        |
| Accepted/Rejected by   | Pending                        |

## 1. Summary


## 2. Requirements

| ID         | Requirement                                                                        | Priority   |
|------------|------------------------------------------------------------------------------------|------------|
| SLAM-03-01 | The navigation library must be capable of global path planning | Required   |
| SLAM-03-02 | The navigation library must be capable of local path following | Required |
| SLAM-03-03 | The navigation library should support costmaps to represent unsafe/undesirable areas | Preferable |
| SLAM-03-04 | The navigation library should support recovery mechanisms | Required|
| SLAM-03-05 | The navigation library must support goal management | Required |
| SLAM-03-06 | The navigation algorithm should integrate well with ROS2 and SLAM toolbox | If possible | 

## 3. Assumptions and constraints

#### Assumptions
- The operating environment consists of static obstacles and foamcore walls
- The lighting conditions of the lab are bright enough for visual SLAM to work (i.e. the lights are on)
- The decision of DDR-SLAM-01 to use LiDAR SLAM is in place.
- The decision of DDR-SLAM-02 to use SLAM toolbox is in place.

#### Constraints
- All computation must be done on the Intel NUC or the Jetson

## 4. Options considered

#### A. Nav2

Nav2 provides a complete navigation framework for ROS2. It supports a modular architecture where individual parts of the software (e.g. Planner, Controller, Costmaps, Behaviour server, etc.) can be configured separately

##### Advantages
- Supports multiple different algorithms (e.g. Dijkstra, A*, Theta*, etc. for navigation, MPPI, Regulated Pure pursuit, etc. for controllers)
- Offers a complete navigation framework
- Extensive documentation
- Direct integration with both ROS2 and SLAM toolbox
- Built in recovery behaviour and goal management

##### Disadvantages
- Complex architecture
- Very large number of parameters means parameter tuning is difficult and time-consuming
- Multiple interacting components can cause issues such as race conditions on start-up

#### B. EasyNav

EasyNav was designed as an alternative to Nav2, with a stronger emphasis on modularity. It supports different map representations and aims to provide a complete navigation system

##### Advantages
- Designed to be a complete navigation framework
- Modular design
- ROS2 integration
- Handles recovery and goal management
- Offers more complex map representations

##### Disadvantages
- Less documentation than Nav2
- More difficult to integrate with SLAM toolbox
- Additional mapping functionality not relevant to our use case

#### C. Move Base Flex (MBF)
A navigation framework originally from ROS1, which acts to abstract navigation, providing interfaces through which navigation algorithms can be executed

##### Advantages
- Highly customisable
- Direct ROS2 integration
- Flexible interfaces
- Can integrate SLAM toolbox easily

##### Disadvantages
- Not a complete stack - does not contain costmap components
- More complicated to integrate

#### D. Mobile Robot Programming Tasks (MRPT)

MRPT provides algorithms and supporting software for localisation, mapping, path planning, and navigation.

##### Advantages
- Provides established algorithms
- Supports ROS2
- Flexible architecture allows custom navigation
- Provides alternatives to grid-based path planning

##### Disadvantages
- Difficult to integrate with SLAM toolbox
- Greater difficulty of implementation and integration
- Flexibility exceeds what is required for this project

#### E. Custom Navigation stack
Much like for SLAM, it is possible to design our own custom navigation stack. However, similarly to the case for SLAM, this is an unnecessary choice. There already exists a wide range of navigation stacks available, and as such the time and complexity of writing a custom software stack has been ruled out as infeasible for this project. This option therefore does not appear in the Pugh matrix.

## 5. Evaluation

The following criteria and weightings were chosen for evaluation. The weighting is scored between 1 and 5 and is included in brackets after each criterion

- Navigation Functionality (5)
- Navigation reliability (5)
- ROS2 and SLAM toolbox integration (3)
- Recovery capabilities (3)
- Computational efficiency (2)
- Implementation complexity (2)

The evaluation was done via a Pugh matrix, where scores were assigned to each option for each criteria. The results are given below:

| Option                    | Weighting | A   | B  | C  | D  |
|---------------------------|-----------|-----|----|----|----|
| Navigation functionality  | 5           | 5   | 5  | 3  | 4  |
| Navigation reliability        | 5       | 5   | 5  | 4  | 4  |
| ROS2/SLAM integration     |    3        | 5   | 4  | 5  | 3  |
| Recovery capabilities  | 3              | 5   | 5  | 5  | 5  |
| Computational efficiency | 2            | 4   | 4  | 5  | 4  |
| Implementation complexity | 2           |  4  | 5  | 2  | 3  |
| Total                     |            | 96 | 93 | 79  | 78 |


## 6. Conclusion
The 2 best choices are clearly Nav2 and EasyNav, due to their broad functionality and ease of implementation. Nav2 is the choice taken forward for this project due to its native integration with SLAM toolbox simplifying the implementation
## 7. Review considerations
This decision is subject to review if the following conditions occur:
- Nav2 gives poor performance in any of the key functionalities (path planning, control, goal management, recovery)
- Other subsystems in the project have unforeseen dependencies that Nav2 cannot support
- Nav2 proves to have too high a computational cost and other, lighter architecture is required

Additionally this DDR must be reviewed if DDR-SLAM-01  or DDR-SLAM-02 are changed, as the decision here directly depends on their result.

## 8. References
1. Nav2: https://github.com/ros-navigation/navigation2
2. Nav2 Docs: https://docs.nav2.org/
3. EasyNav: https://github.com/EasyNavigation/EasyNavigation
4. EasyNav Docs: https://easynavigation.github.io/latest/index.html
5. Move Base Flex: https://github.com/naturerobots/move_base_flex
6. MRPT: https://github.com/mrpt-ros-pkg/mrpt_navigation

_This Design Decision was Written by George Chamberlain on 4/12/26_ <br>
_This Design Decision was Approved by PENDING on PENDING_