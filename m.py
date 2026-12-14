# write
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Line one\n")
    f.write("Line two\n")

# read
with open("notes.txt", "r", encoding="utf-8") as f:
    text = f.read()
print(text)
