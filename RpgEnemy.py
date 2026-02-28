import random
class RpgEnemy:
    def __init__(self):
        self.enemy_stats_dict = {'Goblin': (200, 15, 50), 'Ork': (200, 40, 50), 'Wolf': (200, 40, 50), 'Demon': (200, 15, 50)}
        self.enemy_moves_dict = {'Goblin': ('bite','stench', 'bolster'), 'Ork': ('stench', 'club', 'thrash'), 'Wolf': ('fang', 'jump', 'gnaw'), 'Demon': ('dark', 'burn', 'hex')}

    def random_encounter (self, dice_result):
            if dice_result == 1:
                hp, atk, spd = self.enemy_stats_dict['Goblin']
                return f'A wild has {'Goblin'} has appeared. Scanning Enemy Stats: (HP: {hp}, ATK: {atk}, SPD: {spd})'
            elif dice_result == 2:
                hp, atk, spd = self.enemy_stats_dict['Ork']
                return f'A wild has {'Ork'} has appeared. Scanning Enemy Stats: (HP: {hp}, ATK: {atk}, SPD: {spd})'
            elif dice_result == 3:
                hp, atk, spd = self.enemy_stats_dict['Wolf']
                return f'A wild has {'Wolf'} has appeared. Scanning Enemy Stats: (HP: {hp}, ATK: {atk}, SPD: {spd})'
            else:
                hp, atk, spd = self.enemy_stats_dict['Demon']
                return f'A wild has {'Demon'} has appeared. Scanning Enemy Stats: (HP: {hp}, ATK: {atk}, SPD: {spd})'

