from setuptools import find_packages, setup

package_name = "fundamentos_distribuidos_python"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", [f"resource/{package_name}"]),
        (f"share/{package_name}", ["package.xml"]),
        (f"lib/{package_name}", ["scripts/lector_sensor", "scripts/procesador_datos"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Chenfu",
    maintainer_email="152430268+IvanCS-Chenfu@users.noreply.github.com",
    description="Ejemplo mínimo de dos responsabilidades ROS 2 en Python.",
    license="UNLICENSED",
)
