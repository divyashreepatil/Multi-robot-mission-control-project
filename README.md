**Multi-Robot Mission Control System**
A ROS 2 and Gazebo based warehouse simulation where two TurtleBot3 robots work together in the environment. This project is about robot navigation, path planning, obstacle avoidance and simple warehouse mission management. It also includes a web dashboard to watch and control the system.

GitHub Repository: https://github.com/divyashreepatil/Multi-robot-mission-control-project
**1. About the Project**

I created this project to see how several mobile robots can work together inside the warehouse environment. The idea is to built a warehouse where two TurtleBot3 robots move between various spots while staying away of obstacles.
I employed ROS 2 Humble for robot communication and control and Gazebo Classic to build the warehouse simulation. Each robot runs in its namespace (/robot1 and /robot2), which keeps their topics and communication separate.
The work currently includes:
• A custom warehouse environment built with Gazebo SDF.
• Two TurtleBot3 Burger robots running in ROS 2 namespaces.
• An occupancy grid map of the warehouse.
• A map-generation script.
• An A* path-planning algorithm for finding paths.
• Obstacle inflation to keep a distance from obstacles.
• A go-to-goal controller for robot movement.
• A LiDAR testing script for checking surrounding obstacles.
• Mission priority sorting and mission state-transition logic.
• A Flask backend with REST API endpoints.
• A React dashboard for viewing robots, stations and missions.
• Python test. A GitHub Actions workflow for backend testing.

One implementation detail: I have stored the fleet-manager logic in a Python module with its own tests. It currently manages mission priority and state transitions by itself; it is not yet linked to ROS 2 as a fleet-management node.

**2. System Architecture**: The overall system is split into simulation, robot navigation and dashboard parts. The following diagram shows an idea of how I have organized the project.

<img width="577" height="644" alt="{D6023CC6-756B-4139-842C-745BDCDBC1D4}" src="https://github.com/user-attachments/assets/315796c4-a802-4cf8-aff3-b01dd79ff0a1" />

The Gazebo environment gives the warehouse where both robots operate. ROS 2 manages robot communication, navigation and movement. The Flask backend offers API endpoints, while the React dashboard gives a user interface to work with robot and mission information. The fleet-manager module currently handles mission sorting and state-transition rules on its own.

**3. Technologies and Dependencies**: These are the technologies and tools I used while building the project.
I. Robotics and Simulation: 
• Ubuntu 22.04 (WSL2)
• ROS 2 Humble
• Gazebo Classic 11
• TurtleBot3 Burger
• Python 3
• colcon
• pytest and pytest-cov

II. Backend:
• Python
• Flask
• Flask-CORS

Frontend:
• React

• Vite

• Node.js

• npm

**4. Environment Setup and Installation**
I used Ubuntu 22.04 through WSL2 on my Windows laptop since ROS 2 Humble is designed to work with Ubuntu 22.04.
The following are the steps I followed to prepare my development environment.

Step 1: Install Ubuntu 22.04 using WSL2: Firstly,  set up Ubuntu 22.04 on my Windows laptop using WSL2. This gave me a Linux environment where I could install ROS 2 and the other robotics tools needed for the project.
Step 2: Install ROS 2 Humble Desktop: Then installed the ROS 2 Humble Desktop distribution by following the installation guide steps.
Installation guide: https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debians.html
apt update
sudo apt install ros-humble-desktop -y
After installation, I checked the available ROS 2 packages using:
ros2 pkg list

Step 3: Configure ROS 2 : To avoid sourcing ROS 2 manually every time I opened Ubuntu, I added its setup script to my.bashrc file.
echo "source /opt/ros//setup.bash" >> ~/.bashrc
source ~/.bashrc

Step 4: Install Gazebo Classic 11: Then, installed Gazebo Classic 11, which the version wa 11.10.2, to create and run the virtual warehouse environment.
sudo apt update 
sudo apt install gazebo -y
Step 5: Install ROS-Gazebo Integration: I installed ROS-Gazebo integration packages so that ROS 2 could communicate to Gazebo simulation.
sudo install ros-humble-gazebo-ros-pkgs -y

Step 6: Install TurtleBot3 Packages: Next, installed TurtleBot3 packages, including simulation packages and required messages.
sudo apt install ros-humble-turtlebot3 ros-humble-turtlebot3-gazebo -y

