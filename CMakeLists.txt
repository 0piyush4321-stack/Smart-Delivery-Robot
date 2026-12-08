cmake_minimum_required(VERSION 3.8)
project(delivery_bot_description)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY launch urdf config worlds maps rviz
  DESTINATION share/${PROJECT_NAME}
)

install(
  PROGRAMS scripts/delivery_mission.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()