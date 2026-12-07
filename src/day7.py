import functools
import math
import sys


known_locations: dict[str, (int, int)] = dict()


def parse_clues(lines: list[str]) -> dict[str, (str, str, str, (int, int))]:
    clues: dict[str, (str, str, str, (int, int))] = dict()

    for line in lines:
        location = line[:line.index(" ")]
        if "at" in line:
            parts = line.split(" is at ")
            coordinates = parts[1].split(",")
            # print (coordinates)
            clues[location] = ("at", "", "", (int(coordinates[0]), int(coordinates[1])))
        elif "from" in line:
            parts = line.split(" is ")
            from_parts = parts[1].split(" from ")
            deltas = from_parts[0].split(",")
            clues[location] = ("from", from_parts[1], "", (int(deltas[0]), int(deltas[1])))
        elif "between" in line:
            parts = line.split(" is between ")
            between_locations = parts[1].split(" and ")
            clues[location] = ("between", between_locations[0], between_locations[1], (0, 0))
        else:
            raise RuntimeError("Supported clue")

    return clues


def resolve_clue(location: str, clues: dict[str, (str, str, str, (int, int))]) -> tuple[int, int]:
    print ("forward", location)
    clue = clues[location]

    if clue[0] == "at":
        known_locations[location] = clue[3]
        return clue[3]
    elif clue[0] == "from":
        (first_location_x, other_location_y) = resolve_clue(clue[1], clues)
        known_locations[location] = (first_location_x + clue[3][0], other_location_y + clue[3][1])
        return (first_location_x + clue[3][0], other_location_y + clue[3][1])
    elif clue[0] == "between":
        (first_location_x, first_location_y) = resolve_clue(clue[1], clues)
        (second_location_x, second_location_y) = resolve_clue(clue[2], clues)
        known_locations[location] = ((first_location_x + second_location_x) / 2, (first_location_y + second_location_y) / 2)
        return ((first_location_x + second_location_x) / 2, (first_location_y + second_location_y) / 2)
    else:
        raise RuntimeError("Supported clue")


def part1(lines: list[str]) -> int:
    return resolve_clue("SHOVEL", parse_clues(lines))


def resolve_with_reverse_clues(location: str, clues: dict[str, (str, str, str, (int, int))]) -> tuple[int, int]:
    print ("reverse", location)

    if location in known_locations:
        return known_locations[location]

    # if location in clues:
    #     return resolve_clue(location, clues)

    matching_clues = {clue_location: clue for clue_location,clue in clues.items() if clue[1] == location or clue[2] == location}
    if len(matching_clues) <= 0:
        # no reverse rules
        clue = clues[location]

        if clue[0] == "at":
            known_locations[location] = clue[3]
            return clue[3]
        elif clue[0] == "from":
            (first_location_x, other_location_y) = resolve_with_reverse_clues(clue[1], clues)
            known_locations[location] = (first_location_x + clue[3][0], other_location_y + clue[3][1])
            return (first_location_x + clue[3][0], other_location_y + clue[3][1])
        elif clue[0] == "between":
            (first_location_x, first_location_y) = resolve_with_reverse_clues(clue[1], clues)
            (second_location_x, second_location_y) = resolve_with_reverse_clues(clue[2], clues)
            known_locations[location] = ((first_location_x + second_location_x) / 2, (first_location_y + second_location_y) / 2)
            return ((first_location_x + second_location_x) / 2, (first_location_y + second_location_y) / 2)
        else:
            raise RuntimeError("Supported clue")
    if len(matching_clues) != 1:
        raise RuntimeError("Rules need to be safely disambiguated")

    reverse_location, reversing_clue = matching_clues.popitem()
    if reversing_clue[0] == "from":
        (first_location_x, other_location_y) = resolve_with_reverse_clues(reverse_location, clues)
        known_locations[location] = (first_location_x - reversing_clue[3][0], other_location_y - reversing_clue[3][1])
        return (first_location_x - reversing_clue[3][0], other_location_y - reversing_clue[3][1])
    if reversing_clue[0] == "between":
        if reversing_clue[1] == location:
            (inner_location_x, inner_location_y) = resolve_with_reverse_clues(reverse_location, clues)
            (outer_location_x, outer_location_y) = resolve_with_reverse_clues(reversing_clue[2], clues)
        else:
            (inner_location_x, inner_location_y) = resolve_with_reverse_clues(reverse_location, clues)
            (outer_location_x, outer_location_y) = resolve_with_reverse_clues(reversing_clue[1], clues)
        known_locations[location] = (inner_location_x * 2 - outer_location_x, inner_location_y * 2 - outer_location_y)
        return (inner_location_x * 2 - outer_location_x, inner_location_y * 2 - outer_location_y)

    return (0,0)


def part2(lines: list[str]) -> int:
    resolve_clue("SHOVEL", parse_clues(lines))
    return resolve_with_reverse_clues("X", parse_clues(lines))
