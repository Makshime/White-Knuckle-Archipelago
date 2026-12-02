from __future__ import annotations
from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule, HasAllCounts

if TYPE_CHECKING:
    from .world import WKWorld

def set_all_rules(world: WKWorld) -> None:

    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)



def set_all_entrance_rules(world: WKWorld) -> None:

    s1_to_sink = world.get_entrance("Silos 1 to Sink")
    sink_to_i1 = world.get_entrance("Sink to Interlude 1")

    s1_to_s2 = world.get_entrance("Silos 1 to Silos 2")
    s1_to_s3 = world.get_entrance("Silos 1 to Silos 3")
    s2_to_i1 = world.get_entrance("Silos 2 to Interlude 1")
    s3_to_i1 = world.get_entrance("Silos 3 to Interlude 1")

    p1_to_chute = world.get_entrance("Pipeworks 1 to Chute")
    chute_to_i2 = world.get_entrance("Chute to Interlude 2")

    i1_to_p1 = world.get_entrance("Interlude 1 to Pipeworks 1")
    p1_to_p2 = world.get_entrance("Pipeworks 1 to Pipeworks 2")
    p2_to_p3 = world.get_entrance("Pipeworks 2 to Pipeworks 3")
    p3_to_i2 = world.get_entrance("Pipeworks 3 to Interlude 2")


    i2_to_h1 = world.get_entrance("Interlude 2 to Habitation 1")
    h1_to_h2 = world.get_entrance("Habitation 1 to Habitation 2")
    h2_to_h3 = world.get_entrance("Habitation 2 to Habitation 3")
    h3_to_i3 = world.get_entrance("Habitation 3 to Interlude 3")

    i3_to_a1 = world.get_entrance("Interlude 3 to Abyss 1")
    a1_to_a2 = world.get_entrance("Abyss 1 to Abyss 2")
    a2_to_a3 = world.get_entrance("Abyss 2 to Abyss 3")
    a3_to_i4 = world.get_entrance("Abyss 3 to Interlude 4")

    i4_to_n1 = world.get_entrance("Interlude 4 to Nest 1")
    i4_to_n2 = world.get_entrance("Interlude 4 to Nest 2")
    n1_to_n3 = world.get_entrance("Nest 1 to Nest 3")
    n2_to_n3 = world.get_entrance("Nest 2 to Nest 3")
    n3_to_i5 = world.get_entrance("Nest 3 to Interlude 5")
    
    i5_to_c1 = world.get_entrance("Interlude 5 to Core 1")
    c1_to_c2 = world.get_entrance("Core 1 to Core 2")
    c2_to_c3 = world.get_entrance("Core 2 to Core 3")

    #i1 logic rules
    world.set_rule(s2_to_i1, Has("Progressive Buff", 2))
    world.set_rule(s3_to_i1, Has("Progressive Buff", 2))
    world.set_rule(sink_to_i1, Has("Progressive Buff", 5))
    world.set_rule(s1_to_sink, HasAllCounts({"Progressive Buff": 2, "Tangled Sink Access": 1}))



    if world.options.Goal_Region > 1:
        world.set_rule(i1_to_p1, Has("Progressive Region", 1))
        world.set_rule(p1_to_chute, HasAllCounts(
            {"Progressive Buff": 5, "Expulsion Chute Access": 1}) | HasAllCounts(
            {"Progressive Buff": 3, "Progressive Perk Machine": 1,
             "Expulsion Chute Access": 1}))
        world.set_rule(chute_to_i2, Has("Progressive Buff", 7) | HasAllCounts(
            {"Progressive Buff": 5, "Progressive Perk Machine": 1}))
        world.set_rule(p3_to_i2, Has("Progressive Buff", 5) | HasAllCounts(
            {"Progressive Buff": 3, "Progressive Perk Machine": 1}))


    if world.options.Goal_Region > 2:
        world.set_rule(i2_to_h1, Has("Progressive Region", 2))
        world.set_rule(h2_to_h3, Has("Progressive Buff", 6) | HasAllCounts(
            {"Progressive Buff": 4, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 2, "Progressive Perk Machine": 2}))
        world.set_rule(h3_to_i3, Has("Progressive Buff", 7) | HasAllCounts(
            {"Progressive Buff": 5, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 3, "Progressive Perk Machine": 2}))


    if world.options.Goal_Region > 3:
        world.set_rule(i3_to_a1, Has("Progressive Region", 3))
        world.set_rule(a2_to_a3, Has("Progressive Buff", 9) | HasAllCounts(
            {"Progressive Buff": 7, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 6, "Progressive Perk Machine": 2}))
        world.set_rule(a3_to_i4, Has("Progressive Buff", 10) | HasAllCounts(
            {"Progressive Buff": 8, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 6, "Progressive Perk Machine": 2}))



    if world.options.Goal_Region > 4:
        world.set_rule(i4_to_n2, Has("Progressive Region", 4))
        world.set_rule(i4_to_n1, Has("Progressive Region", 4))
        world.set_rule(n2_to_n3, Has("Progressive Buff", 14) | HasAllCounts(
            {"Progressive Buff": 11, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 10, "Progressive Perk Machine": 2}) | HasAllCounts(
            {"Progressive Buff": 8, "Progressive Perk Machine": 3}))
        world.set_rule(n1_to_n3, Has("Progressive Buff", 13) | HasAllCounts(
            {"Progressive Buff": 11, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 10, "Progressive Perk Machine": 2}) | HasAllCounts(
            {"Progressive Buff": 8, "Progressive Perk Machine": 3}))
        world.set_rule(n3_to_i5, Has("Progressive Buff", 14) | HasAllCounts(
            {"Progressive Buff": 13, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 11, "Progressive Perk Machine": 2}) | HasAllCounts(
            {"Progressive Buff": 8, "Progressive Perk Machine": 3}))
    
    if world.options.Goal_Region > 5:
        world.set_rule(i5_to_c1, Has("Progressive Region", 5))
        world.set_rule(c1_to_c2, Has("Progressive Buff", 14) | HasAllCounts(
            {"Progressive Buff": 14, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 11, "Progressive Perk Machine": 2}) | HasAllCounts(
            {"Progressive Buff": 9, "Progressive Perk Machine": 3}) | HasAllCounts(
            {"Progressive Buff": 8, "Progressive Perk Machine": 4}))
        world.set_rule(c2_to_c3, Has("Progressive Buff", 15) | HasAllCounts(
            {"Progressive Buff": 14, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 12, "Progressive Perk Machine": 2}) | HasAllCounts(
            {"Progressive Buff": 10, "Progressive Perk Machine": 3}) | HasAllCounts(
            {"Progressive Buff": 9, "Progressive Perk Machine": 4}))


    set_challenge_region_rules(world)



