cmake_minimum_required(VERSION 3.20)
project(StarterApp VERSION 1.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_executable(starter_app src/main.cpp)
target_compile_features(starter_app PRIVATE cxx_std_20)

if(MSVC)
  target_compile_options(starter_app PRIVATE /W4 /permissive-)
else()
  target_compile_options(starter_app PRIVATE -Wall -Wextra -Wpedantic)
endif()
