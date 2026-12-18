"""Grandma job explanation, tight burglar rebuild.

Gate: one sentence, cap 200 chars, <=25 words.
Old burglar lost tightness at 116 chars.
New line names the security job plainly,
burglars and princes in parallel, 65 chars.
Bench 37 vs warehouse 37, button 28.
Parallel structure carries the whole joke.
Grandma understands burglars and princes.
"""
import os

LINE = (
    "Grandma, I guard computers from burglars "
    "and adults from princes."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
