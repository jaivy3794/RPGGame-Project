import random
import time

class RpgEnemy:
        enemy_stats = {
                'Goblin': (200, 35, 50),
                'Ork': (200, 40, 50),
                'Wolf': (200, 45, 50),
                'Demon': (200, 60, 50)
        }
        ls_enemy_moves = {
                'Goblin': ('bite','stench', 'bolster'),
                'Ork': ('stench', 'club', 'thrash'),
                'Wolf': ('fang', 'jump', 'gnaw'),
                'Demon': ('dark', 'burn', 'hex')
        }
        enemy_moves_multiplier = {
                'bite': 1.5,
                'stench': 1.5,
                'bolster': 1.5,
                'club': 1.5,
                'thrash': 1.5,
                'fang': 1.5,
                'jump': 1.5,
                'gnaw': 1.5,
                'dark': 1.5,
                'burn': 1.5,
                'hex': 1.5,
        }

        def __init__(self):
            self.enemy_hp = None
            self.enemy_atk = None
            self.enemy_spd = None
            self.random_enemy = None
        def random_enemy_encounter(self):
            self.random_enemy = random.choice(list(self.enemy_stats))
            stats = self.enemy_stats[self.random_enemy]
            self.enemy_hp, self.enemy_atk, self.enemy_spd = stats
            if self.random_enemy == 'Demon':
                print (f'EEEEEEEEEEEK 😱😱😱💀 you have encountered a {self.random_enemy} best of luck be careful of its doom attack')
                return self.random_enemy
            else:
                print (f'You have encountered {self.random_enemy}')
                return self.random_enemy

        def enemy_turn(self):
            enemy_base_atk = self.enemy_atk
            enemy_moves = self.ls_enemy_moves[self.random_enemy]
            random_enemy_move = random.choice(enemy_moves)
            enemy_atk_multiplier = self.enemy_moves_multiplier[random_enemy_move]
            enemy_total_dmg = enemy_atk_multiplier * enemy_base_atk
            print (f'enemy used {random_enemy_move}')
            # print (f'{self.enemy_hp})
            return enemy_total_dmg

#
# the_enemy = RpgEnemy ()
# print (the_enemy.random_enemy_encounter())
# print (the_enemy.enemy_turn())
# print (the_enemy.enemy_spd)

