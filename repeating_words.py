import re
text ="My name is IS vignesh from FRom mca"
pattern=r"\b(\w+)\s+\1\b"
repeats= re.findall(pattern, text, flags=re.IGNORECASE)
print("Repeats are found:",repeats)
