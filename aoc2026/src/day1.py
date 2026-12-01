from collections import Counter


def part1(inp: str) -> int:
  lines = inp.strip().split("\n")
  freq = Counter(lines)
  top3 = [int(k) for k, _ in sorted(freq.items(), key=lambda t: t[1], reverse=True)][:3]
  return top3[0] * top3[1] * top3[2]

def part2(inp: str) -> int:
  lines = inp.strip().split("\n")
  freq = Counter(lines)
  top3 = [int(k) for k, _ in sorted(freq.items(), key=lambda t: t[1])][:3]
  return top3[0] * top3[1] * top3[2]

if __name__ == "__main__":
    s = ""
    with open("input/2026/1.txt") as f:
        s = f.read()
    
    print(f"Part 1:")
    print(part1(s))
    print("")
    print(f"Part 2:")
    print(part2(s))