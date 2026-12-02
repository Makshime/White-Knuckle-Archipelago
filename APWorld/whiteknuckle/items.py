from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item,ItemClassification

if TYPE_CHECKING:
    from .world import WKWorld



ITEM_NAME_TO_ID = {
    "Interlude Ascent: Bazaar Access": 0xAA10000,
    "Global: Perk Reroll": 0xAA10009,
    "Global: Perk Oversupply": 0xAA100010,

    "I1: Recycler Upgrade": 0xAA11000,
    "I1: Sector Maintenance": 0xAA11001,
    "I1: Locker 1": 0xAA11002,
    "I1: Locker 2": 0xAA11003,
    "I1: Ration Vendor 1": 0xAA11004,
    "I1: Ration Vendor 2": 0xAA11005,
    "I1: ATM Install": 0xAA11006,
    "I1: Vendor Upgrade 1": 0xAA11007,
    "I1: Vendor Upgrade 2": 0xAA11008,

    "I2: Recycler Upgrade": 0xAA12000,
    "I2: Locker 1": 0xAA12001,
    "I2: Locker 2": 0xAA12002,
    "I2: Ration Vendor 1": 0xAA12003,
    "I2: Ration Vendor 2": 0xAA12004,
    "I2: Vendor Upgrade 1": 0xAA12005,
    "I2: Vendor Upgrade 2": 0xAA12006,
    "I2: Munitions Printer": 0xAA12007

    "I3: Recycler Upgrade": 0xAA13000,
    "I3: Locker 1": 0xAA13001,
    "I3: Locker 2": 0xAA13002,
    "I3: ATM Install": 0xAA13003,
    "I3: Vendor Upgrade": 0xAA13004,
    "I3: Rho Altar": 0xAA13005,

    "I4: Recycler Upgrade": 0xAA14000,
    "I4: Locker 1": 0xAA14001,
    "I4: Locker 2": 0xAA14002,
    "I4: Ration Vendor 1": 0xAA14003,
    "I4: Ration Vendor 2": 0xAA14004,
    "I4: Wine Vendor": 0xAA14005,
    "I4: ATM Install": 0xAA14006,
    "I4: Vendor Upgrade": 0xAA14007,
    "I4: Munitions Printer" 0xAA14008,
    
    "I5: Locker 1": 0xAA15000,
    "I5: Locker 2": 0xAA15001,
    "I5: Ration Vendor 1": 0xAA15002,
    "I5: Ration Vendor 2": 0xAA15003,
    "I5: ATM": 0xAA15004,
    "I5: Vendor Upgrade": 0xAA15005,
    "I5: Munitions Printer": 0xAA15006,

    "Permanent Extra Roach": 0xA900001,
    "10 Facility Credits": 0xA900002,

    "Progressive Region": 0xA900010,
    "Progressive Buff": 0xA900020,
    "Progressive Perk Machine": 0xA900030,
    "Progressive Trinket Slot": 0xA900040,
    
    "Perks: Grub": 0xAC00100,
    "Perks: Tier 1": 0xAC00101,
    "Perks: Tier 2": 0xAC00102,
    "Perks: Tier 3": 0xAC00103,
    "Perks: Tier 4": 0xAC00104,
    "Perks: Tier 5": 0xAC00105,
    "Unstable Perk: Adoption Day": 0xAC00106,
    "Unstable Perks: Delta Perks": 0xAC00107,
    "Unstable Perks: Tier 1": 0xAC00108,
    "Unstable Perks: Tier 2": 0xAC00109,
    "Unstable Perks: Tier 3": 0xAC0010A,
    
    "Perks: Tier 6": 0xAC0010B,
    "Unstable Perks: Tier 4": 0xAC0010C,

    "Abyss Room Unlocks": 0xAC00200,
    "Habitation Room Unlocks: 1": 0xAC00201,
    "Habitation Room Unlocks: 2": 0xAC00210,
    "Habitation Room Unlocks: 3": 0xAC00211,
    "Pipeworks Room Unlocks: 1": 0xAC00202,
    "Pipeworks Room Unlocks: 2": 0xAC00203,
    "Pipeworks Room Unlocks: 3": 0xAC00204,
    "Pipeworks Room Unlocks: 4": 0xAC0020E,
    "Pipeworks Room Unlocks: 5": 0xAC0020F,
    "Pipeworks: Organism Access": 0xA900100, #Gets a special variable due to being an achievement sort of thing

    "Expulsion Chute Access": 0xAC00205,
    "Tangled Sink Access": 0xAC00206,
    "Rotten Ducts Access": 0xAC00212,
    "Hadal Diver Access": 0xAC00213,

    "Silos Room Unlocks: 1": 0xAC00207,
    "Silos Room Unlocks: 2": 0xAC00208,
    "Silos Room Unlocks: 3": 0xAC00209,
    "Silos Room Unlocks: 4": 0xAC0020A,
    "Deep Storage Room Unlocks": 0xAC0020B,
    "Silos Room Unlocks: 5": 0xAC0020C,
    "Silos Room Unlocks: 6": 0xAC0020D,

    "Vendor Unlock: Autopitons": 0xAC00400,
    "Vendor Unlock: Blinkeyes": 0xAC00401,
    "Vendor Unlock: Explosive Rebars": 0xAC00402,
    "Vendor Unlock: Flare gun": 0xAC00403,
    "Vendor Unlock: Flares": 0xAC00404,
    "Vendor Unlock: Food bar": 0xAC00405,
    "Vendor Unlock: 10mm Ammo": 0xAC00406,
    "Vendor Unlock: Injector": 0xAC00407,
    "Vendor Unlock: Pills": 0xAC00408,
    "Vendor Unlock: Grubs": 0xAC00409,
    "Vendor Unlock: Grapple Pitons": 0xAC0040A,
    
    "Trinket: The Beta": 0xAD00000,
    "Trinket: Carabiner": 0xAD00001,
    "Trinket: Chalk": 0xAD00002,
    "Trinket: Employee ID": 0xAD00003,
    "Trinket: Gold Nugget": 0xAD00004,
    "Trinket: Mass Damper": 0xAD00005,
    "Trinket: Vial of Moon Rocks": 0xAD00006,
    "Trinket: Photo": 0xAD00007,
    "Trinket: Pouch": 0xAD00008,
    "Trinket: Larger Bag": 0xAD00009,
    "Trinket: Headlamp": 0xAD0000A,
    "Trinket: Climbing Shoes": 0xAD0000B,
    "Trinket: Helmet": 0xAD0000C,
    "Trinket: Calming Buddy": 0xAD0000D,
    "Trinket: Pulse Pump": 0xAD0000E,    

    #"Mode Selection Button - Tutorial": 0xAD00001,
    "Mode: Training Sector": 0xAE00001,
    "Mode: Endless": 0xAE00002,
    "Mode: Endless Underworks": 0xAE00003,
    "Mode: Endless Superstructure": 0xAE00004,
    "Mode: Endless Silos": 0xAE00005,
    "Mode: Endless Pipeworks": 0xAE00006,
    "Mode: Endless Habitation": 0xAE00007,
    "Mode: Endless Abyss": 0xAE00008,
    "Mode: Endless Nest": 0xAE00009,
    "Challenge Course: Advanced Course": 0xAE0000A,
    "Challenge Course: Shattered Chambers": 0xAE0000B,
    "Challenge Course: Roach Run": 0xAE0000C,
    "Challenge Course: Comms Array": 0xAE0000E,
    "Challenge Course: Shuttered Rift": 0xAE0000F,
    "Challenge Course: Boost Course": 0xAE00010,
    "Mode: Chimney": 0xAE00011,
    "Mode: Parasite.01":0xAE00012,
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Interlude Ascent: Bazaar Access": ItemClassification.useful,
    "Global: Perk Reroll": ItemClassification.useful,
    "Global: Perk Oversupply": ItemClassification.useful,

    "I1: Recycler Upgrade": ItemClassification.progression,
    "I1: Sector Maintenance": ItemClassification.useful,
    "I1: Locker 1": ItemClassification.useful,
    "I1: Locker 2": ItemClassification.useful,
    "I1: Ration Vendor 1": ItemClassification.useful,
    "I1: Ration Vendor 2": ItemClassification.useful,
    "I1: ATM Install": ItemClassification.useful,
    "I1: Vendor Upgrade 1": ItemClassification.useful,
    "I1: Vendor Upgrade 2": ItemClassification.useful,

    "I2: Recycler Upgrade": ItemClassification.progression,
    "I2: Locker 1": ItemClassification.useful,
    "I2: Locker 2": ItemClassification.useful,
    "I2: Ration Vendor 1": ItemClassification.useful,
    "I2: Ration Vendor 2": ItemClassification.useful,
    "I2: Vendor Upgrade 1": ItemClassification.useful,
    "I2: Vendor Upgrade 2": ItemClassification.useful,
    "I2: Munitions Printer": ItemClassification.useful,

    "I3: Recycler Upgrade": ItemClassification.progression,
    "I3: Locker 1": ItemClassification.useful,
    "I3: Locker 2": ItemClassification.useful,
    "I3: ATM Install": ItemClassification.useful,
    "I3: Vendor Upgrade": ItemClassification.useful,
    "I3: Rho Altar": ItemClassification.useful,

    "I4: Recycler Upgrade": ItemClassification.useful,
    "I4: Locker 1": ItemClassification.useful,
    "I4: Locker 2": ItemClassification.useful,
    "I4: Ration Vendor 1": ItemClassification.useful,
    "I4: Ration Vendor 2": ItemClassification.useful,
    "I4: Wine Vendor": ItemClassification.useful,
    "I4: ATM Install": ItemClassification.useful,
    "I4: Vendor Upgrade": ItemClassification.useful,
    "I4: Munitions Printer": ItemClassification.Useful,

    "I5: Locker 1": ItemClassification.Useful,
    "I5: Locker 2": ItemClassification.Useful,
    "I5: Ration Vendor 1": ItemClassification.Useful,
    "I5: Ration Vendor 2": ItemClassification.Useful,
    "I5: ATM": ItemClassification.Useful,
    "I5: Vendor Upgrade": ItemClassification.Useful,
    "I5: Munitions Printer": ItemClassification.Useful,
    
    "Permanent Extra Roach": ItemClassification.filler,
    "10 Facility Credits": ItemClassification.filler,

    "Progressive Region": ItemClassification.progression,
    "Progressive Buff": ItemClassification.progression,
    "Progressive Perk Machine": ItemClassification.progression,
    "Progressive Trinket Slot": ItemClassification.progression,

    "Perks: Grub": ItemClassification.useful,
    "Perks: Tier 1": ItemClassification.useful,
    "Perks: Tier 2": ItemClassification.useful,
    "Perks: Tier 3": ItemClassification.useful,
    "Perks: Tier 4": ItemClassification.useful,
    "Perks: Tier 5": ItemClassification.useful,
    "Unstable Perk: Adoption Day": ItemClassification.useful,
    "Unstable Perks: Delta Perks": ItemClassification.useful,
    "Unstable Perks: Tier 1": ItemClassification.useful,
    "Unstable Perks: Tier 2": ItemClassification.useful,
    "Unstable Perks: Tier 3": ItemClassification.useful,
    
    "Perks: Tier 6": ItemClassification.useful,
    "Unstable Perks: Tier 4": ItemClassification.useful,

    "Abyss Room Unlocks": ItemClassification.progression,
    "Habitation Room Unlocks: 1": ItemClassification.progression,
    "Habitation Room Unlocks: 2": ItemClassification.progression,
    "Habitation Room Unlocks: 3": ItemClassification.progression,
    "Pipeworks Room Unlocks: 1": ItemClassification.progression,
    "Pipeworks Room Unlocks: 2": ItemClassification.progression,
    "Pipeworks Room Unlocks: 3": ItemClassification.progression,
    "Pipeworks Room Unlocks: 4": ItemClassification.progression,
    "Pipeworks Room Unlocks: 5": ItemClassification.progression,

    "Expulsion Chute Access": ItemClassification.progression,
    "Tangled Sink Access": ItemClassification.progression,

    "Silos Room Unlocks: 1": ItemClassification.progression,
    "Silos Room Unlocks: 2": ItemClassification.progression,
    "Silos Room Unlocks: 3": ItemClassification.progression,
    "Silos Room Unlocks: 4": ItemClassification.progression,
    "Deep Storage Room Unlocks": ItemClassification.progression,
    "Silos Room Unlocks: 5": ItemClassification.progression,
    "Silos Room Unlocks: 6": ItemClassification.progression,
    
    "Expulsion Chute Access": ItemClassification.progression,
    "Tangled Sink Access": ItemClassification.progression,
    "Rotten Ducts Access": ItemClassification.progression,
    "Hadal Diver Access": ItemClassification.progression,
    
    "Vendor Unlock: Autopitons": ItemClassification.useful
    "Vendor Unlock: Blinkeyes": ItemClassification.useful
    "Vendor Unlock: Explosive Rebars": ItemClassification.useful
    "Vendor Unlock: Flare gun": ItemClassification.useful
    "Vendor Unlock: Flares": ItemClassification.useful
    "Vendor Unlock: Food bar": ItemClassification.useful
    "Vendor Unlock: 10mm Ammo": ItemClassification.filler
    "Vendor Unlock: Injector": ItemClassification.useful
    "Vendor Unlock: Pills": ItemClassification.useful
    "Vendor Unlock: Grubs": ItemClassification.useful
    "Vendor Unlock: Grapple Pitons": ItemClassification.useful

    "Trinket: The Beta": ItemClassification.useful,
    "Trinket: Carabiner": ItemClassification.useful,
    "Trinket: Chalk": ItemClassification.useful,
    "Trinket: Employee ID": ItemClassification.useful,
    "Trinket: Gold Nugget": ItemClassification.useful,
    "Trinket: Mass Damper": ItemClassification.useful,
    "Trinket: Vial of Moon Rocks": ItemClassification.useful,
    "Trinket: Photo": ItemClassification.useful,
    "Trinket: Pouch": ItemClassification.useful,
    "Trinket: Larger Bag": ItemClassification.useful,
    "Trinket: Headlamp": ItemClassification.useful,
    "Trinket: Climbing Shoes": ItemClassification.useful,
    "Trinket: Helmet": ItemClassification.useful,
    "Trinket: Calming Buddy": ItemClassification.useful,
    "Trinket: Pulse Pump": ItemClassification.useful,

    "Mode: Training Sector": ItemClassification.progression,

    "Mode: Endless": ItemClassification.useful,
    "Mode: Endless Underworks": ItemClassification.useful,
    "Mode: Endless Superstructure": ItemClassification.useful,
    "Mode: Endless Silos": ItemClassification.useful,
    "Mode: Endless Pipeworks": ItemClassification.useful,
    "Mode: Endless Habitation": ItemClassification.useful,
    "Mode: Endless Abyss": ItemClassification.useful,
    "Mode: Endless Nest": ItemClassification.useful,

    "Challenge Course: Advanced Course": ItemClassification.progression,
    "Challenge Course: Shattered Chambers": ItemClassification.progression,
    "Challenge Course: Roach Run": ItemClassification.progression,
    "Challenge Course: Comms Array": ItemClassification.progression,
    "Challenge Course: Shuttered Rift": ItemClassification.progression,
    "Challenge Course: Boost Course": ItemClassification.progression,

    "Mode: Chimney": ItemClassification.useful,
    "Mode: Parasite.01": ItemClassification.useful,
}

