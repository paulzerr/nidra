from setuptools import setup
from setuptools.command.build_py import build_py as _build_py
from setuptools.command.sdist import sdist as _sdist
from pathlib import Path
import runpy
import sys
import platform


def bundle_resources():
    helper = runpy.run_path(str(Path(__file__).with_name("build_support.py")))
    helper["ensure_manual"]()
    helper["ensure_neutralino"]()


class build_py(_build_py):
    def run(self):
        bundle_resources()
        super().run()


class sdist(_sdist):
    def run(self):
        bundle_resources()
        super().run()

# Base dependencies from pyproject.toml
install_requires = [
    "scipy",
    "mne",
    "seaborn",
    "pandas",
    "matplotlib",
    "Flask",
    "huggingface_hub",
    "hf_xet",
    "pydantic-core==2.33.0",
    #"pydantic==2.33.0",
    "appdirs",
    "requests",
    "psutil",
]
 
# platform-specific dependencies for numpy and onnxruntime
if sys.platform == 'darwin':
    # platform.release() returns the kernel version, e.g., '23.1.0' for macOS 14.1
    # macOS < 14 corresponds to Darwin kernel version < 23
    major_darwin_version = int(platform.release().split('.')[0])
    if major_darwin_version < 23:
        install_requires.extend([
            "numpy<2",
            "onnxruntime==1.16.3"
        ])
    else:
        install_requires.extend([
            "numpy>=2.0.0",
            "onnxruntime>=1.19.0"
        ])
else:
    install_requires.extend([
        "numpy>=2.0.0",
        "onnxruntime>=1.19.0"
    ])

setup(
    install_requires=install_requires,
    cmdclass={"build_py": build_py, "sdist": sdist},
)
