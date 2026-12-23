import os
os.makedirs("/output", exist_ok=True)
line = "It's 3pm, I'm empty — please refill me. Lifting me and frowning hasn't done it yet."
open("/output/entry.txt", "w").write(line)
