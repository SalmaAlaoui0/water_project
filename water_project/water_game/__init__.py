from otree.api import *

class C(BaseConstants):
    NAME_IN_URL = 'water_game'
    PLAYERS_PER_GROUP = 5
    NUM_GROUPS = 10
    NUM_ROUNDS = 5
    MAX_WATER = 80


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    total_water = models.IntegerField(initial=0)
    remaining_water = models.IntegerField(initial=0)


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


class ResultsWaitPage(WaitPage):
    @staticmethod
    def after_all_players_arrive(group: Group):
        players = group.get_players()
        total_water = sum(p.water for p in players)
        group.total_water = total_water
        group.remaining_water = max(0, C.MAX_WATER - total_water)

        # Everyone in the group is affected by total extraction.
        depletion_factor = group.remaining_water / C.MAX_WATER
        for p in players:
            p.result = (p.water * 0.3) / 2 * depletion_factor



class Results(Page):
    def vars_for_template(player): # Note: 'player' is passed here automatically

        return {
            "water": player.water,
            "result": player.result,
            "group_total_water": player.group.total_water,
            "group_remaining_water": player.group.remaining_water,
            "player_id": player.id_in_group,
            "group_id": player.group.id_in_subsession,
        }

page_sequence = [Decision, ResultsWaitPage, Results]
