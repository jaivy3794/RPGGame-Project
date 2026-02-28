import random
import RpgEnemy
import time
from RPGCharacter import RpgCharacter

con_play = ''
game_player = RpgCharacter()
player_role = input(f"What role would you like to play (knight, mage, monk, paladin): ")

if player_role in game_player.select_role(player_role):
    print({game_player.select_role(player_role)})
    print(f'Welcome {player_role} to the world of RPGENIA where your luck of the draw decides your enemy....')
else:
    print("Please enter a valid role :)")

con_play = input(f"Do you want to play (Y,N)?{con_play}")
time.sleep(3)
print(con_play)
while con_play == 'Y':

    print("EEEEEEEEEEEEEEK 😱💀")
    game_enemy= RpgEnemy.RpgEnemy()
    dice_throw = random.randint(1, 4)
    print(game_enemy.random_encounter(dice_throw))
    while game_player.player_stats_dict.hp > 0:



    input(f"Do you want to play again (Y,N)?{con_play}")