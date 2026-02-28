class RpgCharacter:
    player_stats_dict = {'knight': (200, 15, 50), 'mage': (200, 40, 50), 'monk': (200, 40, 50),
                              'paladin': (200, 15, 50)}
    player_moves_dict = {'knight': ('slash', 'tackle', 'rush'), 'mage': ('fire', 'ice', 'doom'),
                              'monk': ('fist', 'punch', 'ha-cha'), 'paladin': ('light', 'slash', 'holy')}
    def __init__(self, user_role):
        if user_role in self.player_stats_dict:
            self.player_role = user_role #ng player, hp, atk, spd, attacks are variables
            print(f"You have selected the {self.player_role} class.")
        else:
            self.player_role = "this role does not exist"
            print(self.player_role)
        #     self.player_role = player_role
        # # self.player_role = player_role
        # self.hp, self.atk, self.spd = self.player_stats_dict[self.player_role]

    #def select_role (self, player):
            # if player in self.player_stats_dict:
            #     hp, atk, spd = self.player_stats_dict[player]
            #     attacks = self.player_moves_dict[player]
            #     # Assuming player, hp, atk, spd, attacks are variables
            #     return f"You have selected the {player} class. Your current stats are (HP: {hp}, ATK: {atk}, SPD: {spd}) Current attacks are {attacks}"

            # else:
            #     return 'This role does not exist :/'
    # def get_role(self):
    #     if self.player_role in self.player_stats_dict:
    #         hp, atk, spd = self.player_stats_dict[self.player_role]
    #         attacks = self.player_moves_dict[self.player_role]
    #         # Assuming player, hp, atk, spd, attacks are variables
    #         return f"You have selected the {self.player_role} class. Your current stats are (HP: {hp}, ATK: {atk}, SPD: {spd}) Current attacks are {attacks}"
    #     return  "this role does not exist"

character = RpgCharacter('clown')
print(character.player_role)
# print (character.player_role)