def set_all_location_rules(world: WKWorld) -> None:

    can_be_rich: Rule = (HasAll("I1: Recycler Upgrade", "Trinket: Gold Nugget") |
                         (HasAll("I1: Recycler Upgrade", "I2: Recycler Upgrade", "I3: Recycler Upgrade")
                          & Has("Progressive Region", count = 2) & Has("Progressive Buff", count = 8)))

    expensive_items = [
        world.get_location("Global: Ornamental Hammer Purchase"),
        world.get_location("Global: New Gloves Purchase"),
        world.get_location("Global: Bazaar Access"),
        world.get_location("Global: Pouch Purchase"),
        world.get_location("Global: Calming Buddy Purchase"),
        world.get_location("Global: Work Gloves Purchase"),
        world.get_location("I4: Wine Vendor"),
        world.get_location("I3: Rho Altar"),
        world.get_location("I4: Munitions Printer"),
        world.get_location("I5: Munitions Printer"),
        world.get_location("I2: Munitions Printer")
    ]

    for item in expensive_items:
        world.set_rule(item, can_be_rich)
    
    if world.options.Include_Training_Sector:
        world.set_rule(world.get_entrance("Training Sector Access"), Has("Mode: Training Sector"))

    set_silos_unlock_rules(world)
    set_pipeworks_unlock_rules(world)
    set_habitation_abyss_unlock_rules(world)
    set_challenge_medal_rules(world)
    


