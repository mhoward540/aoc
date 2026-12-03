from enum import Enum

class Tile(Enum):
  Tree = "#"
  Empty = "."


class Grid:
  matrix: list[list[Tile]]
  max_y: int
  max_x: int


def parse_input(inp: str) -> Grid:
  str_grid = [[] for line in inp.split("\n")]
  


def part1(program: str) -> int:
  pass


def part2(program: str) -> int:
  pass
        
    

if __name__ == "__main__":
    s = ""
    with open("input/2026/3.txt") as f:
        s = f.read()
    
    print(f"Part 1:")
    print(part1(s))
    print("")
    print(f"Part 2:")
    print(part2(s))