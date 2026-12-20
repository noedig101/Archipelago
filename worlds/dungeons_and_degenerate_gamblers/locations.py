from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import DDGWorld

# Every location must have a unique integer ID associated with it.
# We will have a lookup from location name to ID here that, in world.py, we will import and bind to the world class.
# Even if a location doesn't exist on specific options, it must be present in this lookup.
LOCATION_NAME_TO_ID = {
    "Tavern: Defeat Bartender": 1,
    "Tavern: Defeat Drunk": 2,
    "Tavern: Defeat Gambler": 3,
    "Tavern: Defeat Bard": 4,
    "Tavern: Defeat Janitor": 5,
    "Tavern: Defeat Poker Player": 6,
    "Tavern: Defeat Squire": 7,
    "Tavern: Defeat Sofa Sleeper": 8,
    "Tavern: Defeat Dwarf": 9,
    "Tavern: Defeat Manager": 10,

    "Lounge: Defeat Card Shark": 11,
    "Lounge: Defeat Luck Pusher": 12,
    "Lounge: Defeat Wizard": 13,
    "Lounge: Defeat Teacher": 14,
    "Lounge: Defeat Paparazza": 15,
    "Lounge: Defeat Gambler": 16,
    "Lounge: Defeat Thief": 17,
    "Lounge: Defeat Minotaur": 18,
    "Lounge: Defeat Investigator": 19,
    "Lounge: Defeat Cardographer": 20,
    "Lounge: Defeat Bouncer": 21,

    "VIP Area: Defeat Gambler": 22,
    "VIP Area: Defeat Actor": 23,
    "VIP Area: Defeat Rapper": 24,
    "VIP Area: Defeat Mr. President": 25,
    "VIP Area: Defeat DJ": 26,
    "VIP Area: Defeat Racer": 27,
    "VIP Area: Defeat Actress": 28,
    "VIP Area: Defeat Rocker": 29,
    "VIP Area: Defeat Fighter": 30,
    "VIP Area: Defeat Celebutante": 31,

    "Head Office: Defeat Gambler": 32,
    "Head Office: Defeat HR Department": 33,
    "Head Office: Defeat Reception": 34,
    "Head Office: Defeat Developer": 35,
    "Head Office: Defeat Psychologist": 36,
    "Head Office: Defeat Legal": 37,
    "Head Office: Defeat Marketing": 38,
    "Head Office: Defeat Cleaner": 39,
    "Head Office: Defeat Investors": 40,
    "Head Office: Defeat CEO": 41,

    "Hope: Defeat Cardian Angel": 42,
    "Hope: Defeat Diety of Hope": 43,

    "Laboratory: Defeat Enforcer": 44,
    "Laboratory: Defeat Test Subject": 45,
    "Laboratory: Defeat Clone": 46,
    "Laboratory: Defeat Programmer": 47,
    "Laboratory: Defeat Scientist": 48,
    "Laboratory: Defeat Failed Experiment": 49,
    "Laboratory: Defeat Superhero": 50,
    "Laboratory: Defeat Monkey": 51,
    "Laboratory: Defeat Gambler": 52,
    "Laboratory: Defeat AI": 53,

    "Apathy: Defeat Card Player": 54,
    "Apathy: Defeat Diety of Apathy": 55,

    "The Basement: Defeat Giant Rat": 56,
    "The Basement: Defeat Decromancer": 57,
    "The Basement: Defeat Witch": 58,
    "The Basement: Defeat The Collector": 59,
    "The Basement: Defeat Slime": 60,
    "The Basement: Defeat Knight of Cardonia": 61,
    "The Basement: Defeat Gambler": 62,
    "The Basement: Defeat Goblin": 63,
    "The Basement: Defeat Gremlin": 64,
    "The Basement: Defeat Skeleton": 65,
    "The Basement: Defeat Alucard": 66,

    "Sandy's Casino: Defeat Gambler": 67,
    "Sandy's Casino: Defeat Dog": 68,
    "Sandy's Casino: Defeat The Rain Man": 69,
    "Sandy's Casino: Defeat Floorperson": 70,
    "Sandy's Casino: Defeat Your Biggest Fan": 71,
    "Sandy's Casino: Defeat Hungover Guy": 72,
    "Sandy's Casino: Defeat Poker Player": 73,
    "Sandy's Casino: Defeat Accountant": 74,
    "Sandy's Casino: Defeat Chef": 75,
    "Sandy's Casino: Defeat Pit Boss": 76,

    "The Dungeon: Defeat Gambler": 77,
    "The Dungeon: Defeat The Collector": 78,
    "The Dungeon: Defeat Executioner": 79,
    "The Dungeon: Defeat Mad Scientist": 80,
    "The Dungeon: Defeat Zombie": 81,
    "The Dungeon: Defeat Cultist": 82,
    "The Dungeon: Defeat Speedrunner": 83,
    "The Dungeon: Defeat Mimic": 84,
    "The Dungeon: Defeat Treasure Hunter": 85,
    "The Dungeon: Defeat Debt Collector": 86,
    "The Dungeon: Defeat Dragon": 87,

    "Despair: Defeat Cardinal Sin: Greed": 88,
    "Despair: Defeat Diety of Despair": 89,

    "Surveillance: Defeat Security Guard": 90,
    "Surveillance: Defeat Angel": 91,
    "Surveillance: Defeat Cam Bot #21": 92,
    "Surveillance: Defeat ???": 93,
    "Surveillance: Defeat IT Guy": 94,
    "Surveillance: Defeat Update": 95,
    "Surveillance: Defeat Illuminati": 96,
    "Surveillance: Defeat Magic Lantern": 97,
    "Surveillance: Defeat Gambler": 98,
    "Surveillance: Defeat Big Brother": 99,

    "Anxiety: Defeat Cardiac Arrest": 100,
    "Anxiety: Defeat Diety of Anxiety": 101,

    "Landlord's Office: Defeat Billionare": 102,
    "Landlord's Office: Defeat Bastard": 103,
}