class WKItem(Item):
    game = "White Knuckle"

def get_random_filler_item_name(world: WKWorld) -> str:

    if world.random.randint(0,99) < 50:
        return "Permanent Extra Roach"
    return "10 Facility Credits"

def create_item_with_correct_classification(world: WKWorld, name: str) -> WKItem:

    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]
    return WKItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: WKWorld) -> None:

    itempool: list[Item] = []

    itempool += create_interlude_items(world)

    itempool += create_perk_unlocks(world)
    itempool += create_room_unlocks(world)
    itempool += create_challenge_modes(world)
    itempool += create_trinket_unlocks(world)

    itempool += create_buff_perks(world)
    itempool += create_perk_terminal_unlocks(world)
    itempool += create_progressive_access(world)

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    world.multiworld.itempool += itempool


def create_interlude_items(world:WKWorld) -> list[Item]:
    interludes: list[Item] = []
    if world.options.Goal_Region > 1:
        interludes += create_global_upgrades(world)
        interludes += create_i1_upgrades(world)
    if world.options.Goal_Region > 2:
        interludes += create_i2_upgrades(world)
    if world.options.Goal_Region > 3:
        interludes += create_i3_upgrades(world)
    if world.options.Goal_Region > 4:
        interludes += create_i4_upgrades(world)
    if world.options.Goal_Region > 5:
        interludes += create_i5_upgrades(world)
    return interludes

