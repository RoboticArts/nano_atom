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
from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution, PythonExpression
from launch_ros.substitutions import FindPackageShare
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch_ros.actions import PushRosNamespace
from launch.actions import GroupAction
from launch.conditions import IfCondition

def generate_launch_description():

    declared_arguments = []

    declared_arguments.append(
        DeclareLaunchArgument(
            "robot_id",
            default_value=EnvironmentVariable(
                "ROBOT_ID", 
                default_value="robot"
            ),
            description="Name for launch and config resources"
        )
    )

    declared_arguments.append(
        DeclareLaunchArgument(
            "use_sim",
            default_value=EnvironmentVariable(
                "ROBOT_USE_SIM", 
                default_value="true"
            ),
            description="Enable simulation"
        )
    )

    declared_arguments.append(
        DeclareLaunchArgument(
            "run_media",
            default_value=EnvironmentVariable(
                "ROBOT_COMMUNICATIONS_RUN_MEDIA",
                default_value="false"
            ),
            description="Run media streaming"
        )
    )

    declared_arguments.append(
        DeclareLaunchArgument(
            "media_address",
            default_value=EnvironmentVariable(
                "ROBOT_COMMUNICATIONS_MEDIA_IP", 
                default_value="0.0.0.0"
            ),
            description="Streaming media address"
        )
    )

    declared_arguments.append(
        DeclareLaunchArgument(
            "media_port",
            default_value=EnvironmentVariable(
                "ROBOT_COMMUNICATIONS_MEDIA_PORT", 
                default_value="8081"
            ),
            description="Streaming media port"
        )
    )

    robot_id = LaunchConfiguration("robot_id")
    use_sim = LaunchConfiguration("use_sim")
    run_media = LaunchConfiguration("run_media")
    media_address = LaunchConfiguration("media_address")
    media_port = LaunchConfiguration("media_port")

    robot_prefix = PythonExpression(["'", robot_id, "/'"])

    media = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                 FindPackageShare('nano_atom_communications'), 'launch/media/media.launch.py'
            ])
        ),
        launch_arguments={
            'robot_id': robot_id,
            'robot_prefix': robot_prefix,
            'use_sim': use_sim,
            'media_address': media_address,
            'media_port': media_port,
        }.items(),
        condition=IfCondition(run_media)
    )

    group = GroupAction([
        PushRosNamespace(LaunchConfiguration('robot_id')),
        media,
    ])

    return LaunchDescription(declared_arguments + [group])