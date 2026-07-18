from setuptools import setup, find_packages

setup(
    name="termcraft",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "click",
        "Flask",
        "Flask-SocketIO",
        "requests",
    ],
    entry_points={
        "console_scripts": [
            "termcraft=termcraft.cli:cli",
        ],
    },
)