#TODO: Update these generation options!
def create_global_upgrades(world:WKWorld) -> list[Item]:
    return [
        world.create_item("Interlude Ascent: Bazaar Access"),
        world.create_item("Global: Perk Reroll"),
        world.create_item("Global: Perk Oversupply")
    ]

def create_i1_upgrades(world:WKWorld) -> list[Item]:
    return [
        world.create_item("I1: Recycler Upgrade"),
        world.create_item("I1: Sector Maintenance"),
        world.create_item("I1: Locker 1"),
        world.create_item("I1: Locker 2"),
        world.create_item("I1: Ration Vendor 1"),
        world.create_item("I1: Ration Vendor 2"),
        world.create_item("I1: ATM Install"),
        world.create_item("I1: Vendor Upgrade 1"),
        world.create_item("I1: Vendor Upgrade 2")
    ]

def create_i2_upgrades(world:WKWorld) -> list[Item]:
    return [
        world.create_item("I2: Recycler Upgrade"),
        world.create_item("I2: Locker 1"),
        world.create_item("I2: Locker 2"),
        world.create_item("I2: Ration Vendor 1"),
        world.create_item("I2: Ration Vendor 2"),
        world.create_item("I2: Vendor Upgrade 1"),
        world.create_item("I2: Vendor Upgrade 2"),
        world.create_item("I2: Munitions Printer")
    ]

