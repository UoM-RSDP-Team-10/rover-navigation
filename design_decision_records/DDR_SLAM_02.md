# DDR-SLAM-02 - Selection of SLAM Library

| Property               | Value                          |
|------------------------|--------------------------------|
| Decision ID            | DDR-SLAM-02                    |
| Decision Title         | Selection of SLAM Architecture |
| Proposal Date          | 12/11/26                       |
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

##### Disadvantages
- The scan-matching approach used may not be appropriate in all environments

#### B. Google Cartogropher


## 5. Evaluation

## 6. Conclusion

## 7. Review considerations

## 8. References

_This Design Decision was Written by George Chamberlain on 12/11/26_ <br>
_This Design Decision was Approved by PENDING on PENDING_