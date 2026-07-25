import platform
import sys

print(f"Python version: {sys.version.split()[0]}")
print(f"Python executable: {sys.executable}")
print(f"Operating system: {platform.platform()}")
print(f"Virtual environment active: {sys.prefix != sys.base_prefix}")
print("Edge AI development environment is ready.")