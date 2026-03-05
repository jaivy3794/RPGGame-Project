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

name_of_player = input('What is your name hero: ')
list_characs = ['knight', 'monk', 'mage', 'paladin']
choose_your_charac = input('SELECT YOUR CHARACTER (knight, monk, mage, paladin): ').lower()
while choose_your_charac not in list_characs:
#     pass
# else:
    print (f'YO PUT THE RIGHT NAME {name_of_player} GODDDDDDDDDDD! 😊')
    choose_your_charac = input('SELECT YOUR CHARACTER (knight, monk, mage, paladin): ').lower()

my_hero = RpgCharacter(choose_your_charac)
my_hero.character_intro(choose_your_charac)
the_enemy = RpgEnemy()
# print(my_hero.hp)
# print(the_enemy.enemy_spd)
print ('please wait while your game loads...')
time.sleep (3)
the_enemy.random_enemy_encounter()
while my_hero.hp > 0 and the_enemy.enemy_hp > 0:
    if my_hero.spd > the_enemy.enemy_spd and the_enemy.enemy_hp > 0 and my_hero.hp > 0: #if hero's speed is more than the enemy
         print(f"{choose_your_charac} Hero its your turn, make haste") # its the hero's turn
         hero_dmg = my_hero.character_turn() # function calls for hero's choice and the total damage is assigned
         # hero_attack = my_hero.player_atk_choice # assigning hero attack name to use later (NEED TO WORK ON)
         print(f'{name_of_player} attacks') #prints out enemy attack sequence
         # time.sleep(3) # pause before time
         random_guard = random.randint(0,1) # Guard is 50% of chance
         if random_guard == 0: #if guard is 0 the hero's attack is missed
             print("enemy evaded the hero attack")
         else:
             the_enemy.enemy_hp -= hero_dmg
             print (f'hero attacks and inflicts {hero_dmg}')
             print(f'CURRENT ENEMY HEALTH: {the_enemy.enemy_hp}')
             print(f'CURRENT PLAYER HEALTH: {my_hero.hp}')
         if the_enemy.enemy_hp > 0 and my_hero.hp > 0:
             print("Enemy's Turn")
             time.sleep(3)
             enemy_dmg_inflicted = the_enemy.enemy_turn()
             # print(f'Enemy used {the_enemy.random_enemy_move}')(NEED TO WORK ON) why i cant access the name of the move from class
             random_guard = random.randint(0, 1)
             if random_guard == 0: # Guard is 50% of chance
                print("hero evaded the enemy attack")
             else:
                 my_hero.hp -= enemy_dmg_inflicted
                 print(f'enemy {the_enemy.random_enemy} attacks and inflicts {enemy_dmg_inflicted}')
                 print(f'CURRENT ENEMY HEALTH: {the_enemy.enemy_hp}')
                 print(f'CURRENT PLAYER HEALTH: {my_hero.hp}')
                 time.sleep(3)

    else:
        print("Enemy's Turn")
        time.sleep(3)
        enemy_dmg_inflicted = the_enemy.enemy_turn()
        # print(f'Enemy used {the_enemy.random_enemy_move}')(NEED TO WORK ON) why i cant access the name of the move from class
        random_guard = random.randint(0, 1)
        if random_guard == 0:  # Guard is 50% of chance
            print("hero evaded the enemy attack")
        else:
            my_hero.hp -= enemy_dmg_inflicted
            print(f'enemy {the_enemy.random_enemy} attacks and inflicts {enemy_dmg_inflicted}')
            print(f'CURRENT ENEMY HEALTH: {the_enemy.enemy_hp}')
            print(f'CURRENT PLAYER HEALTH: {my_hero.hp}')
            time.sleep(3)

        if the_enemy.enemy_hp > 0 and my_hero.hp > 0:
            print(f"{choose_your_charac} Hero its your turn, make haste")  # its the hero's turn
            hero_dmg = my_hero.character_turn()  # function calls for hero's choice and the total damage is assigned
            # hero_attack = my_hero.player_atk_choice # assigning hero attack name to use later (NEED TO WORK ON)
            print(f'{name_of_player} attacks')  # prints out enemy attack sequence
            # time.sleep(3) # pause before time
            random_guard = random.randint(0, 1)  # Guard is 50% of chance
            if random_guard == 0:  # if guard is 0 the hero's attack is missed
                print("hero evaded the enemy attack")
            else:
                the_enemy.enemy_hp -= hero_dmg
                print(f'hero attacks and inflicts {hero_dmg}')
                print(f'CURRENT ENEMY HEALTH: {the_enemy.enemy_hp}')
                print(f'CURRENT PLAYER HEALTH: {my_hero.hp}')



if the_enemy.enemy_hp <= 0:
    print(f'get wrecked {the_enemy.random_enemy}')
else:
    print(f'Wow.... {name_of_player} you are a loser')

