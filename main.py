import os
os.makedirs("/output", exist_ok=True)
line = "3pm. You've looked inside me twice. I looked back. We're both empty. Refill one of us."
open("/output/entry.txt", "w").write(line)