def set_completion_condition(world: WKWorld) -> None:
    match world.options.Goal_Region:
        case 1:
            world.set_completion_rule(Has("Progressive Buff", 2))
        case 2:
            world.set_completion_rule(Has("Progressive Region", 1) & (Has("Progressive Buff", 5) | HasAllCounts({"Progressive Buff": 3, "Progressive Perk Machine": 1})))
        case 3:
            world.set_completion_rule(Has("Progressive Region", 2) & (Has("Progressive Buff", 7) | HasAllCounts(
            {"Progressive Buff": 5, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 3, "Progressive Perk Machine": 2})))
        case 4:
            world.set_completion_rule(Has("Progressive Region", 3) & (Has("Progressive Buff", 10) | HasAllCounts(
            {"Progressive Buff": 8, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 6, "Progressive Perk Machine": 2})))
        case 5:
            world.set_completion_rule(Has("Progressive Region", 4) & Has("Progressive Buff", 13) | HasAllCounts(
            {"Progressive Buff": 12, "Progressive Perk Machine": 1}) | HasAllCounts(
            {"Progressive Buff": 11, "Progressive Perk Machine": 2}) | HasAllCounts(
            {"Progressive Buff": 9, "Progressive Perk Machine": 3}))
        case 6:
            world.set_completion_rule(Has("Progressive Buff", 15) | HasAllCounts(
                {"Progressive Buff": 14, "Progressive Perk Machine": 1}) | HasAllCounts(
                {"Progressive Buff": 13, "Progressive Perk Machine": 2}) | HasAllCounts(
                {"Progressive Buff": 11, "Progressive Perk Machine": 3}) | HasAllCounts(
                {"Progressive Buff": 10, "Progressive Perk Machine": 4}))


def set_silos_unlock_rules(world: WKWorld) -> None:

    deep_1 = [
        "Silos: Deep Storage 04",
        "Silos: Deep Storage 11",
        "Silos: Deep Storage 12"
        ]
    silos_1 = [
        "Silos: Deep Storage 02",
        "Silos: Deep Storage 08",
        "Silos: Deep Storage 16",
        "Silos: Air Exchange 05",
        "Silos: Air Exchange 06",
        "Silos: Shattered Chambers 03",
        "Silos: Shattered Chambers 05"
        ]
    silos_2 = [
        "Silos: Deep Storage 05",
        "Silos: Deep Storage 07",
        "Silos: Air Exchange 01",
        "Silos: Air Exchange 09",
        "Silos: Shattered Chambers 02",
        "Silos: Shattered Chambers 06"
        ]
    silos_3 = [
        "Silos: Deep Storage 13",
        "Silos: Deep Storage 14",
        "Silos: Air Exchange 07",
        "Silos: Air Exchange 10",
        "Silos: Shattered Chambers 07",
        "M1_Silos_Storage_19"
        ]
    silos_4 = [
        "Silos: Deep Storage 17",
        "Silos: Air Exchange 11",
        "Silos: Shattered Chambers 11",
        "M1_Silos_Storage_20",
        "M1_Silos_Storage_30",
        "M1_Silos_Broken_12",
        "M1_Silos_Broken_13"
    ]
    silos_5 = [
        "M1_Silos_Storage_21",
        "M1_Silos_Storage_23",
        "M1_Silos_Storage_24",
        "M1_Silos_Storage_26",
        "M1_Silos_Air_12",
        "M1_Silos_Air_15",
        "M1_Silos_Broken_14",
        "M1_Silos_Broken_15"
    ]
    silos_6 = [
        "M1_Silos_Air_17"
    ] #yeah there's just one i'm asking why as well

    for name in deep_1:
        world.set_rule(world.get_location(name), Has("Deep Storage Room Unlocks"))
    for name in silos_1:
        world.set_rule(world.get_location(name), Has("Silos Room Unlocks: 1"))
    for name in silos_2:
        world.set_rule(world.get_location(name), Has("Silos Room Unlocks: 2"))
    for name in silos_3:
        world.set_rule(world.get_location(name), Has("Silos Room Unlocks: 3"))
    for name in silos_4:
        world.set_rule(world.get_location(name), Has("Silos Room Unlocks: 4"))
    for name in silos_5:
        world.set_rule(world.get_location(name), Has("Silos Room Unlocks: 5"))
    for name in silos_6:
        world.set_rule(world.get_location(name), Has("Silos Room Unlocks: 6"))