# Each Location instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Location class and override the "game" field.
class DDGLocation(Location):
    game = "Dungeons & Degenerate Gamblers"


# Let's make one more helper method before we begin actually creating locations.
# Later on in the code, we'll want specific subsections of LOCATION_NAME_TO_ID.
# To reduce the chance of copy-paste errors writing something like {"Chest": LOCATION_NAME_TO_ID["Chest"]},
# let's make a helper method that takes a list of location names and returns them as a dict with their IDs.
# Note: There is a minor typing quirk here. Some functions want location addresses to be an "int | None",
# so while our function here only ever returns dict[str, int], we annotate it as dict[str, int | None].
def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


def create_all_locations(world: DDGWorld) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: DDGWorld) -> None:
    # Finally, we need to put the Locations ("checks") into their regions.
    # Once again, before we do anything, we can grab our regions we created by using world.get_region()
    tavern = world.get_region("Jack's Tavern")
    lounge = world.get_region("Lou's Lounge")
    vip_area = world.get_region("VIP Area")
    head_office = world.get_region("Head Office")
    hope = world.get_region("Hope")
    laboratory = world.get_region("Laboratory")
    apathy = world.get_region("Apathy")
    basement = world.get_region("The Basement")
    casino = world.get_region("Sandy's Casino")
    dungeon = world.get_region("The Dungeon")
    despair = world.get_region("Despair")
    surveillance = world.get_region("Surveillance")
    anxiety = world.get_region("Anxiety")

    # One way to create locations is by just creating them directly via their constructor.
    #bottom_left_chest = APQuestLocation(
    #    world.player, "Bottom Left Chest", world.location_name_to_id["Bottom Left Chest"], overworld
    #)

    # You can then add them to the region.
    #overworld.locations.append(bottom_left_chest)

    # A simpler way to do this is by using the region.add_locations helper.
    # For this, you need to have a dict of location names to their IDs (i.e. a subset of location_name_to_id)
    # Aha! So that's why we made that "get_location_names_with_ids" helper method earlier.
    # You also need to pass your overridden Location class.
    tavern_locations = get_location_names_with_ids(
        [
            "Tavern: Defeat Bartender",
            "Tavern: Defeat Drunk",
            "Tavern: Defeat Gambler",
            "Tavern: Defeat Bard",
            "Tavern: Defeat Janitor",
            "Tavern: Defeat Poker Player",
            "Tavern: Defeat Squire",
            "Tavern: Defeat Sofa Sleeper",
            "Tavern: Defeat Dwarf",
            "Tavern: Defeat Manager"
        ]
    )
    tavern.add_locations(tavern_locations, DDGLocation)

    lounge_locations = get_location_names_with_ids(
        [
            "Lounge: Defeat Card Shark",
            "Lounge: Defeat Luck Pusher",
            "Lounge: Defeat Wizard",
            "Lounge: Defeat Teacher",
            "Lounge: Defeat Paparazza",
            "Lounge: Defeat Gambler",
            "Lounge: Defeat Thief",
            "Lounge: Defeat Minotaur",
            "Lounge: Defeat Investigator",
            "Lounge: Defeat Cardographer",
            "Lounge: Defeat Bouncer"
        ]
    )
    lounge.add_locations(lounge_locations, DDGLocation)

    vip_area_locations = get_location_names_with_ids(
        [
            "VIP Area: Defeat Gambler",
            "VIP Area: Defeat Actor",
            "VIP Area: Defeat Rapper",
            "VIP Area: Defeat Mr. President",
            "VIP Area: Defeat DJ",
            "VIP Area: Defeat Racer",
            "VIP Area: Defeat Actress",
            "VIP Area: Defeat Rocker",
            "VIP Area: Defeat Fighter",
            "VIP Area: Defeat Celebutante"
        ]
    )
    vip_area.add_locations(vip_area_locations, DDGLocation)

    head_office_locations = get_location_names_with_ids(
        [
            "Head Office: Defeat Gambler",
            "Head Office: Defeat HR Department",
            "Head Office: Defeat Reception",
            "Head Office: Defeat Developer",
            "Head Office: Defeat Psychologist",
            "Head Office: Defeat Legal",
            "Head Office: Defeat Marketing",
            "Head Office: Defeat Cleaner",
            "Head Office: Defeat Investors",
            "Head Office: Defeat CEO"
        ]
    )
    head_office.add_locations(head_office_locations, DDGLocation)

    hope_locations = get_location_names_with_ids(
        [
            "Hope: Defeat Cardian Angel",
            "Hope: Defeat Diety of Hope"
        ]
    )
    hope.add_locations(hope_locations, DDGLocation)

    laboratory_locations = get_location_names_with_ids(
        [
            "Laboratory: Defeat Enforcer",
            "Laboratory: Defeat Test Subject",
            "Laboratory: Defeat Clone",
            "Laboratory: Defeat Programmer",
            "Laboratory: Defeat Scientist",
            "Laboratory: Defeat Failed Experiment",
            "Laboratory: Defeat Superhero",
            "Laboratory: Defeat Monkey",
            "Laboratory: Defeat Gambler",
            "Laboratory: Defeat AI"
        ]
    )
    laboratory.add_locations(laboratory_locations, DDGLocation)

    apathy_locations = get_location_names_with_ids(
        [
            "Apathy: Defeat Card Player",
            "Apathy: Defeat Diety of Apathy"
        ]
    )
    apathy.add_locations(apathy_locations, DDGLocation)

    basement_locations = get_location_names_with_ids(
        [
            "The Basement: Defeat Giant Rat",
            "The Basement: Defeat Decromancer",
            "The Basement: Defeat Witch",
            "The Basement: Defeat The Collector",
            "The Basement: Defeat Slime",
            "The Basement: Defeat Knight of Cardonia",
            "The Basement: Defeat Gambler",
            "The Basement: Defeat Goblin",
            "The Basement: Defeat Gremlin",
            "The Basement: Defeat Skeleton",
            "The Basement: Defeat Alucard"
        ]
    )
    basement.add_locations(basement_locations, DDGLocation)

    casino_locations = get_location_names_with_ids(
        [
            "Sandy's Casino: Defeat Gambler",
            "Sandy's Casino: Defeat Dog",
            "Sandy's Casino: Defeat The Rain Man",
            "Sandy's Casino: Defeat Floorperson",
            "Sandy's Casino: Defeat Your Biggest Fan",
            "Sandy's Casino: Defeat Hungover Guy",
            "Sandy's Casino: Defeat Poker Player",
            "Sandy's Casino: Defeat Accountant",
            "Sandy's Casino: Defeat Chef",
            "Sandy's Casino: Defeat Pit Boss"
        ]
    )
    casino.add_locations(casino_locations, DDGLocation)

    dungeon_locations = get_location_names_with_ids(
        [
            "The Dungeon: Defeat Gambler",
            "The Dungeon: Defeat The Collector",
            "The Dungeon: Defeat Executioner",
            "The Dungeon: Defeat Mad Scientist",
            "The Dungeon: Defeat Zombie",
            "The Dungeon: Defeat Cultist",
            "The Dungeon: Defeat Speedrunner",
            "The Dungeon: Defeat Mimic",
            "The Dungeon: Defeat Treasure Hunter",
            "The Dungeon: Defeat Debt Collector",
            "The Dungeon: Defeat Dragon"
        ]
    )
    dungeon.add_locations(dungeon_locations, DDGLocation)

    despair_locations = get_location_names_with_ids(
        [
            "Despair: Defeat Cardinal Sin: Greed",
            "Despair: Defeat Diety of Despair"
        ]
    )
    despair.add_locations(despair_locations, DDGLocation)

    surveillance_locations = get_location_names_with_ids(
        [
            "Surveillance: Defeat Security Guard",
            "Surveillance: Defeat Angel",
            "Surveillance: Defeat Cam Bot #21",
            "Surveillance: Defeat ???",
            "Surveillance: Defeat IT Guy",
            "Surveillance: Defeat Update",
            "Surveillance: Defeat Illuminati",
            "Surveillance: Defeat Magic Lantern",
            "Surveillance: Defeat Gambler",
            "Surveillance: Defeat Big Brother"
        ]
    )
    surveillance.add_locations(surveillance_locations, DDGLocation)

    anxiety_locations = get_location_names_with_ids(
        [
            "Anxiety: Defeat Cardiac Arrest",
            "Anxiety: Defeat Diety of Anxiety"
        ]
    )
    anxiety.add_locations(anxiety_locations, DDGLocation)

    # Locations may be in different regions depending on the player's options.
    # In our case, the hammer option puts the Top Middle Chest into its own room called Top Middle Room.
    
    if world.options.MaximumBet == world.options.MaximumBet.option_all_in:
        landlord_locations = get_location_names_with_ids(
            [
                "Landlord's Office: Defeat Billionare",
                "Landlord's Office: Defeat Bastard"
            ]
        )
        landlord = world.get_region("Top Middle Room")
        landlord.add_locations(landlord_locations, DDGLocation)

    # Locations may exist only if the player enables certain options.
    # In our case, the extra_starting_chest option adds the Bottom Left Extra Chest location.
    #if world.options.extra_starting_chest:
    #   # Once again, it is important to stress that even though the Bottom Left Extra Chest location doesn't always
    #    # exist, it must still always be present in the world's location_name_to_id.
    #    # Whether the location actually exists in the seed is purely determined by whether we create and add it here.
    #    bottom_left_extra_chest = get_location_names_with_ids(["Bottom Left Extra Chest"])
    #    overworld.add_locations(bottom_left_extra_chest, APQuestLocation)


