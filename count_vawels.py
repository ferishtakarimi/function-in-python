def vawels_count (text):
    count = 0
    for char in text:
        if char.lower() in "aeiou":
            count += 1
    return count
text = input("enter the string")
print(vawels_count(text))