from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

# In this file, we define the options the player can pick.
# The most common types of options are Toggle, Range and Choice.

# Options will be in the game's template yaml.
# They will be represented by checkboxes, sliders etc. on the game's options page on the website.
# (Note: Options can also be made invisible from either of these places by overriding Option.visibility.
#  APQuest doesn't have an example of this, but this can be used for secret / hidden / advanced options.)

# For further reading on options, you can also read the Options API Document:
# https://github.com/ArchipelagoMW/Archipelago/blob/main/docs/options%20api.md


# The first type of Option we'll discuss is the Toggle.
# A toggle is an option that can either be on or off. This will be represented by a checkbox on the website.
# The default for a toggle is "off".
# If you want a toggle to be on by default, you can use the "DefaultOnToggle" class instead of the "Toggle" class.
#class HardMode(Toggle):
#    """
#    In hard mode, the basic enemy and the final boss will have more health.
#    The Health Upgrades become progression, as they are now required to beat the final boss.
#    """
#
#    # The docstring of an option is used as the description on the website and in the template yaml.
#
#    # You'll also want to set a display name, which will determine what the option is called on the website.
#    display_name = "Hard Mode"


#class Hammer(Toggle):
#    """
#    Adds another item to the itempool: The Hammer.
#    The top middle chest will now be locked behind a breakable wall, requiring the Hammer.
#    """
#
#    display_name = "Hammer"


#class ExtraStartingChest(Toggle):
#    """
#    Adds an extra chest in the bottom left, making room for an extra Confetti Cannon.
#    """
#
#    display_name = "Extra Starting Chest"

class Goal(Choice):
    """
    The goal to beat the game.
    all_dieties: Defeat all dieties in any order at the MaximumBet
    landlord: Defeat Bastard. This forces MaximumBet to All IN
    all_dieties_collector: Defeat all dieties in any order at the MaximumBet after unlocking enough cards.
    landlord_collector: Defeat Bastard after unlocking enough cards. This forces MaximumBet to All IN
    """
    display_name = "Goal"
    option_all_dieties = 0
    option_landlord = 1
    option_all_dieties_collector = 2
    option_landlord_collector = 3
    default = option_all_dieties

# A Range is a numeric option with a min and max value. This will be represented by a slider on the website.
class RequiredCards(Range):
    """
    How many unlocked cards are required to beat the game with goal all_dieties_collector or landlord_collector.
    """

    display_name = "Required Cards"

    range_start = 1
    range_end = 50

    # Range options must define an explicit default value.
    default = 10


# A Choice is an option with multiple discrete choices. This will be represented by a dropdown on the website.
class MaximumBet(Choice):
    """
    The maximum bet required for goal.
    If goal is landlord or landlord_collector, this is forced to All In
    """

    display_name = "Maximum Bet"

    option_keep_it_safe = 0
    option_double_down = 1
    option_triple_down = 2
    option_quadruple_down = 3
    option_all_in = 4

    # Choice options must define an explicit default value.
    default = option_all_in

    # For choices, you can also define aliases.
    # For example, we could make it so "player_sprite: kitty" resolves to "player_sprite: cat" like this:
    #alias_kitty = option_cat


# We must now define a dataclass inheriting from PerGameCommonOptions that we put all our options in.
# This is in the format "option_name_in_snake_case: OptionClassName".
@dataclass
class DDGOptions(PerGameCommonOptions):
    goal: Goal
    maximum_bet: MaximumBet
    required_cards: RequiredCards
    #extra_starting_chest: ExtraStartingChest
    #start_with_one_confetti_cannon: StartWithOneConfettiCannon
    #trap_chance: TrapChance
    #confetti_explosiveness: ConfettiExplosiveness
    #player_sprite: PlayerSprite


# If we want to group our options by similar type, we can do so as well. This looks nice on the website.
option_groups = [
    OptionGroup(
        "Gameplay Options",
        [Goal, RequiredCards, MaximumBet],
    ),
    #OptionGroup(
    #    "Aesthetic Options",
    #    [],
    #),
]

# Finally, we can define some option presets if we want the player to be able to quickly choose a specific "mode".
#option_presets = {
#    "boring": {
#        "hard_mode": False,
#        "hammer": False,
#        "extra_starting_chest": False,
#        "start_with_one_confetti_cannon": False,
#        "trap_chance": 0,
#        "confetti_explosiveness": ConfettiExplosiveness.range_start,
#        "player_sprite": PlayerSprite.option_human,
#    },
#    "the true way to play": {
#        "hard_mode": True,
#        "hammer": True,
#        "extra_starting_chest": True,
#        "start_with_one_confetti_cannon": True,
#        "trap_chance": 50,
#        "confetti_explosiveness": ConfettiExplosiveness.range_end,
#        "player_sprite": PlayerSprite.option_duck,
#    },
#}
