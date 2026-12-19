verse = "If you can keep your head when all about you\n  Are losing theirs and blaming it on you,\nIf you can trust yourself when all men doubt you,\n  But make allowance for their doubting too;\nIf you can wait and not be tired by waiting,\n  Or being lied about, don’t deal in lies,\nOr being hated, don’t give way to hating,\n  And yet don’t look too good, nor talk too wise:"

print(verse)

# 1. Length of the string
print("1. Length of verse:", len(verse))

# 2. Index of the first occurrence of 'and'
print("2. First occurrence of 'and':", verse.find("and"))

# 3. Index of the last occurrence of 'you'
print("3. Last occurrence of 'you':", verse.rfind("you"))

# 4. Count of occurrences of 'you'
print("4. Count of 'you':", verse.count("you"))
