"""A Monday excuse about an alarm that badged in before its owner."""

entry = "Ms. Patel, my alarm badged in without me at 6:30. Security has the footage, and HR wants to know why it was early."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
