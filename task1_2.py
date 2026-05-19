stages = [
    "Австролопитек (Australopithecus)",
    "Человек умелый (Homo habilis)",
    "Человек прямоходящий (Homo erectus)",
    "Человек предшествующий (Homo antecessor)",
    "Человек гейдельбергский (Homo heidelbergensis)",
    "Человек неандертальский (Homo neanderthalensis)",
    "Человек разумный (Homo sapiens)",
    "Человек разумный разумный (Homo sapiens sapiens)"
]
anses = []

print("Последовательно введите стадии развития человека(от древних до современных)")


for i in range(len(stages)):
    ans = input()
    anses.append(ans)


print("Вот ваши ответы:")
print(*anses, sep=' => ')
print('Вот правильные ответы:')
print(*stages, sep=' => ')