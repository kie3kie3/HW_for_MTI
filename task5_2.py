string = input()
i = 1
while i < len(string):
    if string[i - 1] == ' ' and string[i] == ' ':
        string = string[:i-1] + string[i:]
    else:
        i += 1
print(string)