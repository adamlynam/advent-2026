import functools
import math
import sys

sys.setrecursionlimit(10**6)

def parse_lights(lines: list[str]) -> dict[int, set[int]]:
    lights: dict[int, set[int]] = dict()

    for line in lines:
        parts = line.split("-")
        id = int(parts[0])
        connections = set(map(int, parts[1].split(",")))
        if id not in lights:
            lights[id] = connections
        else:
            lights[id] = lights[id].union(connections)

        for connection in connections:
            if connection not in lights:
                lights[connection] = set([id])
            else:
                lights[connection] = lights[connection].union(set([id]))

    return lights

def remove_lights_with_lowest_connections(lights: dict[int, set[int]]):
    keep_lights = {id: connections for (id, connections) in lights.items() if len(connections) >= 4}
    remove_lights = set([id for id,connections in lights.items() if len(connections) < 4])
    # print ("keep", keep_lights)

    for light_id in keep_lights.keys():
        keep_lights[light_id].difference_update(remove_lights)

    return keep_lights


def part1(lines: list[str]) -> int:
    lights = parse_lights(lines)

    while (len(lights) > 1):
        lights = remove_lights_with_lowest_connections(lights)
        # print (lights)

    return lights.popitem()[0]


def distance_to_from(to_light_id: int, from_light_id: int, lights: dict[int, set[int]]) -> int:
    to_visit: list[(int, int)] = [(from_light_id, 0)]
    visited = set([from_light_id])

    while (len(to_visit) > 0):
        (visiting_id,length) = to_visit.pop(0)
        if visiting_id == to_light_id:
            return length
        
        to_visit.extend([(id, length  + 1) for id in lights[visiting_id] if id not in visited])
        visited = visited.union([id for id in lights[visiting_id] if id not in visited])
        # print ("left to visit", to_visit)
        
    return -1


def triangulate(known_points: list[(int, int, int)], target_light_id: int, lights: dict[int, set[int]]) -> list[(int, int)]:
    # find distance to fixed points
    distances = []
    for known_point in known_points:
        distances.append((known_point[0], known_point[1], known_point[2], distance_to_from(known_point[0], target_light_id, lights)))

    coordinates: list[(int, int)] = list()

    for x in range(300):
        for y in range(300):
            intersection = True
            for distance in distances:
                if abs(distance[1] - x) + abs(distance[2] - y) != distance[3]:
                    intersection = False
                    break

            if intersection:
                coordinates.append((x, y))

    return coordinates


def part2(
        lines: list[str],
        light_id_1_x: int,
        light_id_1_y: int,
        light_id_2_x: int,
        light_id_2_y: int,
        light_id_3_x: int,
        light_id_3_y: int,
        target_light_id: int
    ) -> tuple[int, int]:
    lights = parse_lights(lines)

    known_points = [
        (1, light_id_1_x, light_id_1_y),
        (2, light_id_2_x, light_id_2_y),
        (3, light_id_3_x, light_id_3_y)
    ]
    all_points = set(lights.keys())
    unknown_points = all_points.difference(set([known_point[0] for known_point in known_points]))

    while (len(unknown_points) > 0):
        print (unknown_points)
        for unknown_point in unknown_points:
            print ("triangulating", unknown_point)
            possible_locations = triangulate(known_points, unknown_point, lights)
            if len(possible_locations) == 1:
                print ("pinpointed", unknown_point)
                known_points.append((unknown_point, possible_locations[0][0], possible_locations[0][1]))
        unknown_points = all_points.difference(set([known_point[0] for known_point in known_points]))

    # treat distances as radiuses in circles and triangulate points
    return triangulate(known_points, target_light_id, lights)[0]