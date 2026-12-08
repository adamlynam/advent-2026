import functools
import math
import sys


def parse_clues(lines: list[str]) -> dict[str, list[str, str, str, (int, int)]]:
    clues: dict[str, list[str, str, str, (int, int)]] = dict()

    for line in lines:
        location = line[:line.index(" ")]
        if location not in clues:
            clues[location] = list()
        if "at" in line:
            parts = line.split(" is at ")
            coordinates = parts[1].split(",")
            # print (coordinates)
            # if we get an "at" we might as well override the list with it
            clues[location].append(("at", "", "", (int(coordinates[0]), int(coordinates[1]))))
        elif "from" in line:
            parts = line.split(" is ")
            from_parts = parts[1].split(" from ")
            deltas = from_parts[0].split(",")
            clues[location].append(("from", from_parts[1], "", (int(deltas[0]), int(deltas[1]))))
            if from_parts[1] not in clues:
                clues[from_parts[1]] = list()
            clues[from_parts[1]].append(("from", location, "", (-int(deltas[0]), -int(deltas[1]))))
        elif "between" in line:
            parts = line.split(" is between ")
            between_locations = parts[1].split(" and ")
            clues[location].append(("between", between_locations[0], between_locations[1], (0, 0)))
            if between_locations[0] not in clues:
                clues[between_locations[0]] = list()
            clues[between_locations[0]].append(("middle", location, between_locations[1], (0, 0)))
            if between_locations[1] not in clues:
                clues[between_locations[1]] = list()
            clues[between_locations[1]].append(("middle", location, between_locations[0], (0, 0)))
        else:
            raise RuntimeError("Supported clue")

    return clues


def resolve_clue(location: str, clues: dict[str, list[str, str, str, (int, int)]]) -> tuple[int, int]:
    clues_left_to_resolve = clues
    known_locations: dict[str, (int, int)] = dict()

    while(location not in known_locations and len(clues_left_to_resolve) > 0):
        unresolved_clues: dict[str, list[str, str, str, (int, int)]] = clues_left_to_resolve.copy()
        print (f"{len(known_locations)} known")
        print (f"{len(unresolved_clues)} left to resolve")
        for location_to_resolve,clues_to_resolve in clues_left_to_resolve.items():
            for clue_to_resolve in clues_to_resolve:
                # print ("resolving", clue_to_resolve)
                if clue_to_resolve[0] == "at":
                    known_locations[location_to_resolve] = clue_to_resolve[3]
                    unresolved_clues.pop(location_to_resolve)
                elif clue_to_resolve[0] == "from":
                    if clue_to_resolve[1] in known_locations:
                        (other_location_x, other_location_y) = known_locations[clue_to_resolve[1]]
                        known_locations[location_to_resolve] = (other_location_x + clue_to_resolve[3][0], other_location_y + clue_to_resolve[3][1])
                        unresolved_clues.pop(location_to_resolve)
                elif clue_to_resolve[0] == "between":
                    if clue_to_resolve[1] in known_locations and clue_to_resolve[2] in known_locations:
                        (first_location_x, first_location_y) = known_locations[clue_to_resolve[1]]
                        (second_location_x, second_location_y) = known_locations[clue_to_resolve[2]]
                        known_locations[location_to_resolve] = ((first_location_x + second_location_x) / 2, (first_location_y + second_location_y) / 2)
                        unresolved_clues.pop(location_to_resolve)
                elif clue_to_resolve[0] == "middle":
                    if clue_to_resolve[1] in known_locations and clue_to_resolve[2] in known_locations:
                        (inner_location_x, inner_location_y) = known_locations[clue_to_resolve[1]]
                        (outer_location_x, outer_location_y) = known_locations[clue_to_resolve[2]]
                        known_locations[location_to_resolve] = (inner_location_x * 2 - outer_location_x, inner_location_y * 2 - outer_location_y)
                        unresolved_clues.pop(location_to_resolve)
                else:
                    raise RuntimeError("Unsupported clue")
        clues_left_to_resolve = unresolved_clues

    return known_locations[location]



def part1(lines: list[str]) -> int:
    return resolve_clue("SHOVEL", parse_clues(lines))


def part2(lines: list[str]) -> int:
    return resolve_clue("X", parse_clues(lines))
