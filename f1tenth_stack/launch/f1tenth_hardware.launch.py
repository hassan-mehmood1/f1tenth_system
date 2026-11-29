# MIT License

# Copyright (c) 2025 Hongrui Zheng

# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:

# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.

# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    config_directory = os.path.join(
        get_package_share_directory('f1tenth_stack'), 'config')

    joy_config = os.path.join(config_directory, 'joy_teleop.yaml')
    vesc_config = os.path.join(config_directory, 'vesc.yaml')
    sensors_config = os.path.join(config_directory, 'sensors.yaml')
    mux_config = os.path.join(config_directory, 'mux.yaml')

    arguments = [
        DeclareLaunchArgument(
            'joy_config',
            default_value=joy_config,
            description='Joystick and teleop node parameters'),
        DeclareLaunchArgument(
            'vesc_config',
            default_value=vesc_config,
            description='VESC node parameters'),
        DeclareLaunchArgument(
            'sensors_config',
            default_value=sensors_config,
            description='LiDAR node parameters'),
        DeclareLaunchArgument(
            'mux_config',
            default_value=mux_config,
            description='Ackermann command mux parameters'),
    ]

    nodes = [
        Node(
            package='joy',
            executable='joy_node',
            name='joy',
            parameters=[LaunchConfiguration('joy_config')]),
        Node(
            package='joy_teleop',
            executable='joy_teleop',
            name='joy_teleop',
            parameters=[LaunchConfiguration('joy_config')]),
        Node(
            package='vesc_ackermann',
            executable='ackermann_to_vesc_node',
            name='ackermann_to_vesc_node',
            parameters=[LaunchConfiguration('vesc_config')]),
        Node(
            package='vesc_ackermann',
            executable='vesc_to_odom_node',
            name='vesc_to_odom_node',
            parameters=[LaunchConfiguration('vesc_config')]),
        Node(
            package='vesc_driver',
            executable='vesc_driver_node',
            name='vesc_driver_node',
            parameters=[LaunchConfiguration('vesc_config')]),
        Node(
            package='urg_node',
            executable='urg_node_driver',
            name='urg_node',
            parameters=[LaunchConfiguration('sensors_config')]),
        Node(
            package='ackermann_mux',
            executable='ackermann_mux',
            name='ackermann_mux',
            parameters=[LaunchConfiguration('mux_config')]),
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='static_baselink_to_laser',
            arguments=[
                '0.27', '0.0', '0.11', '0.0', '0.0', '0.0',
                'base_link', 'laser']),
    ]

    return LaunchDescription(arguments + nodes)