def create_events(world: DDGWorld) -> None:
    # Sometimes, the player may perform in-game actions that allow them to progress which are not related to Items.
    # In our case, the player must press a button in the top left room to open the final boss door.
    # AP has something for this purpose: "Event locations" and "Event items".
    # An event location is no different than a regular location, except it has the address "None".
    # It is treated during generation like any other location, but then it is discarded.
    # This location cannot be "sent" and its item cannot be "received", but the item can be used in logic rules.
    # Since we are creating more locations and adding them to regions, we need to grab those regions again first.
    #top_left_room = world.get_region("Top Left Room")
    #final_boss_room = world.get_region("Final Boss Room")

    # One way to create an event is simply to use one of the normal methods of creating a location.
    #button_in_top_left_room = APQuestLocation(world.player, "Top Left Room Button", None, top_left_room)
    #top_left_room.locations.append(button_in_top_left_room)

    # We then need to put an event item onto the location.
    # An event item is an item whose code is "None" (same as the event location's address),
    # and whose classification is "progression". Item creation will be discussed more in items.py.
    # Note: Usually, items are created in world.create_items(), which for us happens in items.py.
    # However, when the location of an item is known ahead of time (as is the case with an event location/item pair),
    # it is common practice to create the item when creating the location.
    # Since locations also have to be finalized after world.create_regions(), which runs before world.create_items(),
    # we'll create both the event location and the event item in our locations.py code.
    #button_item = items.APQuestItem("Top Left Room Button Pressed", ItemClassification.progression, None, world.player)
    #button_in_top_left_room.place_locked_item(button_item)

    # A way simpler way to do create an event location/item pair is by using the region.create_event helper.
    # Luckily, we have another event we want to create: The Victory event.
    # We will use this event to track whether the player can win the game.
    # The Victory event is a completely optional abstraction - This will be discussed more in set_rules().
    hope = world.get_region("Hope")
    apathy = world.get_region("Apathy")
    despair = world.get_region("Despair")
    anxiety = world.get_region("Anxiety")

    hope.add_event(
        "Hope: Defeat Diety of Hope (Event)",
        "Defeated Hope",
        location_type=DDGLocation,
        item_type=items.DDGItem
    )
    apathy.add_event(
        "Apathy: Defeat Diety of Apathy (Event)",
        "Defeated Apathy",
        location_type=DDGLocation,
        item_type=items.DDGItem
    )
    despair.add_event(
        "Despair: Defeat Diety of Despair (Event)",
        "Defeated Despair",
        location_type=DDGLocation,
        item_type=items.DDGItem
    )
    anxiety.add_event(
        "Anxiety: Defeat Diety of Anxiety (Event)",
        "Defeated Anxiety",
        location_type=DDGLocation,
        item_type=items.DDGItem
    )

    # If you create all your regions and locations line-by-line like this,
    # the length of your create_regions might get out of hand.
    # Many worlds use more data-driven approaches using dataclasses or NamedTuples.
    # However, it is worth understanding how the actual creation of regions and locations works,
    # That way, we're not just mindlessly copy-pasting! :)
    pass