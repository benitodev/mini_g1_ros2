# G1 Upper Body

Educational ROS 2 project inspired by the Unitree G1 humanoid, focused on modeling and understanding a simplified **upper body**: torso, left arm, and right arm.

This project is not intended to replicate the full commercial robot stack. The goal is to build a **small, clear, modular, and explainable** humanoid upper-body model for learning, simulation, and portfolio purposes.

## Project Goals

- Learn **URDF/Xacro** in a real robot-inspired project
- Understand **links, joints, frames, transforms, and kinematic chains**
- Visualize the robot correctly in **RViz2**
- Later extend the model to **Gazebo**
- Later integrate **ros2_control**
- Build a project that is professional, modular, and easy to explain in interviews

## Current Scope

This repository currently focuses on:

- Torso
- Left arm
- Right arm

Not included yet:

- Head
- Legs
- Full humanoid locomotion
- Navigation / Nav2
- SLAM
- Advanced controllers
- Full hardware integration

## Inspiration and References

This project is inspired by:

- **Unitree G1** as a mechanical and conceptual reference
- **OM1 ROS 2 SDK** as an architectural inspiration
- Official Unitree robot description assets for understanding naming, meshes, and joint structure

This repository is a **learning-oriented custom implementation**, not a copy of any official repository.

## Workspace Structure

Current structure:

```text
g1_upper_body/
├── g1_bringup/
├── g1_control/
├── g1_description/
├── g1_sim/
├── README.md
```
## Package Overview

### g1_description

Contains the robot description:

URDF/Xacro files
meshes
link/joint definitions
robot structure

### g1_bringup

Contains launch and visualization tools:

RViz launch files
robot_state_publisher
joint_state_publisher
display configuration

### g1_control

Reserved for future control integration:

ros2_control
controllers
command interfaces

### g1_sim

Reserved for future simulation integration:

Gazebo-related files
simulation launch files
physics-oriented configuration

## Robot Modeling Approach

The robot is modeled as a kinematic tree made of:

Links: rigid bodies
Joints: connections between links

Current upper body structure conceptually follows this logic:

```text
base_link
└── torso_link
    ├── left arm chain
    │   ├── left_shoulder_pitch_link
    │   ├── left_shoulder_roll_link
    │   ├── left_shoulder_yaw_link
    │   ├── left_elbow_link
    │   └── left_wrist_roll_hand_link
    └── right arm chain
        ├── right_shoulder_pitch_link
        ├── right_shoulder_roll_link
        ├── right_shoulder_yaw_link
        ├── right_elbow_link
        └── right_wrist_roll_hand_link
```