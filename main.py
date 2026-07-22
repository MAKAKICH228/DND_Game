import random
from random import randint

races = ('эльф', 'дварф', 'человек', 'орк', 'к-нига')
classes = ("воин", "маг", "вор", "жрец")
stats_names = ("сила", "ловкость", "телосложение", "интеллект", "мудрость", "харизма", "пулестойкость")

names = ("nikita229","troll112","s1n_po_donka","3,14_two_shok","s1_rota")

characters = []

for i in range(5):

    race_index = random.randint(0,len(races)-1)
    race = races[race_index] #данная переменная содержит рандом рассу

    classes_index = random.randint(0,len(classes)-1)
    class_type = classes[classes_index] #данная переменная содержит рандом класс

    characters_stats = {}
    for y in stats_names:
        rule = random.randint(1,6) + random.randint(1,6) + random.randint(1,6) #???
        characters_stats[y] = rule

    if race == "орк":
        characters_stats["сила"] += 1

    if race == "эльф":
        characters_stats["интеллект"] += 2

    if race == "дварф":
        characters_stats["телосложение"] += 2
    if race == "к-нига":
        characters_stats["пулестойкость"] = -1


    character = {
     "имя": names[i],
     "расса": race,
     "класс": class_type,
     "характеристики": characters_stats
    }
    characters.append(character)

print("all characters")
for ch in characters:
    print(ch["имя"], ch["расса"], ch["класс"])
    for chx,chz in ch["характеристики"].items():
        print(f'{chx}:{chz}')
    print("\n")