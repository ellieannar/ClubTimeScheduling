import math
from dataclasses import dataclass
from enum import Enum, auto
import pandas as pd

import reports
from settings import settings



class CLUB_TYPE(Enum):
    GO_KART = auto()
    LASER_TAG = auto()



@dataclass
class Camper:
    first: str
    last: str
    cabin: str
    camper_id: int
    in_gokart_club: bool
    in_lasertag_club: bool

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

        if new_camper.camper_id in settings.campers:
            if club_type == CLUB_TYPE.GO_KART:
                settings.campers[new_camper.camper_id].in_gokart_club = True
                settings.total_in_gokart_club += 1
            else:
                settings.campers[new_camper.camper_id].in_lasertag_club = True
                settings.total_in_lasertag_club += 1
        else:
            if club_type == CLUB_TYPE.GO_KART:
                settings.total_in_gokart_club += 1
                new_camper.in_gokart_club = True
            else:
                new_camper.in_lasertag_club = True
                settings.total_in_lasertag_club += 1
            settings.campers[new_camper.camper_id] = new_camper


def print_duplicate_campers(self):
    for camper in settings.campers.values():
        if camper.in_gokart_club and camper.in_lasertag_club:
            print(camper.camper_id)
    #print("finished")

def print_all_campers(self):
    for camper in settings.campers.values():
        print(camper.first + " " + camper.last)


def sort_campers(self):

    # reset settings as needed:
    settings.gokart_cabins = {}
    settings.lasertag_cabins = {}
    settings.gokart_club_campers = {}
    settings.lasertag_club_campers = {}

    # sort into gokart club
    i = 0
    for camper in settings.campers.values():
        if camper.in_gokart_club:
            settings.gokart_club_campers[i] = camper
            i = i + 1

            counselor = camper.cabin

            if counselor in settings.gokart_cabins:
                settings.gokart_cabins[counselor].append(camper)
            else:
                settings.gokart_cabins[counselor] = [camper]

    # sort into lasertag club
    j = 0
    for camper in settings.campers.values():
        if camper.in_lasertag_club:
            settings.lasertag_club_campers[j] = camper
            j = j + 1
            counselor = camper.cabin

            if counselor in settings.lasertag_cabins:
                settings.lasertag_cabins[counselor].append(camper)
            else:
                settings.lasertag_cabins[counselor] = [camper]

    find_cabins_that_are_too_large(self)


def find_cabins_that_are_too_large(self):

    gokart_large_cabins = {}
    for counselor, count in settings.gokart_cabins.items():
        if len(count) > settings.gokart_capacity:
            gokart_large_cabins[counselor] = count
            # TODO: Add flag so user knows this was split
            # print(f"{counselor} has too many campers for gokart club")

    lasertag_large_cabins = {}
    for counselor, count in settings.lasertag_cabins.items():
        if len(count) > settings.lasertag_capacity:
            lasertag_large_cabins[counselor] = count
            # TODO: Add flag so user knows that this was split
            # print(f"{counselor} has too many campers for lasertag club")

    if len(gokart_large_cabins) > 0 or len(lasertag_large_cabins) > 0:
        split_cabins_that_are_too_large(gokart_large_cabins, lasertag_large_cabins, self)
    else:
        divide_campers_who_are_in_two_clubs(self)


def split_cabins_that_are_too_large(gokart_large_cabins, lasertag_large_cabins, self):
    # split gokart cabins into 2 groups
    for counselor, campers in gokart_large_cabins.items():
        # print(f"{counselor} is being split")
        half = len(campers) / 2
        for camper in settings.campers.values():
            if camper.cabin == counselor and half > 0:
                camper.cabin = counselor + " - group B"
                half -= 1

    # split lasertag cabins into 2 groups
    for counselor, campers in lasertag_large_cabins.items():
        # print(f"{counselor} is being split")
        half = len(campers) / 2
        for camper in settings.campers.values():
            if camper.cabin == counselor and half > 0:
                camper.cabin = counselor + " - group B"
                half -= 1

    sort_campers(self)


