from collections import Counter

def parse_inp(inp: str) -> dict[int, int]:
  lines = inp.strip().split("\n")
  freq = Counter(int(line) for line in lines)
  return freq

def part1(freq: dict[str, int]) -> int:
  top3 = [k for k, _ in sorted(freq.items(), key=lambda t: t[1], reverse=True)][:3]
  return top3[0] * top3[1] * top3[2]

def part2(freq: dict[str, int]) -> int:
  top3 = [int(k) for k, _ in sorted(freq.items(), key=lambda t: t[1])][:3]
  return top3[0] * top3[1] * top3[2]

if __name__ == "__main__":
    s = ""
    with open("input/2026/1.txt") as f:
        s = f.read()
    
    parsed = parse_inp(s)
    print(f"Part 1:")
    print(part1(parsed))
    print("")
    print(f"Part 2:")
    print(part2(parsed))