Step 7: Select the Burger Model: For this project, I chosed the TurtleBot3 Burger model.
I added the following configuration to my.bashrc file:
echo "export TURTLEBOT3_MODEL=burger" >>
source ~/.bashrc

Step 8: Verify the Installation : Finally, verified whether ROS 2, Gazebo and TurtleBot3 packages were available in my Ubuntu environment. Also, installed development tools needed to build the workspace.
sudo apt install python3-colcon-common-extensions python3-rosdep python3-pip git -y
For information, I referred to the following documentation:
• ROS 2 Humble: https://docs.ros.org/en/humble/
• ROS 2 Tutorials: https://docs.ros.org/en/humble/Tutorials.html
• Gazebo Classic: https://get.gazebosim.org/tutorials?tut=install_ubuntu
• TurtleBot3 Simulation: https://emanual.robotis.com/docs/en/platform/turtlebot3/simulation/

**5. Clone and Build the Project**: After preparing environment, I cloned project repository into my ROS 2 workspace.
Create the workspace:
mkdir -p ~/warehouse_ws/src
cd ~/warehouse_ws/src

Clone the repository:
git clone https://github.com/divyashreepatil/Multi-robot-mission-control-project.git

Build the workspace:
cd ~/warehouse_ws
source /opt/ros//setup.bash
colcon build --symlink-install

Now,source the workshpace:  source install/setup.bash

**6. Running the Warehouse Simulation**: Before launching simulation, make sure ROS 2 environment and workspace are sourced. I used the following commands to start the warehouse simulation:

source /opt/ros/humble/setup.bash
source ~/warehouse_ws/install/setup.bash
export TURTLEBOT3_MODEL=burger
ros2 launch warehouse_sim warehouse.launch.py

The launch file starts custom Gazebo warehouse world and sets up both robots.
To check whether the robot topics are available, run:
ros2 topic list
Some of the topics used by the robots are:
/robot1/cmd_vel
/robot1/odom
/robot1/scan
/robot2/cmd_vel
/robot2/odom
/robot2/scan
Each robot has its namespace, which helps avoid conflicts between communication topics.

To run the Additional Robot Scripts the commands are as follows:  Apart from launching Gazebo, I use terminals to test LiDAR and robot movement.

At Terminal 1 of Ubantu – Start Gazebo and both robots
source /opt/ros/humble/setup.bash
source ~/warehouse_ws/install/setup.bash
ros2 launch warehouse_sim warehouse.launch.py

Simulataneouly to the another new Terminal running the LiDAR testing:
source /opt/ros/humble/setup.bash
source ~/warehouse_ws/install/setup.bash
cd ~/warehouse_ws/src/Multi-robot-mission-control-project/warehouse_sim/warehouse_sim
python3 lidar_test.py

Then to the next new Terminal ran the Go-to-Goal controller using:
source /opt/ros/humble/setup.bash
source ~/warehouse_ws/install/setup.bash
cd ~/warehouse_ws/src/Multi-robot-mission-control-project/warehouse_sim/warehouse_sim
python3 go_to_goal.py

Eventually these scripts test robot sensor. Movement controller in simulation.

To view the warehouse world file the command used is: 
gazebo ~/warehouse_ws/src/Multi-robot-mission-control-project/worlds/warehouse.sdf
It will open warehouse SDF world in Gazebo.

**7. Path Planning and Robot Navigation** : For navigation, implemented A* path-planning algorithm to find a path from start to goal on warehouse map.Also, added obstacle inflation to keep path at safer distance from obstacles, rather than letting robot go too close.
Go-to-goal controller moves robot toward target, while LiDAR script tests sensor readings around robot. The main implementations can be accessed through the following files:
1. A* Path Planner
cat warehouse_sim/path_planner.py
2. Go-to-Goal Robot Controller
cat warehouse_sim/go_to_goal.py
3. LiDAR Testing
cat warehouse_sim/lidar_test.py
4. Obstacle Inflation
cat warehouse_sim/obstacle_inflation.py
5. Fleet Manager
cat fleet_manager/fleet_manager_tasks.py
6. Fleet Manager Tests
cat test/test_fleet_manager.py