def set_pipeworks_unlock_rules(world:WKWorld) -> None:
    if world.options.Goal_Region == 1:
        return
    pipe_1 = [
        "Pipeworks: Drainage 03",
        "Pipeworks: Drainage 04",
        "Pipeworks: Waste Heap 04",
        "Pipeworks: Pipe Organ 01",
        "Pipeworks: Pipe Organ 03"
    ]
    pipe_2 = [
        "Pipeworks: Drainage 06",
        "Pipeworks: Waste Heap 03",
        "Pipeworks: Pipe Organ 04",
        "Pipeworks: Pipe Organ 08"
    ]
    pipe_3 = [
        "M2_Pipeworks_Drainage_08",
        "M2_Pipeworks_Drainage_09",
        "M2_Pipeworks_Drainage_10",
        "M2_Pipeworks_Waste_05",
        "M2_Pipeworks_Organ_09"
    ]
    pipe_4 = [
        "M2_Pipeworks_Drainage_11",
        "M2_Pipeworks_Drainage_12",
        "M2_Pipeworks_Organ_10",
        "M2_Pipeworks_Organ_11"
    ]
    pipe_5 = [
        "M2_Pipeworks_Drainage_13",
        "M2_Pipeworks_Drainage_14",
        "M2_Pipeworks_Waste_06"
    ]
    pipe_organism = [
         "Pipeworks: Organism 01",
         "Pipeworks: Organism 02",
         "Pipeworks: Organism 03",
         "Pipeworks: Organism 04",
         "Pipeworks: Organism 05",
         "Pipeworks: Organism 06"
    ]
    for name in pipe_1:
        world.set_rule(world.get_location(name), Has("Pipeworks Room Unlocks: 1"))
    for name in pipe_2:
        world.set_rule(world.get_location(name), Has("Pipeworks Room Unlocks: 2"))
    for name in pipe_3:
        world.set_rule(world.get_location(name), Has("Pipeworks Room Unlocks: 3"))
    for name in pipe_4:
        world.set_rule(world.get_location(name), Has("Pipeworks Room Unlocks: 4"))
    for name in pipe_5:
        world.set_rule(world.get_location(name), Has("Pipeworks Room Unlocks: 5"))
    

def set_habitation_abyss_unlock_rules(world:WKWorld) -> None:

    hab_1 = [
        "Habitation: Service Shaft 07",
        "Habitation: Haunted Pier 03",
        "Habitation: Haunted Pier 04",
        "Habitation: Delta Labs 05",
        "Habitation: Delta Labs 06",
        "Habitation: Delta Labs 07",
        "Habitation: Delta Labs 08"
    ]
    hab_2 = [
        "M3_Habitation_Lab_09",
        "M3_Habitation_Lab_12"
    ]
    hab_3 = [
        "M3_Habitation_Lab_10",
        "M3_Habitation_Lab_11"
    ]
    abyss_1 = [
        "M4_Abyss_Transit_04",
        "M4_Abyss_Transit_06",
        "M4_Abyss_Handle_02",
        "M4_Abyss_Garden_05",
        "M4_Abyss_Garden_06"
    ]
    if world.options.Goal_Region > 2:
        for name in hab_1:
            world.set_rule(world.get_location(name), Has("Habitation Room Unlocks: 1"))
        for name in hab_2:
            world.set_rule(world.get_location(name), Has("Habitation Room Unlocks: 2"))
        for name in hab_3:
            world.set_rule(world.get_location(name), Has("Habitation Room Unlocks: 3"))

    if world.options.Goal_Region > 3:
        for name in abyss_1:
            world.set_rule(world.get_location(name), Has("Abyss Room Unlocks"))


