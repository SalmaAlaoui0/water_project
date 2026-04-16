from otree.api import *

class C(BaseConstants):
    NAME_IN_URL = 'water_game'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 5
    MAX_WATER = 80


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    water = models.IntegerField(
        min=1,
        max=C.MAX_WATER,
        label="How many liters of water do you want to use?"
    )

    result = models.FloatField()


class Decision(Page):
    form_model = 'player'
    form_fields = ['water']

    def before_next_page(self, timeout_happened=False):
        # In this context, 'self' is likely already the player object
        self.result = (self.water * 0.3) / 2



class Results(Page):
    def vars_for_template(player): # Note: 'player' is passed here automatically
        # No 'self.' needed!
        # print(f"DEBUG: Water is {player.water}, Result is {player.result}")
        
        return {
            "water": player.water,
            "result": player.result
        }

page_sequence = [Decision, Results]