def divide_campers_who_are_in_two_clubs(self):
    gokart_in_both_clubs = {}
    lasertag_in_both_clubs = {}
    counselors_in_both_clubs = []

    # finds all counselors of campers in 2 clubs
    for camper in settings.campers.values():
        if camper.in_gokart_club and camper.in_lasertag_club:
            if camper.cabin not in counselors_in_both_clubs:
                counselors_in_both_clubs.append(camper.cabin)
                # print(f"{camper.cabin} has campers in 2 clubs")

    for counselor in counselors_in_both_clubs:
        gokart_in_both_clubs[counselor] = settings.gokart_cabins[counselor]
        lasertag_in_both_clubs[counselor] = settings.lasertag_cabins[counselor]

    sorted_gokart_cabins = sorted(
        gokart_in_both_clubs.items(),
        key=lambda cabin: len(cabin[1]),
        reverse=True
    )

    sorted_lasertag_cabins = sorted(
        lasertag_in_both_clubs.items(),
        key=lambda cabin: len(cabin[1]),
        reverse=True
    )

    # for cabin, campers in sorted_gokart_cabins:
        # print(f"{cabin}: {len(campers)} campers")
        # for camper in campers:
            # print(f"  {camper.first}")

    # start putting gokart campers in cabins:

    # keep track of where cabins cannot be placed
    cabins_cannot_be_in = {}
    club_index = 0
    while len(sorted_gokart_cabins) > 0:
        seated_cabins = []
        clubsize = 0
        for cabin, campers in sorted_gokart_cabins:
            club_seats_remaining = settings.gokart_capacity - clubsize
            if club_seats_remaining >= len(campers):
                # print(f"seating {cabin} in gokart club {club_index}")
                if club_index not in settings.gokart_clubs:
                    settings.gokart_clubs[club_index] = []

                settings.gokart_clubs[club_index].append(campers)
                clubsize += len(campers)
                seated_cabins.append((cabin,campers))
                cabins_cannot_be_in[cabin] = club_index

        for cabin in seated_cabins:
            sorted_gokart_cabins.remove(cabin)

        club_index += 1

    # start putting lasertag campers in cabins:
    club_index = 0
    while len(sorted_lasertag_cabins) > 0:
        seated_cabins = []
        clubsize = 0
        for cabin, campers in sorted_lasertag_cabins:
            club_seats_remaining = settings.lasertag_capacity - clubsize
            if club_seats_remaining >= len(campers) and cabins_cannot_be_in[cabin] != club_index:
                # print(f"seating {cabin} in lasertag club {club_index}")
                if club_index not in settings.lasertag_clubs:
                    settings.lasertag_clubs[club_index] = []

                settings.lasertag_clubs[club_index].append(campers)
                clubsize += len(campers)
                seated_cabins.append((cabin,campers))

        for cabin in seated_cabins:
            sorted_lasertag_cabins.remove(cabin)

        club_index += 1

    # remove cabins that have already been sorted
    for cabin in counselors_in_both_clubs:
        settings.gokart_cabins.pop(cabin, None)

    for cabin in counselors_in_both_clubs:
        settings.lasertag_cabins.pop(cabin, None)

    divide_campers_in_one_club(self)


def divide_campers_in_one_club(self):

    sorted_gokart_cabins = sorted(
        settings.gokart_cabins.items(),
        key=lambda cabin: len(cabin[1]),
        reverse=True
    )

    sorted_lasertag_cabins = sorted(
        settings.lasertag_cabins.items(),
        key=lambda cabin: len(cabin[1]),
        reverse=True
    )

    club_index = 0
    while len(sorted_gokart_cabins) > 0:
        if club_index not in settings.gokart_clubs:
            settings.gokart_clubs[club_index] = []

        club_seats_remaining = settings.gokart_capacity - sum(
            len(campers) for campers in settings.gokart_clubs[club_index]
        )
        seated_cabins = []
        for cabin, campers in sorted_gokart_cabins:
            if club_seats_remaining >= len(campers):
                # print(f"seating {cabin} in gokart club {club_index}")
                settings.gokart_clubs[club_index].append(campers)

                club_seats_remaining -= len(campers)
                seated_cabins.append((cabin, campers))

        for cabin in seated_cabins:
            sorted_gokart_cabins.remove(cabin)
        club_index += 1

    # TODO: Add logic for if a cabin needs to be split

    club_index = 0
    while len(sorted_lasertag_cabins) > 0:
        if club_index not in settings.lasertag_clubs:
            settings.lasertag_clubs[club_index] = []

        club_seats_remaining = settings.lasertag_capacity - sum(
            len(campers) for campers in settings.lasertag_clubs[club_index]
        )
        seated_cabins = []
        for cabin, campers in sorted_lasertag_cabins:
            if club_seats_remaining >= len(campers):
                # print(f"seating {cabin} in lasertag club {club_index}")
                settings.lasertag_clubs[club_index].append(campers)

                club_seats_remaining -= len(campers)
                seated_cabins.append((cabin, campers))

        for cabin in seated_cabins:
            sorted_lasertag_cabins.remove(cabin)

        club_index += 1

    # TODO: Add logic for if a cabin needs to be split
    print("FINISHED!")
    sort_and_finalize(self)


def sort_and_finalize(self):
    for clubtime, cabins in settings.gokart_clubs.items():

        # Sort campers by last name within each cabin
        sorted_cabins = []

        for cabin in cabins:
            sorted_cabin = sorted(cabin, key=lambda camper: camper.last.lower())
            sorted_cabins.append(sorted_cabin)

        # Sort cabins alphabetically by cabin name
        sorted_cabins.sort(key=lambda cabin: cabin[0].cabin.lower())

        # Store sorted cabins under the original club time
        settings.sorted_gokart_clubs[clubtime] = sorted_cabins

    for clubtime, cabins in settings.lasertag_clubs.items():

        # Sort campers by last name within each cabin
        sorted_cabins = []

        for cabin in cabins:
            sorted_cabin = sorted(cabin, key=lambda camper: camper.last.lower())
            sorted_cabins.append(sorted_cabin)

        # Sort cabins alphabetically by cabin name
        sorted_cabins.sort(key=lambda cabin: cabin[0].cabin.lower())

        # Store sorted cabins under the original club time
        settings.sorted_lasertag_clubs[clubtime] = sorted_cabins

    # Generate reports
    self.generated_reports = []

    reports.generate_leadership_gokart_file(self)
    reports.generate_counselor_gokart_file(self)
    reports.generate_store_gokart_file(self)
    reports.generate_store_lasertag_file(self)
    reports.generate_counselor_lasertag_file(self)
    reports.generate_leadership_lasertag_file(self)
