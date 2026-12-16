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



I created this ROS ws to try out some control techniques like pid lqr and mpc 
its a work in progress!!






