from dataclasses import dataclass
from itertools import product, chain


class ButtonPress:
    pass

@dataclass
class Num(ButtonPress):
    val: int

@dataclass
class MultBy(ButtonPress):
    val: int

@dataclass
class DivBy(ButtonPress):
    val: int

@dataclass
class ReplWith(ButtonPress):
    a: int
    b: int

@dataclass
class Oct(ButtonPress):
    pass

@dataclass
class Bksp(ButtonPress):
    pass



def handle_entry(entry: str) -> ButtonPress:
  if entry == "oct":
    return Oct()
  
  if entry == "bksp":
    return Bksp()

  if (entry[0] == "*" and (cons := MultBy)) or (entry[0] == "/" and (cons := DivBy)):
    return cons(int(entry[1:]))
  
  if "->" in entry:
    a, b = entry.split("->")
    return ReplWith(int(a), int(b))
  
  return Num(int(entry))

def parse_inp(inp: str):
  entries = inp.split(" ")
  cleaned = [entry[1:-1] for entry in entries]
  return [handle_entry(entry) for entry in cleaned]

def handle_presses(presses: tuple[ButtonPress, ...]) -> int:
  out = 0
  for press in presses:
    match press:
      case Num(num):
        out = (out * 10) + num
      case MultBy(num):
        out *= num
      case DivBy(num):
        out //= num
      case Oct():
        out = int(oct(out)[2:])
      case ReplWith(a, b):
        out = int( str(out).replace(str(a), str(b)) )
      case Bksp():
        out //= 10
  return out

def part1(buttons: list[ButtonPress]) -> int:
  presses: product[tuple[ButtonPress, ...]] = chain(
    (tuple([button]) for button in buttons),
    product(buttons, buttons),
    product(buttons, buttons, buttons)
  )

  return sum(set(handle_presses(p) for p in presses))


def part2(buttons: list[str]) -> int:
  pass

if __name__ == "__main__":
    s = ""
    with open("input/2026/5.txt") as f:
        s = f.read()
    
    parsed = parse_inp(s)
    print(f"Part 1:")
    print(part1(parsed))
    print("")
    print(f"Part 2:")
    print(part2(parsed))