from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

if TYPE_CHECKING:
    from .world import DDGWorld

# A region is a container for locations ("checks"), which connects to other regions via "Entrance" objects.
# Many games will model their Regions after physical in-game places, but you can also have more abstract regions.
# For a location to be in logic, its containing region must be reachable.
# The Entrances connecting regions can have rules - more on that in rules.py.
# This makes regions especially useful for traversal logic ("Can the player reach this part of the map?")

# Every location must be inside a region, and you must have at least one region.
# This is why we create regions first, and then later we create the locations (in locations.py).


def create_and_connect_regions(world: DDGWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: DDGWorld) -> None:
    # Creating a region is as simple as calling the constructor of the Region class.
    tavern = Region("Jack's Tavern", world.player, world.multiworld)
    lounge = Region("Lou's Lounge", world.player, world.multiworld)
    vip_area = Region("VIP Area", world.player, world.multiworld)
    head_office = Region("Head Office", world.player, world.multiworld)
    hope = Region("Hope", world.player, world.multiworld)
    laboratory = Region("Laboratory", world.player, world.multiworld)
    apathy = Region("Apathy", world.player, world.multiworld)
    basement = Region("The Basement", world.player, world.multiworld)
    casino = Region("Sandy's Casino", world.player, world.multiworld)
    dungeon = Region("The Dungeon", world.player, world.multiworld)
    despair = Region("Despair", world.player, world.multiworld)
    surveillance = Region("Surveillance", world.player, world.multiworld)
    anxiety = Region("Anxiety", world.player, world.multiworld)
    

    # Let's put all these regions in a list.
    regions = [tavern, lounge, vip_area, head_office, hope, laboratory, apathy, basement, casino, dungeon, despair, surveillance, anxiety]

    # Some regions may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    if world.options.MaximumBet == world.options.MaximumBet.option_all_in:
        landlord = Region("Landlord's Office", world.player, world.multiworld)
        regions.append(landlord)

    # We now need to add these regions to multiworld.regions so that AP knows about their existence.
    world.multiworld.regions += regions


def connect_regions(world: DDGWorld) -> None:
    # We have regions now, but still need to connect them to each other.
    # But wait, we no longer have access to the region variables we created in create_all_regions()!
    # Luckily, once you've submitted your regions to multiworld.regions,
    # you can get them at any time using world.get_region(...).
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

 
    # An even easier way is to use the region.connect helper.
    tavern.connect(lounge, "Jack's Tavern to Lou's Lounge")
    tavern.connect(basement, "Jack's Tavern to The Basement")

    lounge.connect(vip_area, "Lou's Lounge to VIP Area")
    basement.connect(casino, "The Basement to Sandy's Casino")

    vip_area.connect(head_office, "VIP Area to Head Office")
    vip_area.connect(laboratory, "VIP Area to Laboratory")
    casino.connect(dungeon, "Sandy's Casino to The Dungeon")
    casino.connect(surveillance, "Sandy's Casino to Surveillance")

    head_office.connect(hope, "Head Office to Hope")
    laboratory.connect(apathy, "Laboratory to Apathy")
    dungeon.connect(despair, "The Dungeon to Despair")
    surveillance.connect(anxiety, "Surveillance to Anxiety")

    # The region.connect helper even allows adding a rule immediately.
    # We'll talk more about rule creation in the set_all_rules() function in rules.py.
    #overworld.connect(top_left_room, "Overworld to Top Left Room", lambda state: state.has("Key", world.player))

    # Some Entrances may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    # In this case, we previously created an extra "Top Middle Room" region that we now need to connect to Overworld.
    if world.options.MaximumBet == world.options.MaximumBet.option_all_in:
        landlord = world.get_region("Landlord's Office")
        hope.connect(landlord, "Hope to Landlord's Office")
        apathy.connect(landlord, "Apathy to Landlord's Office")
        despair.connect(landlord, "Despair to Landlord's Office")
        anxiety.connect(landlord, "Anxiety to Landlord's Office")
