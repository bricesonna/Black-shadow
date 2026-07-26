from setuptools import setup, find_packages

setup(
    name='Black-Shadow-MMORPG',
    version='0.1.0',
    description='A 3D MMORPG game built with Python and Pygame',
    author='bricesonna',
    packages=find_packages(),
    install_requires=[
        'pygame>=2.5.2',
        'numpy>=1.24.3',
        'Pillow>=10.0.0',
        'PyOpenGL>=3.1.6',
        'PyOpenGL-accelerate>=3.1.6',
        'pydantic>=2.3.0',
    ],
    entry_points={
        'console_scripts': [
            'black-shadow=game.main:main',
        ],
    },
)