def set_challenge_region_rules(world:WKWorld) -> None:
    if world.options.Include_Challenge_Modes == 2:
        world.set_rule(world.get_entrance("Challenge 1 Access"), Has("Challenge Course: Advanced Course"))
        world.set_rule(world.get_entrance("Challenge 2 Access"), Has("Challenge Course: Shattered Chambers"))
        world.set_rule(world.get_entrance("Challenge 3 Access"), Has("Challenge Course: Roach Run"))
        world.set_rule(world.get_entrance("Challenge 4 Access"), Has("Challenge Course: Comms Array"))
        world.set_rule(world.get_entrance("Challenge 5 Access"), Has("Challenge Course: Shuttered Rift"))
        world.set_rule(world.get_entrance("Challenge 6 Access"), Has("Challenge Course: Boost Course"))



def set_challenge_medal_rules(world:WKWorld) -> None:
    if world.options.Include_Challenge_Modes != 0:
        world.set_rule(world.get_location("Advanced Course 1"), Has("Progressive Buff"))
        world.set_rule(world.get_location("Advanced Course 2"), Has("Progressive Buff", 5))
        world.set_rule(world.get_location("Advanced Course 3"), Has("Progressive Buff", 8))
        world.set_rule(world.get_location("Advanced Course 4"), Has("Progressive Buff", 10))

        world.set_rule(world.get_location("Fractured Territory 1"), Has("Progressive Buff", 2))
        world.set_rule(world.get_location("Fractured Territory 2"), Has("Progressive Buff", 6))
        world.set_rule(world.get_location("Fractured Territory 3"), Has("Progressive Buff", 8))
        world.set_rule(world.get_location("Fractured Territory 4"), Has("Progressive Buff", 12))

        world.set_rule(world.get_location("Roach Run 1"), Has("Progressive Buff", 4))
        world.set_rule(world.get_location("Roach Run 2"), Has("Progressive Buff", 5))
        world.set_rule(world.get_location("Roach Run 3"), Has("Progressive Buff", 8))
        world.set_rule(world.get_location("Roach Run 4"), Has("Progressive Buff", 10))

        world.set_rule(world.get_location("Comms Array 1"), Has("Progressive Buff", 5))
        world.set_rule(world.get_location("Comms Array 2"), Has("Progressive Buff", 7))
        world.set_rule(world.get_location("Comms Array 3"), Has("Progressive Buff", 9))
        world.set_rule(world.get_location("Comms Array 4"), Has("Progressive Buff", 12))

        world.set_rule(world.get_location("Shuttered Rift 1"), Has("Progressive Buff", 4))
        world.set_rule(world.get_location("Shuttered Rift 2"), Has("Progressive Buff", 5))
        world.set_rule(world.get_location("Shuttered Rift 3"), Has("Progressive Buff", 6))
        world.set_rule(world.get_location("Shuttered Rift 4"), Has("Progressive Buff", 7))

        world.set_rule(world.get_location("Boost Course 1"), Has("Progressive Buff", 8))
        world.set_rule(world.get_location("Boost Course 2"), Has("Progressive Buff", 9))
        world.set_rule(world.get_location("Boost Course 3"), Has("Progressive Buff", 10))
        world.set_rule(world.get_location("Boost Course 4"), Has("Progressive Buff", 12))




