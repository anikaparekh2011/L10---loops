string = input("enter a word: ")
reverse_string = ("")

for i in string:
    reverse_string = i + reverse_string
print("original word: ", string)
print("reverse word: ", reverse_string)