"""Slitherlink by two colours: see README.md. solver.py is compiled one part at a time."""
import os

source = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(source)[0]
text = os.read(os.open(f"{source}/{name}", os.O_RDONLY), 9999).decode()
for part in os.read(os.open(__file__[:-7] + "solver.py", os.O_RDONLY), 9999).split(b"\n\n\n"):
    exec(part)
file = os.open(f"{target}/{name[:-3]}.out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
os.write(file, answer.encode())
os._exit(0)     # nothing is left to clean up
