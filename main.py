import os
import shutil

# Surprise, Still Snoring: the whole family is frozen between the
# shout and the shush, cake lit and confetti falling, while grandpa
# sleeps through his own party in the chair at the center. The program
# delivers the finished 1024x1024 picture to the gate's output path.

here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
