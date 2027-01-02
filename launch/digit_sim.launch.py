import os
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    base_dir = os.path.expanduser('~/humanoid-truck-loading')
    urdf_path = os.path.join(base_dir, 'urdf', 'digit_model.urdf')
    controllers_yaml = os.path.join(base_dir, 'config', 'controllers.yaml')

    with open(urdf_path, 'r') as f:
        robot_description = f.read()

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='both',
        parameters=[
            {'robot_description': robot_description},
            {'use_sim_time': True},
        ],
    )

    control_node = Node(
        package='mujoco_ros2_control',
        executable='ros2_control_node',
        output='both',
        parameters=[
            {'use_sim_time': True},
            controllers_yaml,
        ],
        remappings=[('~/robot_description', '/robot_description')],
    )

    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
        output='screen',
    )

    effort_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['effort_controller', '--param-file', controllers_yaml],
        output='screen',
    )

    imu_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['imu_sensor_broadcaster', '--param-file', controllers_yaml],
    )

    return LaunchDescription([
        robot_state_publisher,
        control_node,
        joint_state_broadcaster_spawner,
        effort_controller_spawner,
        imu_spawner,
    ])
