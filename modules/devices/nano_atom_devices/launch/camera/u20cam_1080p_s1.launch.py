#!/usr/bin/python3
# Copyright 2020, EAIBOT
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from launch.actions import GroupAction
from launch_ros.actions import Node
from launch import LaunchDescription
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterFile


def generate_launch_description():
    
    robot_id = LaunchConfiguration("robot_id")
    robot_prefix = LaunchConfiguration("robot_prefix")
    camera_id = LaunchConfiguration("camera_id")
    camera_uri = LaunchConfiguration("camera_uri")
    camera_info = LaunchConfiguration("camera_info")

    u20cam_1080p_s1_params = ParameterFile(
        PathJoinSubstitution([
            FindPackageShare("nano_atom_devices"),
            "config/camera/u20cam_1080p_s1/camera_params.yaml"
        ]),
        allow_substs=True,
    )

    usb_cam = Node(
        package="usb_cam",
        executable="usb_cam_node_exe",
        name=camera_id,
        output="screen",
        parameters=[u20cam_1080p_s1_params],
        remappings = [
            ('image_raw', [camera_id, '/color/image_raw']),
            ('image_raw/compressed', [camera_id, '/color/image_raw/compressed']),
            ('image_raw/compressedDepth', [camera_id, '/color/image_raw/compressedDepth']),
            ('image_raw/theora', [camera_id, '/color/image_raw/theora']),
            ('image_raw/zstd', [camera_id, '/color/image_raw/zstd']),
            ('camera_info', [camera_id, '/color/camera_info']),
        ]

    )

    group = GroupAction([
        usb_cam
    ])

    return LaunchDescription([group])