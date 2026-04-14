from launch import LaunchDescription
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    xacro_file = PathJoinSubstitution([
        FindPackageShare("g1_description"),
        "urdf",
        "g1_upper.urdf.xacro"
    ])

    rviz_config = PathJoinSubstitution([
        FindPackageShare("g1_bringup"),
        "rviz",
        "g1_upper.rviz"
    ])

    robot_description = {
        "robot_description": Command(["xacro ", xacro_file])
    }

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[robot_description]
    )

    joint_state_publisher_gui = Node(
    package="joint_state_publisher_gui",
    executable="joint_state_publisher_gui",
    output="screen"
)

    rviz2 = Node(
        package="rviz2",
        executable="rviz2",
        output="screen",
        arguments=["-d", rviz_config]
    )

    return LaunchDescription([
        joint_state_publisher_gui,
        robot_state_publisher,
        rviz2
    ])