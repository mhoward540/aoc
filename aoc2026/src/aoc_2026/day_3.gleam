import aoc_util/gridutil.{type Coord, type Grid}
import gleam/bool
import gleam/dict
import gleam/list
import gleam/set.{type Set}
import gleam/yielder

type Space {
  Tree
  Empty
}

fn parse_input(input: String) {
  gridutil.to_grid_transform(input, fn(c) {
    case c {
      "#" -> Tree
      "." -> Empty
      _ -> panic as "unknown grid space"
    }
  })
}

// walk squares of larger and larger size, until the span goes past the bound of the grid
// and return the set of top left corners that were found to make squares
fn walk(
  grid: Grid(Space),
  tl_corner: Coord,
  span: Int,
  found_count: Int,
) -> Int {
  let corners = [
    tl_corner,
    gridutil.right_dist(tl_corner, span),
    gridutil.down_dist(tl_corner, span),
    tl_corner |> gridutil.right_dist(span) |> gridutil.down_dist(span),
  ]

  use <- bool.guard(
    !list.all(corners, fn(coord) { gridutil.contains(grid, coord) }),
    found_count,
  )

  let corner_spaces =
    corners
    |> list.filter_map(fn(corner) { dict.get(grid.matrix, corner) })

  let all_corners_trees =
    corner_spaces
    |> list.all(fn(space) { space == Tree })

  let new_set = case list.length(corner_spaces) == 4, all_corners_trees {
    True, True -> found_count + 1
    _, _ -> found_count
  }

  walk(grid, tl_corner, span + 1, new_set)
}

fn walk_squares(grid: Grid(Space)) -> Int {
  grid
  |> gridutil.iter_grid
  |> yielder.fold(0, fn(acc, entry) {
    let #(coord, _val) = entry
    acc + walk(grid, coord, 1, 0)
  })
}

fn walk_squares_rot(grid: Grid(Space)) -> Int {
  todo
}

pub fn pt_1(input: String) {
  input
  |> parse_input
  |> walk_squares
}

pub fn pt_2(input: String) {
  input
  |> parse_input
}
