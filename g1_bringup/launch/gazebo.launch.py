from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    xacro_file = PathJoinSubstitution([
        FindPackageShare("g1_description"),
        "urdf",
        "g1_upper.urdf.xacro"
    ])

    robot_description = {
        "robot_description": Command(["xacro", " ", xacro_file])
    }

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare("gazebo_ros"),
                "launch",
                "gazebo.launch.py"
            ])
        )
    )

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[robot_description]
    )

    spawn_entity = Node(
    package="gazebo_ros",
    executable="spawn_entity.py",
    output="screen",
    arguments=[
        "-topic", "robot_description",
        "-entity", "g1_upper",
        "-x", "0.0",
        "-y", "0.0",
        "-z", "2.0"
        ]
    )

    return LaunchDescription([
        gazebo,
        robot_state_publisher,
        spawn_entity
    ])