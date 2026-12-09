import os

JOKE = "Dad made the Wi-Fi password AskYourMother, so the whole house has been offline since the divorce."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE + "\n")
