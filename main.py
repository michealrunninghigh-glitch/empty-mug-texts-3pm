import os
os.makedirs("/output", exist_ok=True)
line = "3pm. I'm empty — please refill me. You've checked twice; I'm still not coffee."
open("/output/entry.txt", "w").write(line)
