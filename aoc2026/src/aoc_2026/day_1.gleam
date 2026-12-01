import gleam/dict
import gleam/int
import gleam/list
import gleam/option.{None, Some}
import gleam/string

fn parse_input(input: String) {
  input
  |> string.split("\n")
  |> list.map(fn(line) {
    let assert Ok(num) = int.parse(line)
    num
  })
  |> list.fold(dict.new(), fn(d, curr) {
    d
    |> dict.upsert(curr, fn(n) {
      case n {
        Some(i) -> i + 1
        None -> 0
      }
    })
  })
}

fn get_freq_prod(input: dict.Dict(Int, Int), asc: Bool) {
  let cmp = case asc {
    False -> fn(a: #(Int, Int), b: #(Int, Int)) { int.compare(a.1, b.1) }
    True -> fn(a: #(Int, Int), b: #(Int, Int)) { int.compare(b.1, a.1) }
  }

  input
  |> dict.to_list
  |> list.sort(cmp)
  |> list.map(fn(item) { item.0 })
  |> list.take(3)
  |> int.product
}

pub fn pt_1(input: String) {
  input
  |> parse_input
  |> get_freq_prod(True)
}

pub fn pt_2(input: String) {
  input
  |> parse_input
  |> get_freq_prod(False)
}