def create_i3_upgrades(world:WKWorld) -> list[Item]:
    return [
        world.create_item("I3: Recycler Upgrade"),
        world.create_item("I3: Locker 1"),
        world.create_item("I3: Locker 2"),
        world.create_item("I3: ATM Install"),
        world.create_item("I3: Vendor Upgrade"),
        world.create_item("I3: Rho Altar")
    ]

def create_i4_upgrades(world:WKWorld) -> list[Item]:
    return [
        world.create_item("I4: Recycler Upgrade"),
        world.create_item("I4: Locker 1"),
        world.create_item("I4: Locker 2"),
        world.create_item("I4: Ration Vendor 1"),
        world.create_item("I4: Ration Vendor 2"),
        world.create_item("I4: Wine Vendor"),
        world.create_item("I4: ATM Install"),
        world.create_item("I4: Vendor Upgrade"),
        world.create_item("I4: Munitions Printer"),
    ]

def create_i5_upgrades(world:WKWorld) -> list[Item]:
    return [
        world.create_item("I5: Locker 1"),
        world.create_item("I5: Locker 2"),
        world.create_item("I5: Ration Vendor 1"),
        world.create_item("I5: Ration Vendor 2"),
        world.create_item("I5: ATM"),
        world.create_item("I5: Vendor Upgrade"),
        world.create_item("I5: Munitions Printer"),
    ]

