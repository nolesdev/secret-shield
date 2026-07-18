from setuptools import setup, find_packages

setup(
    name="secret-shield",
    version="0.1.0",
    description="AI-powered secret scanner and pre-commit hook - never leak credentials again",
    author="nolesdev",
    packages=find_packages(),
    install_requires=["colorama>=0.4.6"],
    entry_points={
        "console_scripts": [
            "secret-shield=secret_shield.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "secret_shield": ["web/*"],
    }
)
