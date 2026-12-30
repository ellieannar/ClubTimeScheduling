from dataclasses import dataclass


@dataclass
class Settings:
    gokart_capacity: int = 13
    lasertag_capacity: int = 25

    total_in_gokart_club = 0
    total_in_lasertag_club = 0

    # for final return
    gokart_clubs = {}
    lasertag_clubs = {}


    # Sorted
    sorted_gokart_clubs = {}
    sorted_lasertag_clubs = {}

    campers = {}
    gokart_cabins = {}
    lasertag_cabins = {}

    gokart_club_campers = {}
    lasertag_club_campers = {}

    leadership_lists = False
    counselor_lists = False
    store_lists = False

    club_times = [
        "Club 1 - Tuesday & Wednesday from 10:30-11:30",
        "Club 2 - Tuesday & Wednesday from 11:30-12:30",
        "Club 3 - Thursday & Friday from 10:30-11:30",
        "Club 4 - Thursday & Friday from 11:30-12:30",
        "Club 5 - Tuesday & Wednesday from 1:00-2:00",
        "Club 6 - Thursday & Friday from 1:00-2:00"
    ]

settings = Settings()