def create_perk_unlocks(world:WKWorld) -> list[Item]:
    perks = []

    if world.options.Goal_Region > 1:
        perks += [world.create_item("Perks: Grub"),
                world.create_item("Perks: Tier 1"),
                world.create_item("Perks: Tier 2"),
                world.create_item("Perks: Tier 3"),
                world.create_item("Perks: Tier 4"),
                world.create_item("Perks: Tier 5")]

    return perks + [
        world.create_item("Unstable Perk: Adoption Day"),
        world.create_item("Unstable Perks: Delta Perks"),
        world.create_item("Unstable Perks: Tier 1"),
        world.create_item("Unstable Perks: Tier 2"),
        world.create_item("Unstable Perks: Tier 3"),
        world.create_item("Unstable Perks: Tier 4"),
    ]

def create_room_unlocks(world:WKWorld) -> list[Item]:
    items = []

    items += [
        world.create_item("Silos Room Unlocks: 1"),
        world.create_item("Silos Room Unlocks: 2"),
        world.create_item("Silos Room Unlocks: 3"),
        world.create_item("Silos Room Unlocks: 4"),
        world.create_item("Deep Storage Room Unlocks"),
        world.create_item("Tangled Sink Access")
        ]
    if world.options.Goal_Region == 1:
        return items

    items += [
        world.create_item("Pipeworks Room Unlocks: 1"),
        world.create_item("Pipeworks Room Unlocks: 2"),
        world.create_item("Pipeworks Room Unlocks: 3"),
        world.create_item("Pipeworks Room Unlocks: 4"),
        world.create_item("Pipeworks Room Unlocks: 5"),
        world.create_item("Expulsion Chute Access"),
        ]

    if world.options.Goal_Region == 2:
        return items

    items.append(world.create_item("Habitation Room Unlocks: 1"))
    items.append(world.create_item("Habitation Room Unlocks: 2"))
    items.append(world.create_item("Habitation Room Unlocks: 3"))
    items.append(world.create_item("Rotten Ducts Access"))

    if world.options.Goal_Region == 3:
        return items

    items.append(world.create_item("Abyss Room Unlocks"))
    items.append(world.create_item("Hadal Diver Access"))

    return items

