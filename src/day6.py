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


def distance_to_from(to_light_id: int, from_light_id: int, lights: dict[int, set[int]], seen: list[int]) -> int:
    # print ("visiting", from_light_id)

    if from_light_id == to_light_id:
        return len(seen)

    see_next = [connection for connection in lights[from_light_id] if connection not in seen]

    if len(see_next) <= 0:
        return 9999

    return min(map(lambda next_id: distance_to_from(to_light_id, next_id, lights, [*seen, from_light_id]), see_next))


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

    # find distance to fixed points
    distance_to_1 = distance_to_from(1, target_light_id, lights, [])
    distance_to_2 = distance_to_from(2, target_light_id, lights, [])
    distance_to_3 = distance_to_from(3, target_light_id, lights, [])
    print ("distance_1", distance_to_1)
    print ("distance_2", distance_to_2)
    print ("distance_3", distance_to_3)

    # treat distances as radiuses in circles and triangulate points
    for x in range(3000):
        for y in range(3000):
            if abs(light_id_1_x - x) + abs(light_id_1_y - y) == distance_to_1 and abs(light_id_2_x - x) + abs(light_id_2_y - y) == distance_to_2 and abs(light_id_3_x - x) + abs(light_id_3_y - y) == distance_to_3:
                return (x,y)

    return (0,0)
