from collections import Counter, namedtuple
from typing import NamedTuple

class PasswordDescription(NamedTuple):
  seed: str
  start: int
  length: int


def parse_inp(inp: str):
  lines = inp.split("\n")
  meat = [line.split(": ")[1] for line in lines]
  return PasswordDescription(
    seed=meat[0],
    start=int(meat[1]),
    length=int(meat[2])
  )

def part1(pwd: PasswordDescription) -> str:
  curr = pwd.seed
  n = 1
  while len(curr) < pwd.start + pwd.length:
    addtl = curr[n - 1 : n + n - 1]
    # print(addtl)
    curr += addtl[::-1]
    # print(curr)
    # print("")
    n += 1

  return curr[pwd.start - 1 : pwd.start + pwd.length - 1]

# brute force doesn't work
# potential approach:
# the string is basically repeating. Especially at larger values of N, the string will just be a huge copy of some part of the string
# we can work out how many iterations it would take to get to the proper lenght
# then maybe we can work backwards from there (this is where it falls apart) - which iteration did those characters come from?
# it seems like also this is asking for some kind of pointers approach, because copying and creating so many strings is kinda intensive
def part2(pwd: PasswordDescription) -> str:
  curr = pwd.seed
  n = 1
  more = 100000000000000
  while len(curr) < pwd.start + pwd.length + more:
    addtl = curr[n - 1 : n + n - 1]
    # print(addtl)
    curr += addtl[::-1]
    # print(curr)
    # print("")
    n += 1

  return curr[pwd.start + more - 1 : pwd.start + pwd.length + more - 1]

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