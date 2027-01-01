# Copyright (C) 2025, Robotic Arts
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# Author: Robert Vasquez Zavaleta

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution
from launch.actions import GroupAction
from launch_ros.parameter_descriptions import ParameterFile

def generate_launch_description():

    robot_id = LaunchConfiguration("robot_id")
    robot_prefix = LaunchConfiguration("robot_prefix")
    use_sim = LaunchConfiguration("use_sim")

    motion_primitives_config = ParameterFile(
        PathJoinSubstitution([
            FindPackageShare("nano_atom_navigation"),
            'config/maneuver/motion_primitives.yaml'
        ]),
        allow_substs=True,
    )

    motion_primitives = Node(
        package="motion_primitives",
        executable="motion_primitives",
        name="motion_primitives",
        parameters=[motion_primitives_config, {'use_sim_time': use_sim}],
        remappings=[
            ('cmd_vel', 'robot_base_controller/cmd_vel'),
            ('odom', 'robot_base_controller/odom'),
        ]
    )

    lifecycle_manager_motion_primitives = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_motion_primitives',
        output='screen',
        parameters=[
            {
                'use_sim_time': use_sim,
                'autostart': True,
                'node_names': ['motion_primitives'],
                'bond_timeout': 4.0, 
            }
        ]
    )

    group = GroupAction([
        motion_primitives,
        lifecycle_manager_motion_primitives
    ])

    return LaunchDescription([group])