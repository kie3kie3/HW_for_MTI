n = 0
word = input()
letters = {
    'a' : 0,
    'e' : 0,
    'i': 0,
    'o': 0,
    'u': 0
}
for i in range(len(word)):
    if word[i] in letters.keys():
        letters[word[i]] += 1
        n += 1
print(letters)
if n == 0:
    print('False')
else:
    for key, value in letters.items():
        print(f'{key}: {value}')