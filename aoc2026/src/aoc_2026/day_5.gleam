import gleam/int
import gleam/list
import gleam/set.{type Set}
import gleam/string

type ButtonPress {
  Num(val: Int)
  MultBy(val: Int)
  DivBy(val: Int)
  ReplWith(a: Int, b: Int)
  Oct
  Bksp
}

fn parse_entry(entry: String) {
  let assert Ok(first_char) = string.first(entry)
  let len = string.length(entry)
  case first_char, len > 1, entry {
    _, _, oct if oct == "oct" -> Oct
    _, _, bksp if bksp == "bksp" -> Bksp
    "*", _, num -> {
      let assert Ok(num) = num |> string.drop_start(1) |> int.parse
      MultBy(num)
    }
    "/", _, num -> {
      let assert Ok(num) = num |> string.drop_start(1) |> int.parse
      DivBy(num)
    }
    _, True, _ -> {
      let assert [astr, bstr] = string.split(entry, "->")
      let assert Ok(a) = int.parse(astr)
      let assert Ok(b) = int.parse(bstr)
      ReplWith(a, b)
    }
    _, False, _ -> {
      let assert Ok(num) = int.parse(entry)
      Num(num)
    }
  }
}

fn parse_input(input: String) {
  input
  |> string.trim
  |> string.split(" ")
  |> list.map(fn(entry) {
    entry
    |> string.replace("[", "")
    |> string.replace("]", "")
  })
  |> list.map(parse_entry)
}

fn press_button(screen: Int, button: ButtonPress) -> Int {
  case button {
    Num(n) -> { screen * 10 } + n
    MultBy(n) -> screen * n
    DivBy(n) -> {
      let assert Ok(res) = int.divide(screen, n)
      res
    }
    Bksp -> {
      let assert Ok(res) = int.divide(screen, 10)
      res
    }
    ReplWith(a, b) -> {
      let screen_s = int.to_string(screen)
      let a_s = int.to_string(a)
      let b_s = int.to_string(b)
      let repl = string.replace(screen_s, a_s, b_s)
      let assert Ok(out) = int.parse(repl)
      out
    }
    Oct -> {
      let oct = int.to_base8(screen)
      let assert Ok(dec) = int.parse(oct)
      dec
    }
  }
}

fn press_buttons(buttons: List(ButtonPress)) {
  list.fold(buttons, 0, fn(screen, button) { press_button(screen, button) })
}

pub fn pt_1(input: String) {
  let buttons = parse_input(input)
  let two_buttons =
    {
      use a <- list.map(buttons)
      use b <- list.map(buttons)
      [a, b]
    }
    |> list.flatten

  let three_buttons =
    {
      use a <- list.map(buttons)
      use b <- list.map(buttons)
      use c <- list.map(buttons)
      [a, b, c]
    }
    |> list.flatten
    |> list.flatten

  // panic as "stop here"
  let all_presses =
    buttons
    |> list.map(fn(b) { [b] })
    |> list.append(two_buttons)
    |> list.append(three_buttons)

  all_presses
  |> list.fold(set.new(), fn(fo, curr_buttons) {
    let screen = press_buttons(curr_buttons)
    set.insert(fo, screen)
  })
  |> set.to_list
  |> int.sum
}

pub fn pt_2(input: String) {
  todo as "part 2 not implemented"
}
