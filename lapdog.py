import random

random_number = random.randint(10, 100)

if random_number > 0:
  print(f"yor card is: {random_number}")
  print("damage")
  print(f"the smaller card is: {random_number - 1}")
  print("damage")
else:
  print(f"The random number is: {random_number}")
  print("Cannot easily provide a smaller integer.")
