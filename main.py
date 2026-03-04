from RPGCharacter import RpgCharacter
from RpgEnemy import RpgEnemy
import time
import random

"""
 5 sec timer before an encounter
while player health is above != to 0 or enemy continue to play
    while enemy health is greater 0 && player health is 0>
    if player spd is higher than enemy player attacks first
    select the list of attacks that you want to do
    subtract the hp the attack dealt
    current health
    if imaginary dice throw is 1 then attack hits if its 0 attack is missed/dodged
    else enemy attacks first
    randomize the enemy's attack with a dice throw
    if imaginary dice throw is 1 then attack hits if its 0 attack is missed/dodged

# 
# 
#     """
# my_hero = RpgCharacter ('monk')
# the_enemy = RpgEnemy ()
# print(my_hero.hp)
#
# while my_hero.hp > 0:
#     if my_hero.spd > the_enemy:
#          print("Player's Turn - Lets Get It On")
#          time.sleep(2)
#          print(f"Select a move {player_moves}")
#          player_attack = input()
#          random_guard = random.randint(0,1)
#          if random_guard == 0:
#              print("attack evaded")
#          else:
#              continue
#          time.sleep(1)
#          self.enemy_health -= player_attack
#
#                 else:
#                     continue