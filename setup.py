from setuptools import setup, find_packages

setup(
    name="mypackage",
    version="0.1",
    packages=find_packages(exclude=["tests*"]),
    license="MIT",
    description="EDSA example python package",
    long_description=open("README.md").read(),
    install_requires=["numpy"],
    url="https://github.com/wond24/mypackage",
    author="Wondimu Worku",
    author_email="wondwork.go@gmail.com",
)
