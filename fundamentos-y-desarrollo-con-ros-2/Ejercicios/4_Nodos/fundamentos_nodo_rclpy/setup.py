from setuptools import find_packages, setup

package_name = "fundamentos_nodo_rclpy"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", [f"resource/{package_name}"]),
        (f"share/{package_name}", ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Chenfu",
    maintainer_email="152430268+IvanCS-Chenfu@users.noreply.github.com",
    description="Nodo mínimo ROS 2 con rclpy para Fundamentos.",
    license="UNLICENSED",
    entry_points={
        "console_scripts": [
            "nodo_minimo = fundamentos_nodo_rclpy.nodo_minimo:main",
        ],
    },
)
