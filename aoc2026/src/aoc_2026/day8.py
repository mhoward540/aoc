from collections import Counter

def parse_inp(inp: str):
  pass

def part1(freqs: Counter[int]) -> int:
  pass

def part2(freqs: Counter[int]) -> int:
  pass

if __name__ == "__main__":
    s = ""
    with open("input/2026/8.txt") as f:
        s = f.read()
    
    parsed = parse_inp(s)
    print(f"Part 1:")
    print(part1(parsed))
    print("")
    print(f"Part 2:")
    print(part2(parsed))