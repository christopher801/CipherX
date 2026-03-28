"""
Setup file for CipherX installation
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="CipherX",
    version="1.0.0",
    author="Christopher",
    author_email="christopherpierre2026@gmail.com",
    description="Professional Encryption Tool with Modern GUI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/christopher801/CipherX",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security :: Cryptography",
    ],
    python_requires=">=3.7",
    install_requires=[
        "cryptography>=42.0.0",
    ],
    entry_points={
        "console_scripts": [
            "cipherx=main:main",
        ],
    },
)