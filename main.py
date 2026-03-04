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
 
"""

name_of_player = input('What your name homie/home girl: ')
list_characs = ['knight', 'monk', 'mage', 'paladin']
choose_your_charac = input('SELECT YOUR CHARACTER (knight, monk, mage, paladin): ').lower()
if choose_your_charac in list_characs:
    pass
else:
    print (f'YO PUT THE RIGHT NAME {name_of_player} GODDDDDDDDDDD! 😊')
    list_characs = ['knight', 'monk', 'mage', 'paladin']
    choose_your_charac = input('SELECT YOUR CHARACTER (knight, monk, mage, paladin): ').lower()

my_hero = RpgCharacter(choose_your_charac)
the_enemy = RpgEnemy()
# print(my_hero.hp)
# print(the_enemy.enemy_spd)
the_enemy.random_enemy_encounter()
while my_hero.hp > 0 or the_enemy.enemy_hp > 0:
    if my_hero.spd > the_enemy.enemy_spd and the_enemy.enemy_hp > 0:
         print(f"{choose_your_charac} - Lets Get It On")
         charac_atk = my_hero.character_turn()
         print(f'{name_of_player} uses {charac_atk}')
         time.sleep(3)
         random_guard = random.randint(0,1)
         if random_guard == 0:
             print("enemy attack evaded")
         else:
             the_enemy.enemy_hp -= my_hero.character_turn()
             print (f'CURRENT ENEMY HEALTH: {the_enemy.enemy_hp}')
             my_hero.hp -= the_enemy.enemy_turn()
             print(f'CURRENT PLAYER HEALTH: {my_hero.hp}')
    else:
        print("Enemy's Turn - Lets Get It On")
        random_guard = random.randint(0, 1)
        if random_guard == 0:
            print("player attack evaded")
        else:
            time.sleep(1)
            my_hero.hp -= the_enemy.enemy_turn()
            print(f'CURRENT PLAYER HEALTH: {my_hero.hp}')
            the_enemy.enemy_hp -= my_hero.character_turn()
            print(f'CURRENT ENEMY HEALTH: {the_enemy.enemy_hp}')
            if 0 >= the_enemy.enemy_hp:
                print(f'Get fucked {the_enemy.random_enemy}')
            else:
                print(f'Clearly a Skill Issue {name_of_player}')
