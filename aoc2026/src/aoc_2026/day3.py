from enum import Enum
from dataclasses import dataclass
from collections import namedtuple, defaultdict, deque

class Tile(Enum):
  Tree = "#"
  Empty = "."


@dataclass
class Grid:
  matrix: list[list[Tile]]
  max_y: int
  max_x: int


Coord = tuple[int, int]

Square = namedtuple("Square", ["tl", "tr", "br", "bl"])

def parse_input(inp: str) -> Grid:
  matrix = [[Tile.Tree if c == "#" else Tile.Empty for c in line] for line in inp.split("\n")]
  max_y = len(matrix) - 1
  max_x = len(matrix[0]) - 1

  return Grid(matrix, max_y, max_x)
  

def grid_contains(grid: Grid, point: Coord):
  y, x = point
  return y <= grid.max_y and x <= grid.max_x and y >= 0 and x >= 0


def get_corners(tl: Coord, span: int, rotation: int = 0) -> Square:
  y, x = tl
  return Square(
    tl = (y, x + rotation),
    tr = (y + rotation, x + span),
    br = (y + span, x + span - rotation),
    bl = (y + span - rotation, x),
  )


def print_coords_on_grid(grid: Grid, coords: list[Coord]):
  s_coords = set(coords)
  for y in range(grid.max_y + 1):
    print("".join("#" if (y,x) in s_coords else "." for x in range(grid.max_x + 1)))
  
  print("")


def part1(grid: Grid) -> int:
  found = 0
  
  for y in range(grid.max_y + 1):
    for x in range(grid.max_x  + 1):
      span = 1
      corners = get_corners((y, x), span)

      while all(grid_contains(grid, corner) for corner in corners):
        tiles = [grid.matrix[cy][cx] for cy, cx in corners]
        found += 1 if all(tile == Tile.Tree for tile in tiles) else 0
        span += 1
        corners  = get_corners((y,x), span)

  return found


def part2(grid: Grid) -> int:
  found = 0
  
  for y in range(grid.max_y + 1):
    for x in range(grid.max_x  + 1):
      span = 1

      # span, rotation
      to_visit = deque([(1, 0)])
      
      # span to set of rotations of square (coords sorted) around tl
      found_corners: dict[int, set[set[Coord]]] = defaultdict(set)

      while to_visit:
        span, rotation = to_visit.popleft()
        corners = get_corners((y, x), span, rotation)
        s_corners = frozenset[Coord](corners)
        
        if s_corners in found_corners[span]:
          continue

        found_corners[span].add(s_corners)

        if not all(grid_contains(grid, corner) for corner in corners):
          continue

        # print_coords_on_grid(grid, corners)
        tiles = [grid.matrix[cy][cx] for cy, cx in corners]
        found += 1 if all(tile == Tile.Tree for tile in tiles) else 0

        to_visit.append((span + 1, rotation))
        to_visit.append((span, rotation  + 1))

  return found
        
    

if __name__ == "__main__":
    s = ""
    with open("input/2026/3.txt") as f:
        s = f.read()
    
    grid = parse_input(s.strip())
    print(f"Part 1:")
    print(part1(grid))
    print("")
    print(f"Part 2:")
    print(part2(grid))