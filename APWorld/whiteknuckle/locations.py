from __future__ import annotations
from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

if TYPE_CHECKING:
    from .world import WKWorld

LOCATION_NAME_TO_ID = {
    "Global: Bazaar Access": 0xAA10000,
    "Global: Starting Roaches T1": 0xAA10001,
    "Global: Starting Roaches T2": 0xAA10002,
    "Global: Starting Roaches T3": 0xAA10003,
    "Global: Calming Buddy Purchase": 0xAA10004,
    "Global: Pouch Purchase": 0xAA10005,
    "Global: Ornamental Hammer Purchase": 0xAA10006,
    "Global: Work Gloves Purchase": 0xAA10007,
    "Global: New Gloves Purchase": 0xAA10008,
    "Global: Biomod Oversupply": 0xAA10009,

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
    "I2: Munitions Printer": 0xAA12007,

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
    "I4: Munitions Printer": 0xAA14008
    
    "I5: Locker 1": 0xAA15000,
    "I5: Locker 2": 0xAA15001,
    "I5: Ration Vendor 1": 0xAA15002,
    "I5: Ration Vendor 2": 0xAA15003,
    "I5: ATM": 0xAA15004,
    "I5: Vendor Upgrade": 0xAA15005,
    "I5: Munitions Printer": 0xAA15006,
    
    #Room Checks
    "Silos: Deep Storage 01": 0xAB10000,
    "Silos: Deep Storage 03": 0xAB10001,
    "Silos: Deep Storage 06": 0xAB10002,
    "Silos: Deep Storage 09": 0xAB10003,
    "Silos: Deep Storage 10": 0xAB10004,
    "Silos: Deep Storage 15": 0xAB10005,
    "Silos: Air Exchange 02": 0xAB10006,
    "Silos: Air Exchange 03": 0xAB10007,
    "Silos: Air Exchange 04": 0xAB10008,
    "Silos: Air Exchange 08": 0xAB10009,
    "Silos: Shattered Chambers 01": 0xAB1000A,
    "Silos: Shattered Chambers 04": 0xAB1000B,
    "Silos: Shattered Chambers 08": 0xAB1000C,
    "Silos: Shattered Chambers 09": 0xAB1000D,
    "Silos: Shattered Chambers 10": 0xAB1000E,
    #yes these have wrong formatting for their IDs TODO: Fix the formatting both here and in the APItems.cs file
    #Deep Storage 1
    "Silos: Deep Storage 04": 0xAB10100,
    "Silos: Deep Storage 11": 0xAB10101,
    "Silos: Deep Storage 12": 0xAB10102,
    #Silos 1
    "Silos: Deep Storage 02": 0xAB10200,
    "Silos: Deep Storage 08": 0xAB10201,
    "Silos: Deep Storage 16": 0xAB10202,
    "Silos: Air Exchange 05": 0xAB10203,
    "Silos: Air Exchange 06": 0xAB10204,
    "Silos: Shattered Chambers 03": 0xAB10205,
    "Silos: Shattered Chambers 05": 0xAB10206,
    #Silos 2
    "Silos: Deep Storage 05": 0xAB10300,
    "Silos: Deep Storage 07": 0xAB10301,
    "Silos: Air Exchange 01": 0xAB10302,
    "Silos: Air Exchange 09": 0xAB10303,
    "Silos: Shattered Chambers 02": 0xAB10304,
    "Silos: Shattered Chambers 06": 0xAB10305,
    #Silos 3
    "Silos: Deep Storage 13": 0xAB10400,
    "Silos: Deep Storage 14": 0xAB10401,
    "Silos: Air Exchange 07": 0xAB10402,
    "Silos: Air Exchange 10": 0xAB10403,
    "Silos: Shattered Chambers 07": 0xAB10404,
    "Silos: Deep Storage 19": 0xAB10405,
    #Silos 4
    "Silos: Deep Storage 17": 0xAB10500,
    "Silos: Air Exchange 11": 0xAB10501,
    "Silos: Shattered Chambers 11": 0xAB10502,
    "Silos: Deep Storage 20": 0xAB10503,
    "Silos: Deep Storage 30": 0xAB10504,
    "Silos: Shattered Chambers 12": 0xAB10505,
    "Silos: Shattered Chambers 13": 0xAB10506,
    #Silos 5
    "Silos: Deep Storage 21": 0xAB10600,
    "Silos: Deep Storage 23": 0xAB10601,
    "Silos: Deep Storage 24": 0xAB10602,
    "Silos: Deep Storage 26": 0xAB10603,
    "Silos: Air Exchange 12": 0xAB10604,
    "Silos: Air Exchange 15": 0xAB10605,
    "Silos: Shattered Chambers 14": 0xAB10606,
    "Silos: Shattered Chambers 15": 0xAB10607,
    #Silos 6
    "Silos: Air Exchange 17": 0xAB10700,
    
    #Pipeworks
    "Pipeworks: Drainage 01": 0xAB20000,
    "Pipeworks: Drainage 02": 0xAB20001,
    "Pipeworks: Drainage 05": 0xAB20002,
    "Pipeworks: Drainage 07": 0xAB20003,
    "Pipeworks: Waste Heap 01": 0xAB20100
    "Pipeworks: Waste Heap 02": 0xAB20101
    "Pipeworks: Pipe Organ 02": 0xAB20200,
    "Pipeworks: Pipe Organ 05": 0xAB20201,
    "Pipeworks: Pipe Organ 06": 0xAB20202,
    "Pipeworks: Pipe Organ 07": 0xAB20203,
    #Pipeworks 1
    "Pipeworks: Drainage 03": 0xAB21000,
    "Pipeworks: Drainage 04": 0xAB21001,
    "Pipeworks: Waste Heap 04": 0xAB21100,
    "Pipeworks: Pipe Organ 01": 0xAB21200,
    "Pipeworks: Pipe Organ 03": 0xAB21201,
    #Pipeworks 2
    "Pipeworks: Drainage 06": 0xAB22000,
    "Pipeworks: Waste Heap 03": 0xAB22100,
    "Pipeworks: Pipe Organ 04": 0xAB22200,
    "Pipeworks: Pipe Organ 08": 0xAB22201,
    #Pipeworks 3
    "Pipeworks: Drainage 08": 0xAB23000,
    "Pipeworks: Drainage 09": 0xAB23001,
    "Pipeworks: Drainage 10": 0xAB23002,
    "Pipeworks: Waste Heap 05": 0xAB23100,
    "Pipeworks: Pipe Organ 09": 0xAB23200,
    #Pipeworks Organism
    "Pipeworks: Organism 01": 0xAB24000,
    "Pipeworks: Organism 02": 0xAB24001,
    "Pipeworks: Organism 03": 0xAB24002,
    "Pipeworks: Organism 04": 0xAB24003,
    "Pipeworks: Organism 05": 0xAB24004,
    "Pipeworks: Organism 06": 0xAB24005,
    #Pipeworks 4
    "Pipeworks: Drainage 11": 0xAB25000,
    "Pipeworks: Drainage 12": 0xAB25001,
    "Pipeworks: Pipe Organ 10": 0xAB25200,
    "Pipeworks: Pipe Organ 11": 0xAB25201,
    #Pipeworks 5
    "Pipeworks: Drainage 13": 0xAB26000,
    "Pipeworks: Drainage 14": 0xAB26001,
    "Pipeworks: Waste Heap 06": 0xAB26100,

    #Habitation
    "Habitation: Service Shaft 01": 0xAB30000,
    "Habitation: Service Shaft 02": 0xAB30001,
    "Habitation: Service Shaft 03": 0xAB30002,
    "Habitation: Service Shaft 04": 0xAB30003,
    "Habitation: Service Shaft 05": 0xAB30004,
    "Habitation: Service Shaft 06": 0xAB30005,
    "Habitation: Service Shaft Exit": 0xAB30006,
    "Habitation: Haunted Pier 01": 0xAB30100,
    "Habitation: Haunted Pier 02": 0xAB30101,
    "Habitation: Delta Labs Lobby": 0xAB30200,
    "Habitation: Delta Labs 01": 0xAB30201,
    "Habitation: Delta Labs 02": 0xAB30202,
    "Habitation: Delta Labs 03": 0xAB30203,
    "Habitation: Delta Labs 04": 0xAB30204,
    "Habitation: Delta Labs Exit": 0xAB30205,
    #Habitation 1
    "Habitation: Service Shaft 07": 0xAB31000,
    "Habitation: Haunted Pier 03": 0xAB31100,
    "Habitation: Haunted Pier 04": 0xAB31101,
    "Habitation: Delta Labs 05": 0xAB31200,
    "Habitation: Delta Labs 06": 0xAB31201,
    "Habitation: Delta Labs 07": 0xAB31202,
    "Habitation: Delta Labs 08": 0xAB31203,
    #Habitation 2
    "Habitation: Delta Labs 09"] = 0xAB32200,
    "Habitation: Delta Labs 12"] = 0xAB32201,
    #Habitation 3
    "Habitation: Delta Labs 10"] = 0xAB33200,
    "Habitation: Delta Labs 11"] = 0xAB33201,
    
    #Abyss
    "Abyss: Entrance": 0xAB40000,
    "Abyss: Exit": 0xAB40001,
    "Abyss: Transit 01": 0xAB40101,
    "Abyss: Transit 02": 0xAB40102,
    "Abyss: Transit 03": 0xAB40103,
    #"Abyss: Transit 04": 0xAB40104,
    "Abyss: Transit 05": 0xAB40105,
    #"Abyss: Transit 06": 0xAB40106,
    "Abyss: Handle 01": 0xAB40200,
    "Abyss: Hanging Gardens 01": 0xAB40300,
    "Abyss: Hanging Gardens 02": 0xAB40301,
    "Abyss: Hanging Gardens 03": 0xAB40302,
    "Abyss: Hanging Gardens 04": 0xAB40303,
    #Abyss Unlocks
    "Abyss: Transit 04": 0xAB41100,
    "Abyss: Transit 06": 0xAB41101,
    "Abyss: Handle 02": 0xAB41200,
    "Abyss: Hanging Gardens 05": 0xAB41300,
    "Abyss: Hanging Gardens 06": 0xAB41301,

    #Nest
    "Nest: Infested Labs 01": 0xAB50000,
    "Nest: Infested Labs 02": 0xAB50001,
    "Nest: Infested Labs 03": 0xAB50002,
    "Nest: Infested Labs 04": 0xAB50003,
    "Nest: Infested Labs 05": 0xAB50004,
    "Nest: Infested Labs Hunter Intro": 0xAB50005,
    "Nest: Infested Labs Chase 01": 0xAB50006,
    "Nest: Infested Labs Chase 02": 0xAB50007,
    "Nest: Feeding Trough 01": 0xAB50100,
    "Nest: Feeding Trough 02": 0xAB50101,
    "Nest: Feeding Trough 03": 0xAB50102,
    "Nest: Feeding Trough 04": 0xAB50103,
    "Nest: Feeding Trough 05": 0xAB50104,
    "Nest: Feeding Trough 06": 0xAB50105,
    "Nest: Feeding Trough 07": 0xAB50106,
    "Nest: Feeding Trough 08": 0xAB50107,
    "Nest: Hot Zone Intro": 0xAB50200,
    "Nest: Hot Zone Outro": 0xAB50201,
    "Nest: Hot Zone 01": 0xAB50202,
    "Nest: Hot Zone 02": 0xAB50203,
    "Nest: Hot Zone 03": 0xAB50204,
    "Nest: Hot Zone 04": 0xAB50205,

    "Tangled Sink Intro": 0xAB60000,
    "Tangled Sink 01": 0xAB60001,
    "Tangled Sink 02": 0xAB60002,
    "Tangled Sink 03": 0xAB60003,
    "Tangled Sink 04": 0xAB60004,

    "Expulsion Chute Start": 0xAB70000,
    "Expulsion Chute 01": 0xAB70001,
    "Expulsion Chute 02": 0xAB70002,
    "Expulsion Chute 03": 0xAB70003,
    "Expulsion Chute 04": 0xAB70004,
    "Expulsion Chute 05": 0xAB70005,
    "Expulsion Chute 06": 0xAB70006,
    "Expulsion Chute End": 0xAB70007,

    "Training Sector: Foundations 01": 0xAB80000,
    "Training Sector: Foundations 02": 0xAB80001,
    "Training Sector: Foundations 03": 0xAB80002,
    "Training Sector: Foundations 04": 0xAB80003,
    "Training Sector: Foundations 05": 0xAB80004,
    "Training Sector: Basic Climbing 01": 0xAB80005,
    "Training Sector: Basic Climbing 02": 0xAB80006,
    "Training Sector: Basic Climbing 03": 0xAB80007,
    "Training Sector: Basic Climbing 04": 0xAB80008,
    "Training Sector: Basic Climbing 05": 0xAB80009,
    "Training Sector: Basic Climbing 06": 0xAB8000A,
    "Training Sector: Sector Mastery 01": 0xAB8000B,
    "Training Sector: Sector Mastery 02": 0xAB8000C,
    
    "Rotten Duct: 01": 0xAB90000
    "Rotten Duct: 02": 0xAB90001
    "Rotten Duct: 03": 0xAB90003
    "Rotten Duct: 04": 0xAB90004
    "Rotten Duct: 05": 0xAB90005
    "Rotten Duct: Inter": 0xAB90006
    
    "Hadal Diver: Head": 0xABA0000
    "Hadal Diver: Small Segment 01": 0xABA0001
    "Hadal Diver: Small Segment 02": 0xABA0002
    "Hadal Diver: Small Segment 03": 0xABA0003
    "Hadal Diver: Small Segment 04": 0xABA0004
    "Hadal Diver: Small Segment 05": 0xABA0005
    "Hadal Diver: Small Segment 06": 0xABA0006
    "Hadal Diver: Small Segment 07": 0xABA0007
    "Hadal Diver: Small Segment 08": 0xABA0008
    "Hadal Diver: Big Segment 01": 0xABA0010
    "Hadal Diver: Big Segment 02": 0xABA0011
    "Hadal Diver: Big Segment 03": 0xABA0012

    #Core
    "Core: Machine Interrupt 01": 0xABB0000,
    "Core: Machine Interrupt 02": 0xABB0001,
    "Core: Machine Interrupt 03": 0xABB0002,
    "Core: Machine Interrupt 04": 0xABB0003,
    "Core: Machine Interrupt Electric 02": 0xABB0004,
    "Core: Machine Interrupt Electric 03": 0xABB0005,
    "Core: Machine Interrupt Electric 05": 0xABB0006,
    "Core: Machine Interrupt Intro": 0xABB0007,
    "Core: Mass Production 01":  0xABB0008,
    "Core: Mass Production 02": 0xABB0009,
    "Core: Mass Production 03": 0xABB000A,
    "Core: Mass Production Hall 01": 0xABB000B,
    "Core: Mass Production Hall 02": 0xABB000C,
    "Core: Mass Production Hall 03": 0xABB000D,
    "Core: Stress Test Intro": 0xABB000E,
    "Core: Stress Test I 01": 0xABB000F,
    "Core: Stress Test I 02": 0xABB0010,
    "Core: Stress Test II 01": 0xABB0011,
    "Core: Stress Test II 02": 0xABB0012,
    "Core: Stress Test III": 0xABB0013,


    "Advanced Course 1": 0xAF00000,
    "Advanced Course 2": 0xAF00001,
    "Advanced Course 3": 0xAF00002,
    "Advanced Course 4": 0xAF00003,

    "Fractured Territory 1": 0xAF00010,
    "Fractured Territory 2": 0xAF00011,
    "Fractured Territory 3": 0xAF00012,
    "Fractured Territory 4": 0xAF00013,

    "Roach Run 1": 0xAF00020,
    "Roach Run 2": 0xAF00021,
    "Roach Run 3": 0xAF00022,
    "Roach Run 4": 0xAF00023,

    "Comms Array 1": 0xAF00030,
    "Comms Array 2": 0xAF00031,
    "Comms Array 3": 0xAF00032,
    "Comms Array 4": 0xAF00033,

    "Shuttered Rift 1": 0xAF00040,
    "Shuttered Rift 2": 0xAF00041,
    "Shuttered Rift 3": 0xAF00042,
    "Shuttered Rift 4": 0xAF00043,

    "Boost Course 1": 0xAF00050,
    "Boost Course 2": 0xAF00051,
    "Boost Course 3": 0xAF00052,
    "Boost Course 4": 0xAF00053

}

