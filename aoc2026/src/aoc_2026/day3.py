from enum import Enum
from dataclasses import dataclass

class Tile(Enum):
  Tree = "#"
  Empty = "."


@dataclass
class Grid:
  matrix: list[list[Tile]]
  max_y: int
  max_x: int


Coord = tuple[int, int]

def parse_input(inp: str) -> Grid:
  matrix = [[Tile.Tree if c == "#" else Tile.Empty for c in line] for line in inp.split("\n")]
  max_y = len(matrix) - 1
  max_x = len(matrix[0]) - 1

  return Grid(matrix, max_y, max_x)
  

def grid_contains(grid: Grid, point: Coord):
  y, x = point
  return y <= grid.max_x and x <= grid.max_x and y >= 0 and x >= 0

def get_corners(tl: Coord, span: int) -> list[Coord]:
  y, x = tl
  return [
    (y, x),
    (y, x + span),
    (y + span, x),
    (y + span, x + span)
  ]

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
  # print(grid)
  pass
        
    

if __name__ == "__main__":
    s = ""
    with open("input/2026/3.txt") as f:
        s = f.read()
    
    grid = parse_input(s)
    print(f"Part 1:")
    print(part1(grid))
    print("")
    print(f"Part 2:")
    print(part2(grid))