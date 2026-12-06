import os

TEXT = "My car wouldn't start, my bus left early, and my alarm joined a union — I'm here now, that's the miracle."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
