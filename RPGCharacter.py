import time
import random

class RpgCharacter:
    player_role = {
        'knight': (200, 100, 70),
        'mage': (200, 40, 50),
        'monk': (200, 40, 100),
        'paladin': (200, 15, 50)
    }

    ls_character_moves = {
        'knight': ('slash', 'tackle', 'rush'),
        'mage' : ('fire', 'ice', 'doom'),
        'monk' : ('fist', 'punch', 'ha-cha'),
        'paladin' : ('light', 'slash', 'holy')
    }

    character_moves_multiplier = {
        'slash': 1.1,
        'tackle': 1.1,
        'rush': 1.1,
        'fire': 1.5,
        'ice':1.5,
        'doom': 2.0,
        'fist': 1.3,
        'punch': 1.4,
        'ha-cha': 1.7,
        'light': 1.3,
        'holy': 2.5,
    }

    def __init__(self, roles):
        self.name = self.player_role[roles]
        self.playable_moves = self.ls_character_moves[roles]
        self.hp, self.atk, self.spd = self.player_role[roles]


    def character_intro (self, roles):
        print (f'Welcome welcome player of destiny, you have selected the {roles} role. Let me cook up your abilities one moment...')
        time.sleep(2)
        print(f'Awesome {roles} your abilities are: ', {self.playable_moves})

    def character_turn(self):
        character_base_atk = self.atk
        character_moves = self.playable_moves
        player_atk_choice = input (f'Choose your attack: {character_moves}')
        while player_atk_choice not in character_moves:
            player_atk_choice = input (f'Try again that attack does not exist. Choose your attack: {character_moves}')
        character_atk_multiplier = self.character_moves_multiplier[player_atk_choice]
        character_total_dmg = character_base_atk * character_atk_multiplier
        # print(player_atk_choice)
        # print(character_total_dmg)
        return character_total_dmg

# my_hero = RpgCharacter ('monk')
# my_hero.character_intro('monk')
# my_hero.character_turn()
# # my_hero.character_abilities()

