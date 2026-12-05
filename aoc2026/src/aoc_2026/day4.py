def parse_input(inp: str):
  return inp.split("\n")

def process_chunks(chunks: list[str]) -> int | None:
  cols = []
  for x in range(len(chunks[0])):
    col = [c for c in ]
    


def dumb_process_line(line: str) -> int:
  known_chars = set(line) - {"?"}

  for i in range(len(line)):
    prefix = line[:i + 1]
    q_mark_spaces = []


def process_line(line: str) -> int:
  for chunk_size in range(1, len(line)):
    chunks = [line[i : i + chunk_size] for i in range(0, len(line), chunk_size)]
    res = process_chunks(chunks)
    if res is not None:
      return res

# def process_line2(line: str) -> int:
#   for chunk_size in range(1, len(line)):
#     chunks = [line[i : i + chunk_size] for i in range(0, len(line), chunk_size)]
#     known_chunks = [chunk for chunk in chunks if "?" not in chunk]
#     known_of_size = [chunk for chunk in known_chunks if len(chunk) == chunk_size]
#     small_chunk = None
#     if len(line) % chunk_size != 0 a:
#       small_chunk = chunks[-1]
    
#     if set(known_of_size) != 1:
#       continue
    
    

#   print("")

#   return 0


def part1(lines: list[str]):
  return sum(process_line(line) for line in lines)

def part2(lines: list[str]):
  pass

if __name__ == "__main__":
    s = ""
    with open("input/2026/4.txt") as f:
        s = f.read()
    
    lines = parse_input(s.strip())
    print(f"Part 1:")
    print(part1(lines))
    print("")
    print(f"Part 2:")
    print(part2(lines))