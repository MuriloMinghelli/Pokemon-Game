import time
import random 

pokeballs = 10
print("You have 10 pokeballs")

name = input("enter your name:")

print("Hello," , name  + "!")
time.sleep(2)
print("You encountered a wild pikachu!")

action = int(input("Would you like to thrown a pokeball?  1: yes 2: no"))
chance = random.randint(1, 10)

if action == 1:
   if chance >= 4:
      print("Congratulations! You catched a wild Pikachu?")
      pokeballs-= 1
      time.sleep(2)
      print("Game Over")
   else:
      print("Pikachu got away!")
      pokeballs -= 1
      time.sleep(2)
      print("Game Over")
else:
   print("Pikachu got away!")
   time.sleep(2)
   print("Game Over")