def create_trinket_unlocks(world:WKWorld) -> list[Item]:

    return [
        world.create_item("Trinket: The Beta"),
        world.create_item("Trinket: Carabiner"),
        world.create_item("Trinket: Chalk"),
        world.create_item("Trinket: Employee ID"),
        world.create_item("Trinket: Gold Nugget"),
        world.create_item("Trinket: Mass Damper"),
        world.create_item("Trinket: Vial of Moon Rocks"),
        world.create_item("Trinket: Photo"),
        world.create_item("Trinket: Pouch"),
        world.create_item("Trinket: Larger Bag"),
        world.create_item("Trinket: Headlamp"),
        world.create_item("Trinket: Climbing Shoes"),
        world.create_item("Trinket: Helmet"),
        world.create_item("Trinket: Calming Buddy"),
        world.create_item("Trinket: Pulse Pump")
    ]

def create_buff_perks(world:WKWorld) -> list[Item]:
    out = []
    for i in range(world.options.Total_Buffs):
        out.append(world.create_item("Progressive Buff"))
    return out

def create_perk_terminal_unlocks(world:WKWorld) -> list[Item]:
    out = []

    if world.options.Goal_Region > 1:
        out.append(world.create_item("Progressive Perk Machine"))
    if world.options.Goal_Region > 2:
        out.append(world.create_item("Progressive Perk Machine"))
    if world.options.Goal_Region > 4:
        out.append(world.create_item("Progressive Perk Machine"))
    if world.options.Goal_Region > 5:
        out.append(world.create_item("Progressive Perk Machine"))

    return out

def create_progressive_access(world:WKWorld) -> list[Item]:
    out = []
    for i in range(world.options.Goal_Region):
        out.append(world.create_item("Progressive Region"))
    return out

def create_trinket_slots(world:WKWorld) -> list[Item]:
    out = []
    for i in range(world.options.Total_Trinket_Slots):
        out.append(world.create_item("Progressive Trinket Slot"))
    return out

def create_challenge_modes(world:WKWorld) -> list[Item]:

    if world.options.Include_Challenge_Modes == 2:
        return [
            world.create_item("Challenge Course: Advanced Course"),
            world.create_item("Challenge Course: Shattered Chambers"),
            world.create_item("Challenge Course: Roach Run"),
            world.create_item("Challenge Course: Comms Array"),
            world.create_item("Challenge Course: Shuttered Rift"),
            world.create_item("Challenge Course: Boost Course")
        ]
    else:
        return []

def create_training_sector(world:WKWorld) -> list[Item]:
    return [world.create_item("Training Sector Access")] if world.options.Include_Training_Sector else []
    
   

