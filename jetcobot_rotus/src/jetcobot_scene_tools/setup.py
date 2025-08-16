from setuptools import setup
package_name = 'jetcobot_scene_tools'
setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/config', ['config/shelf_params.yaml']),
    ],
    install_requires=['setuptools','PyYAML'],
    zip_safe=True,
    maintainer='minsu',
    maintainer_email='minsu@example.com',
    description='Add planning scene objects and compute IK.',
    license='Apache-2.0',
    entry_points={'console_scripts': ['scene_and_ik = jetcobot_scene_tools.scene_and_ik:main']},
)
