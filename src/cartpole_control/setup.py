import os
from glob import glob
from setuptools import setup

package_name = 'cartpole_control'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='you',
    maintainer_email='you@example.com',
    description='Cart-pole controllers',
    license='MIT',
    entry_points={
        'console_scripts': [
            'pid_controller = cartpole_control.pid_controller:main',
            'lqr_controller = cartpole_control.lqr_controller:main',
        ],
    },
)