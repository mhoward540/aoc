
Region = list[str]
LakeMap = list[Region]

Coord = tuple[int, int]

# class LakeMap:
#     max_y: int
#     max_x: int
#     map: dict[Coord, str]

def parse_inp(inp: str) -> LakeMap:
    regions = inp.split("\n\n")
    maps: list[list[str]] = []
    for region in regions:
        map = [list(line) for line in region.split("\n")]
        maps.append(map)  # ty:ignore[invalid-argument-type]
        # print(map)
        # print("")

    return maps


def solve_for_robot(region: Region, start_coord: Coord):
    to_visit: list[tuple[
        Coord, tuple[Coord, ...]
    ]] = [
        (start_coord, tuple())
    ]
    min_path_len = float("inf")

    while to_visit:
        coord, path = to_visit.pop(0)
        y, x = coord
        if y < 0 or x < 0 or y >= len(region) or x >= len(region[0]) or region[y][x] == "#" or len(path) > min_path_len:
            continue

        if region[y][x] == "S":
            print(path)
            min_path_len = min(min_path_len, len(path))
            continue

        if coord in path:
            continue

        for add_y, add_x in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            to_visit.append(
                ((add_y + y, add_x + x), (*path, coord))
            )

    print(min_path_len)
    return min_path_len

        

def solve_region(region: Region):
    robots: list[tuple[Coord, int]] = []
    robo_id = 0
    for y, line in enumerate(region):
        for x, space in enumerate(line):
            if space == "@":
                robots.append(
                    ((y, x), robo_id)
                )
                robo_id += 1

    total = 0
    for r_coord, robot in robots:
        total += solve_for_robot(region, r_coord)

    return total

def part1(map: LakeMap) -> int:
    total = 1
    for region in map:
        total *= solve_region(region)

    return total

        
    

def part2(maps: LakeMap) -> int:
  pass

if __name__ == "__main__":
    s = ""
    with open("input/2026/10.txt") as f:
        s = f.read()
    
    parsed = parse_inp(s)
    print(f"Part 1:")
    print(part1(parsed))
    print("")
    print(f"Part 2:")
    print(part2(parsed))