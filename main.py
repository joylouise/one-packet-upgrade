import os

SENTENCE = "Slow-fry garlic slices in oil until mahogany-black and swirl a spoonful of smoky mayu through instant noodles, black ribbons making every slurp deep, toasty and ramen-bar rich."

os.makedirs("/output", exist_ok=True)
# One sentence, no trailing newline: the gate counts every character.
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
