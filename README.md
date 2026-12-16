cartpole_ws/
├── build/       
├── install/     
├── log/        
└── src/
    ├── cartpole_description/   
    │   ├── urdf/
    │   │   └── cartpole.urdf.xacro
    │   ├── config/
    │   │   ├── controllers.yaml   
    │   │   └── cartpole_params.yaml  
    │   ├── launch/
    │   │   └── display.launch.py  
    │   ├── CMakeLists.txt
    │   └── package.xml
    │
    ├── cartpole_gazebo/           
    │   ├── launch/
    │   │   └── sim.launch.py
    │   ├── worlds/              
    │   ├── CMakeLists.txt
    │   └── package.xml
    │
    └── cartpole_control/          
        ├── cartpole_control/
        │   ├── __init__.py
        │   ├── base_controller.py
        │   ├── pid_controller.py
        │   ├── lqr_controller.py
        │   └── third_controller.py   
        ├── config/
        │   ├── pid.yaml
        │   └── lqr.yaml
        ├── launch/
        │   └── control.launch.py
        ├── resource/cartpole_control
        ├── setup.py
        ├── setup.cfg
        └── package.xml



Hello i have made this ROS workspace to practice different control techniques and to build an intuition for control systems and writing controllers and to also understad ros2
apart from pid and lqr i also plan to try out mpc
right now mpc feels too far fetched i have tried pid(well kinda) the pole balances but the cart drifts so its not perfect i'll do that then next up is lqr
its a work in progress!!






