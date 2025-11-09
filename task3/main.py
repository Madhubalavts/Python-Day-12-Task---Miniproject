from random import randint, shuffle, choice

print("Random number (1–10):", randint(1, 10))

my_list = [1, 2, 3, 4, 5]
shuffle(my_list)
print("Shuffled list:", my_list)

print("Random choice:", choice(my_list))
