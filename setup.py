from setuptools import setup, find_packages
from pathlib import Path

# Leer README si existe
this_directory = Path(__file__).parent
long_description = ""
if (this_directory / "README.md").exists():
    long_description = (this_directory / "README.md").read_text()

setup(
    name="fixer",
    version="1.0.1",
    description="El fixer de su puta madre",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="darilrt",
    packages=find_packages(include=["fixer", "fixer.*"]),
    python_requires=">=3.6",
    install_requires=[
        "antlr4-python3-runtime",
    ],
    entry_points={
        'console_scripts': [
            'fixer=fixer:main',
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
)