class WKLocation(Location):
    game = "White Knuckle"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

def get_ids_with_location_names(location_ids: list[int]) -> dict[str, int | None]:
    keys = [k for k, v in LOCATION_NAME_TO_ID.items() if v in location_ids]
    return {k: v for k, v in zip(keys, location_ids)}

def create_all_locations(world: WKWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: WKWorld) -> None:

    global_shop = world.get_region("Global Shop")
    challenge_modes = world.get_region("Challenge Modes")
    training_sector = world.get_region("Training Sector")

    sink = world.get_region("Sink")
    chute = world.get_region("Chute")
    duct = world.get_region("Duct")
    diver = world.get_region("Diver")

    deep_storage = world.get_region("Silos 1")
    shattered_chambers = world.get_region("Silos 2")
    air_exchange = world.get_region("Silos 3")

    drainage_system = world.get_region("Pipeworks 1")
    waste_heap = world.get_region("Pipeworks 2")
    pipe_organ = world.get_region("Pipeworks 3")

    shaft = world.get_region("Habitation 1")
    pier = world.get_region("Habitation 2")
    delta_labs = world.get_region("Habitation 3")

    transit = world.get_region("Abyss 1")
    handle = world.get_region("Abyss 2")
    gardens = world.get_region("Abyss 3")

    lambda_labs = world.get_region("Nest 1")
    hot_zone = world.get_region("Nest 2")
    feeding_trough = world.get_region("Nest 3")
    
    core_1 = world.get_region("Core 1")
    core_2 = world.get_region("Core 2")
    core_3 = world.get_region("Core 3")

    interlude_1 = world.get_region("Interlude 1")
    interlude_2 = world.get_region("Interlude 2")
    interlude_3 = world.get_region("Interlude 3")
    interlude_4 = world.get_region("Interlude 4")
    interlude_5 = world.get_region("Interlude 5")

    global_shop.add_locations(
        get_location_names_with_ids(
            ["Global: Bazaar Access",
             "Global: Starting Roaches T1",
             "Global: Starting Roaches T2",
             "Global: Starting Roaches T3",
             "Global: Calming Buddy Purchase",
             "Global: Pouch Purchase",
             "Global: Ornamental Hammer Purchase",
             "Global: Work Gloves Purchase",
             "Global: New Gloves Purchase",
             "Global: Biomod Oversupply"]
        ), WKLocation
    )

    if world.options.Include_Challenge_Modes > 0:
        world.get_region("Challenge 1").add_locations(
            get_location_names_with_ids(
                ["Advanced Course 1",
                 "Advanced Course 2",
                 "Advanced Course 3",
                 "Advanced Course 4",
                 ]), WKLocation)
        world.get_region("Challenge 2").add_locations(
            get_location_names_with_ids(
                ["Fractured Territory 1",
                "Fractured Territory 2",
                "Fractured Territory 3",
                "Fractured Territory 4",
                ]), WKLocation)
        world.get_region("Challenge 3").add_locations(
            get_location_names_with_ids(
                ["Roach Run 1",
                "Roach Run 2",
                "Roach Run 3",
                "Roach Run 4",
                 ]), WKLocation)
        world.get_region("Challenge 4").add_locations(
            get_location_names_with_ids(
                ["Comms Array 1",
                "Comms Array 2",
                "Comms Array 3",
                "Comms Array 4",
                 ]), WKLocation)
        world.get_region("Challenge 5").add_locations(
            get_location_names_with_ids(
                ["Shuttered Rift 1",
                "Shuttered Rift 2",
                "Shuttered Rift 3",
                "Shuttered Rift 4",
                 ]), WKLocation)
        world.get_region("Challenge 6").add_locations(
            get_location_names_with_ids(
                ["Boost Course 1",
                "Boost Course 2",
                "Boost Course 3",
                "Boost Course 4",
                 ]), WKLocation)

    if world.options.Include_Training_Sector:
        training_sector.add_locations(
            get_location_names_with_ids([ "Training Sector: Foundations 01",
                "Training Sector: Foundations 02",
                "Training Sector: Foundations 03",
                "Training Sector: Foundations 04",
                "Training Sector: Foundations 05",
                "Training Sector: Basic Climbing 01",
                "Training Sector: Basic Climbing 02",
                "Training Sector: Basic Climbing 03",
                "Training Sector: Basic Climbing 04",
                "Training Sector: Basic Climbing 05",
                "Training Sector: Basic Climbing 06",
                "Training Sector: Sector Mastery 01",
                "Training Sector: Sector Mastery 02",
            ]), WKLocation
        )

    s = [f"Silos: Deep Storage {i:02d}" for i in range(1,22)] + ["Silos: Deep Storage 23", "Silos: Deep Storage 24", "Silos: Deep Storage 26", "Silos: Deep Storage 30"]
    deep_storage.add_locations(get_location_names_with_ids(), WKLocation)
    shattered_chambers.add_locations(get_location_names_with_ids([f"Silos: Shattered Chambers {i:02d}" for i in range(1,16)]), WKLocation)
    s = [f"Silos: Air Exchange {i:02d}" for i in range(1,14)] + ["Silos: Air Exchange 15", "Silos: Air Exchange 17"]
    air_exchange.add_locations(get_location_names_with_ids(s), WKLocation)
    sink.add_locations(get_ids_with_location_names(list(range(0xAB60000, 0xAB60005))), WKLocation)

    if world.options.Goal_Region > 1:
        chute.add_locations(get_ids_with_location_names(list(range(0xAB70000, 0xAB70008))), WKLocation)
        drainage_system.add_locations(get_location_names_with_ids([f"Pipeworks: Drainage {i:02d}" for i in range(1,15)]), WKLocation)
        waste_heap.add_locations(get_location_names_with_ids([f"Pipeworks: Waste Heap {i:02d}" for i in range(1,7)]), WKLocation)
        pipe_organ.add_locations(get_location_names_with_ids([f"Pipeworks: Pipe Organ {i:02d}" for i in range(1,13)]), WKLocation)
        pipe_organ.add_locations(get_location_names_with_ids(range(0xAB24000, 0xAB24006)
        interlude_1_locations = get_location_names_with_ids(
                        ["I1: Recycler Upgrade",
                         "I1: Sector Maintenance",
                         "I1: Locker 1",
                         "I1: Locker 2",
                         "I1: Ration Vendor 1",
                         "I1: Ration Vendor 2",
                         "I1: ATM Install",
                         "I1: Vendor Upgrade 1",
                         "I1: Vendor Upgrade 2"]
                    )
        interlude_1.add_locations(interlude_1_locations, WKLocation)
        

    if world.options.Goal_Region > 2:
        s = [f"Habitation: Service Shaft {i:02d}" for i in range(1,8)]
        s.append("Habitation: Service Shaft Exit")
        shaft.add_locations(get_location_names_with_ids(s), WKLocation)
        pier.add_locations(get_location_names_with_ids([f"Habitation: Haunted Pier {i:02d}" for i in range(1,5)]), WKLocation)
        s = [f"Habitation: Delta Labs {i:02d}" for i in range(1,13)]
        s.extend(["Habitation: Delta Labs Lobby", "Habitation: Delta Labs Exit"])
        delta_labs.add_locations(get_location_names_with_ids(s), WKLocation)
        s = [f"Rotten Duct: {i:02d}" for i in range(1, 6)]
        s.append("Rotten Duct: Inter")
        duct.add_locations(get_location_names_with_ids(s), WKLocation)
        interlude_2.add_locations(
            get_location_names_with_ids(
                ["I2: Recycler Upgrade",
                 "I2: Locker 1",
                 "I2: Locker 2",
                 "I2: Ration Vendor 1",
                 "I2: Ration Vendor 2",
                 "I2: Vendor Upgrade 1",
                 "I2: Vendor Upgrade 2",
                 "I2: Munitions Printer"
                 ]), WKLocation
        )
            

    if world.options.Goal_Region > 3:
        s = [f"Abyss: Transit {i:02d}" for i in range(1,7)]  
        transit.add_locations(get_location_names_with_ids(s), WKLocation)
        handle.add_locations(get_ids_with_location_names([0xAB40200,0xAB41200]), WKLocation)
        gardens.add_locations(get_location_names_with_ids([f"Abyss: Hanging Gardens {i:02d}" for i in range(1, 7)]), WKLocation)
        interlude_3.add_locations(
            get_location_names_with_ids(
                ["I3: Recycler Upgrade",
                 "I3: Locker 1",
                 "I3: Locker 2",
                 "I3: ATM Install",
                 "I3: Vendor Upgrade",
                 "I3: Rho Altar"]
            ), WKLocation
        )

    if world.options.Goal_Region > 4:
        lambda_labs.add_locations(get_ids_with_location_names(list(range(0xAB50000,0xAB50008))), WKLocation)
        feeding_trough.add_locations(get_ids_with_location_names(list(range(0xAB50100,0xAB50108))), WKLocation)
        hot_zone.add_locations(get_ids_with_location_names(list(range(0xAB50200,0xAB50206))), WKLocation)
        interlude_4.add_locations(
            get_location_names_with_ids(
                ["I4: Recycler Upgrade",
                 "I4: Locker 1",
                 "I4: Locker 2",
                 "I4: Ration Vendor 1",
                 "I4: Ration Vendor 2",
                 "I4: Wine Vendor",
                 "I4: ATM Install",
                 "I4: Vendor Upgrade",
                 "I4: Munitions Printer"]
            ), WKLocation
        )
    
    if world.options.Goal_Region > 5:
        core_1.add_locations(get_location_names_with_ids(
            ["Core: Stress Test Intro" + "Core: Stress Test I 01", "Core: Stress Test I 02" + "Core: Machine Interrupt Intro"] + 
            [f"Core: Machine Interrupt {i:02d}" for i in range(1,5)] + 
            ["Abyss: Machine Interrupt Electric 02", "Abyss: Machine Interrupt Electric 03", "Abyss: Machine Interrupt Electric 05"]
          ), WKLocation
        )
        core_2.add_locations(get_location_names_with_ids(
            [f"Core: Stress Test II 01", "Core: Stress Test II 02"]
          ), WKLocation
        )
        core_3.add_locations(get_location_names_with_ids(
            [f"Core: Mass Production {i:02d}" for i in range(1,4)] + [f"Core: Mass Production Hall {i:02d}" for i in range(1,4)] +
            ["Core: Stress Test III"]
          ), WKLocation
        )
        interlude_5.add_locations(get_location_names_with_ids(
            "I5: Locker 1",
            "I5: Locker 2",
            "I5: Ration Vendor 1",
            "I5: Ration Vendor 2",
            "I5: ATM",
            "I5: Vendor Upgrade",
            "I5: Munitions Printer"
          ), WKLocation
        )
        


def create_events(world : WKWorld) -> None:
    return

