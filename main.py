import os
SENTENCE = "Sorry I left you on read — I drafted a reply so perfect my phone promoted it to a novel and refused to send chapter one."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w").write(SENTENCE)
print(SENTENCE)