**8. Fleet. Mission Management**: I have also created a fleet-manager module to handle basic warehouse mission management. The fleet-manager module currently contains two parts. As, I have worked on the 2 tasks: 
Mission Priority Queue: Missions are sorted using the following rules:
1. Priority that is assigned to each mission.
2. Creation time, when two missions have the priority.
This sorting helps ensure that missions with priority are considered first.

Mission State Transitions: I added checks that allow a mission to move through valid states.
The states handled by the fleet-manager module are: CREATED, ASSIGNED, TO_PICKUP, LOADING, TO_DROP ,COMPLETED, FAILED
Before a mission can move to its next state, the fleet-manager module verifies that the requested transition is allowed. The fleet-manager code and its tests are kept separate from the ROS 2 simulation package.

**9. Running the Flask Backend**: The project also includes a Flask backend that offers REST API endpoints for robot, station and mission data.
To start the Flask backend, open an Ubuntu terminal.
Navigate to the backend directory:
cd ~/warehouse_ws/src/-robot-mission-control-project/dashboard/warehouse-backend
Create and activate a virtual environment:
python3 -m venv.venv
source.venv/bin/activate

Install the required dependencies:
pip install Flask flask-cors pytest
Start the Flask backend:
python app.py

The Flask backend provides endpoints for retrieving robot, station and mission information, creating new missions and cancelling missions.

**10. Running the React Dashboard**: To run the frontend, open another Ubuntu terminal.
Navigate to the dashboard directory:
cd ~/warehouse_ws/src/-robot-mission-control-project/dashboard
Install the frontend dependencies:
npm ci
Start the development server:
npm run dev
Vite will show the local development URL in the terminal. Open that URL in your browser to view the dashboard.

To create a production build, run:
npm run build


**11. Running Automated Tests**:  The Python test cases were added  to verify the path-planning and fleet-manager modules.
The Flask backend also has its API tests.
Install testing dependencies:
python3 -m pip install pytest-cov
Run the entire test suite from the repository root:
python3 -m pytest test/ -v

Check test coverage:
python3 -m pytest test/ --cov=path_planner --cov=fleet_manager.fleet_manager_tasks --cov-report=term-missing

Generate an HTML coverage report:
python3 -m pytest test/ --cov=path_planner --cov=fleet_manager.fleet_manager_tasks --cov-report=html

The HTML report will be created in the directory:
htmlcov/index.html

Run the Flask backend API tests:

Navigate to the backend directory:
`cd dashboard/warehouse-backend
Run the backend tests:
python3 -m pytest tests/ -v

GitHub Actions: I also included a GitHub Actions workflow in.github/workflows/tests.yml.
The workflow runs the Flask backend API tests whenever code is pushed to GitHub.

**12. Adding a New Warehouse Station**: The warehouse environment is defined in a Gazebo SDF world file. If we want to add another station to the warehouse, I’ll follow these steps:
1. Open worlds/warehouse.sdf.
2. Find an existing station model or structure that can serve as a reference.
3. Copy its SDF structure.
4. Give the station a unique name.
5. Update its position and dimensions to match the warehouse layout.
6. Save the changes to the world file.
7. Launch the simulation again to verify the station.
If the new station also needs to appear on the occupancy grid map, I update the corresponding map-generation input file. Run the map-generation script again.

**13. Accessing Source Code Through Ubuntu (WSL)**: To check implementations directly from the Ubuntu terminal, I use the following commands.
First, clone the repository. Enter its directory:
git clone https://github.com/divyashreepatil/Multi-robot-mission-control-project.git
cd Multi-robot-mission-control-project
1. A Path Planner*: cat warehouse_sim/path_planner.py
2. Go-to-Goal Robot Controller: cat warehouse_sim/go_to_goal.py
3. LiDAR Testing: cat warehouse_sim/lidar_test.py
4. Obstacle Inflation: cat warehouse_sim/obstacle_inflation.py
5. Fleet Manager: cat fleet_manager/fleet_manager_tasks.py
6. Fleet Manager Tests: cat test/test_fleet_manager.py
These commands display the source code directly in the Ubuntu terminal.

**14. Repository Access**
GitHub Repository: https://github.com/divyashreepatil/Multi-robot-mission-control-project



