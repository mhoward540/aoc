from collections import Counter

def parse_inp(inp: str):
  lines = inp.strip().split("\n")
  freq = Counter(int(line) for line in lines)
  return freq

def part1(freqs: Counter[int]) -> int:
  top3 = [f_id for f_id, _freq in freqs.most_common(3)]
  return top3[0] * top3[1] * top3[2]

def part2(freqs: Counter[int]) -> int:
  bottom3 = [f_id for f_id, _freq in freqs.most_common()[-3:]]
  return bottom3[0] * bottom3[1] * bottom3[2]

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