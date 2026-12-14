from setuptools import setup, find_packages

setup(
    name="commitflow",
    version="0.1.0",
    description="Akıllı Git Commit Asistanı — Smart Git Commit Assistant",
    packages=find_packages(),
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "commitflow=commitflow.main:main",
        ],
    },
)
