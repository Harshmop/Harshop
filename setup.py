from setuptools import setup, find_packages

setup(
    name="Harsh",
    version="3.0.0",
    author="Mr_Harsh",
    description="Mr_Harsh Simple Scan Tool",
    packages=find_packages(),
    install_requires=["requests"],
    entry_points={
        "console_scripts": [
            "harsh=harsh.main:run"
        ]
    },
    python_requires=">=3.8",
)