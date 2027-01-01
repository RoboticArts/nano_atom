# Copyright (C) 2025, Robotic Arts
#
# This file is part of nano_atom.
#
# nano_atom is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# nano_atom is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with nano_atom.  If not, see <http://www.gnu.org/licenses/>.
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
            "run_goal",
            default_value=EnvironmentVariable(
                "ROBOT_NAVIGATION_RUN_GOAL",
                default_value="true"
            ),
            description="Run nav2 for simple goals"
        )
    )

    declared_arguments.append(
        DeclareLaunchArgument(
            "run_maneuver",
            default_value=EnvironmentVariable(
                "ROBOT_NAVIGATION_RUN_MANEUVER",
                default_value="true"
            ),
            description="Run maneuver capabilities"
        )
    )

    robot_id = LaunchConfiguration("robot_id")
    use_sim = LaunchConfiguration("use_sim")
    run_goal = LaunchConfiguration("run_goal")
    run_maneuver = LaunchConfiguration("run_maneuver")

    robot_prefix = PythonExpression(["'", robot_id, "/'"])

    goal = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                 FindPackageShare('nano_atom_navigation'), 
                 'launch/goal/goal.launch.py'
            ])
        ),
        launch_arguments={
            'robot_id': robot_id,
            'robot_prefix': robot_prefix,
            'use_sim': use_sim,
            'run_mission': "false",
        }.items(),
        condition=IfCondition(run_goal)
    )

    maneuver = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                 FindPackageShare('nano_atom_navigation'),
                 'launch/maneuver/maneuver.launch.py'
            ])
        ),
        launch_arguments={
            'robot_id': robot_id,
            'robot_prefix': robot_prefix,
            'use_sim': use_sim,
        }.items(),
        condition=IfCondition(run_maneuver)
    )

    group = GroupAction([
        PushRosNamespace(LaunchConfiguration('robot_id')),
        goal,
        maneuver,
    ])

    return LaunchDescription(declared_arguments + [group])