from dataclasses import dataclass
from itertools import product, chain
from functools import cache

class ButtonPress:
    pass

@dataclass(frozen=True)
class Num(ButtonPress):
    val: int

@dataclass(frozen=True)
class MultBy(ButtonPress):
    val: int

@dataclass(frozen=True)
class DivBy(ButtonPress):
    val: int

@dataclass(frozen=True)
class ReplWith(ButtonPress):
    a: int
    b: int

@dataclass(frozen=True)
class Oct(ButtonPress):
    pass

@dataclass(frozen=True)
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


# @cache
def handle_press(screen: int, press: ButtonPress):
  out = screen
  pre = out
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
  
  if out >= 10000:
    out = pre

  return out


def handle_presses(presses: tuple[ButtonPress, ...]) -> int:
  # print(presses)
  out = 0
  for press in presses:
    out = handle_press(out, press)

  return out


def handle_presses2(presses: tuple[ButtonPress, ...], d: dict[tuple[ButtonPress, ...], int]) -> int:
  if len(presses) == 1:
    res = handle_press(0, presses[0])
    d[presses] = res
    return res
  
  rest, curr = presses[1:], presses[0]
  if (state := d.get(rest)) is not None:
    res = handle_press(state, curr)
    d[presses] = res
    return res
  else:
    print("miss cache")
    res = handle_presses(presses)
    d[presses] = res
    return res
  
  
  

def part1(buttons: list[ButtonPress]) -> int:
  presses: product[tuple[ButtonPress, ...]] = chain(
    *(product(buttons, repeat=i) for i in range(1, 4))
  )
  d = dict()
  return sum(set(handle_presses2(p, d) for p in presses))


# 38_357_081 too low
def part2(buttons: list[ButtonPress]) -> int:
  presses = chain(
    *(product(buttons, repeat=i) for i in range(1, 11))
  )

  d = dict()
  return sum(set(handle_presses2(p,d) for p in presses))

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