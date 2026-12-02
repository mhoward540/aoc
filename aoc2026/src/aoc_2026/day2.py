from collections import Counter

_colors = "roygbv"
_dc = _colors + _colors
_index_map = {v: k for k, v in enumerate(_colors)}

def part1(program: str) -> int:
  i = 0
  for step in program:
    i += 1
    while _colors[ i % len(_colors) ] != step:
      i += 1
  
  return i


def part2(program: str) -> int:
  count = Counter(program)
  curr_step = "r"
  dist = 0

  while count:
    start = _index_map[curr_step]
    next_colors = _dc[start + 1 : start + 7][::-1]
    next_dists = list(range(6,0, -1))
    
    for next_dist, next_color in zip(next_dists, next_colors):
      
      if count.get(next_color, 0) == 0:
        continue
      
      curr_step = next_color
      dist += next_dist
      count[curr_step] -= 1
      if count[curr_step] == 0:
        del count[curr_step]
      break
    
  return dist
        
    

if __name__ == "__main__":
    s = ""
    with open("input/2026/2.txt") as f:
        s = f.read()
    
    print(f"Part 1:")
    print(part1(s))
    print("")
    print(f"Part 2:")
    print(part2(s))