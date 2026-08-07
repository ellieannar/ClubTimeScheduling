import math
from dataclasses import dataclass
from enum import Enum, auto
import pandas as pd


class CLUB_TYPE(Enum):
    GO_KART = auto()
    LASER_TAG = auto()


@dataclass
class Settings:
    gokart_capacity: int = 13
    lasertag_capacity: int = 25
    total_in_gokart_club = 0
    total_in_lasertag_club = 0


@dataclass
class Camper:
    first: str
    last: str
    cabin: str
    camper_id: int
    in_gokart_club: bool
    in_lasertag_club: bool


campers = {}
cabins = {}
settings = Settings()
gokart_clubs = {}
lasertag_clubs = {}


def read_club_file(club_type: CLUB_TYPE, filename: str):
    print("Reading file ", club_type)
    df = pd.read_csv(filename)

    for _, row in df.iterrows():
        new_camper = Camper(
            first=row["FirstName"],
            last=row["LastName"],
            cabin=row["Cabin"],
            camper_id=row["RegistrationID"],
            in_gokart_club=False,
            in_lasertag_club=False
        )

        if new_camper.camper_id in campers:
            if club_type == CLUB_TYPE.GO_KART:
                campers[new_camper.camper_id].in_gokart_club = True
                settings.total_in_gokart_club += 1
            else:
                campers[new_camper.camper_id].in_lasertag_club = True
                settings.total_in_lasertag_club += 1
        else:
            if club_type == CLUB_TYPE.GO_KART:
                settings.total_in_gokart_club += 1
                new_camper.in_gokart_club = True
            else:
                new_camper.in_lasertag_club = True
                settings.total_in_lasertag_club += 1
            campers[new_camper.camper_id] = new_camper


def print_duplicate_campers(self):
    for camper in campers.values():
        if camper.in_gokart_club and camper.in_lasertag_club:
            print(camper.camper_id)
    print("finished")
    sort_campers_into_cabins(self)


def sort_campers_into_cabins(self):
    for camper in campers.values():
        if camper.cabin not in cabins:
            cabins[camper.cabin] = []

        cabins[camper.cabin].append(camper)

    for cabin_name, camper_list in cabins.items():
        print(cabin_name)
        for camper in camper_list:
            print(f"    {camper.first} {camper.last}")

    set_up_clubs(self)


def set_up_clubs(self):
    total_gokart_clubs = math.ceil(settings.total_in_gokart_club / settings.gokart_capacity)
    total_lasertag_clubs = math.ceil(settings.total_in_lasertag_club / settings.lasertag_capacity)

    for i in total_gokart_clubs:
        gokart_clubs[i] = []

    for i in total_lasertag_clubs:
        lasertag_clubs[i] = []

    print("Totals:", total_gokart_clubs)
    get_all_duplicate_cabins(self)


def get_all_duplicate_cabins(self):
    duplicate_cabin_names = []

    for camper in campers.values():
        if camper.in_lasertag_club and camper.in_gokart_club and camper.cabin not in duplicate_cabin_names:
            duplicate_cabin_names.append(camper.cabin)

    for cabin in duplicate_cabin_names:
        print(cabin)
