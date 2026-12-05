import os

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    gazebo_launch = os.path.join(
        get_package_share_directory('gazebo_ros'),
        'launch',
        'gazebo.launch.py'
    )

    world_file = os.path.join(
        get_package_share_directory('warehouse_sim'),
        'worlds',
        'warehouse.sdf'
    )

    robot_model = os.path.join(
        get_package_share_directory('turtlebot3_gazebo'),
        'models',
        'turtlebot3_burger',
        'model.sdf'
    )

    start_gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(gazebo_launch),
        launch_arguments={'world': world_file}.items()
    )

    robot1 = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'robot1',
            '-file', robot_model,
            '-robot_namespace', '/robot1',
            '-x', '-4', '-y', '0', '-z', '0.01'
        ],
        output='screen'
    )

    robot2 = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'robot2',
            '-file', robot_model,
            '-robot_namespace', '/robot2',
            '-x', '4', '-y', '0', '-z', '0.01'
        ],
        output='screen'
    )

    return LaunchDescription([
        start_gazebo,
        TimerAction(
            period=8.0,
            actions=[robot1, robot2]
        )
    ])
