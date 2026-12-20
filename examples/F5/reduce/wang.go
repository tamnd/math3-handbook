package reduce

// Tile is a Wang tile: a square with a colour on each edge, north, east,
// south and west. Tiles are not rotated.
type Tile struct {
	N, E, S, W byte
}

// Counter is the set of four tiles that add a carry to a binary digit:
// the digit b comes in from the south and the carry c from the east, the
// digit b xor c goes out to the north and the carry b and c to the west.
func Counter() []Tile {
	var ts []Tile
	for b := byte(0); b < 2; b++ {
		for c := byte(0); c < 2; c++ {
			ts = append(ts, Tile{N: '0' + (b ^ c), E: '0' + c, S: '0' + b, W: '0' + (b & c)})
		}
	}
	return ts
}

// Tiling fills a rectangle of rows by cols cells with the tiles ts so that
// neighbours agree on the colour of their common edge. Row 0 is the bottom
// row and column 0 the left column. If south is not empty, the bottom row
// must show the colours of south on its south edges, left to right; if east
// is not empty, the right column must show the colours of east on its east
// edges, bottom to top. Tiling fills the cells row by row from the bottom,
// right to left, and backtracks. It returns the first tiling found, or nil,
// and the number of tilings, counted up to limit.
func Tiling(ts []Tile, rows, cols int, south, east string, limit int) ([][]int, int) {
	// region wang
	grid := make([][]int, rows)
	for r := range grid {
		grid[r] = make([]int, cols)
	}
	var first [][]int
	count := 0
	var fill func(k int)
	fill = func(k int) {
		if count >= limit {
			return
		}
		if k == rows*cols {
			if count == 0 {
				first = make([][]int, rows)
				for r := range grid {
					first[r] = append([]int(nil), grid[r]...)
				}
			}
			count++
			return
		}
		r, c := k/cols, cols-1-k%cols
		for i, t := range ts {
			switch {
			case r == 0 && south != "" && t.S != south[c]:
			case r > 0 && t.S != ts[grid[r-1][c]].N:
			case c == cols-1 && east != "" && t.E != east[r]:
			case c < cols-1 && t.E != ts[grid[r][c+1]].W:
			default:
				grid[r][c] = i
				fill(k + 1)
			}
		}
	}
	fill(0)
	return first, count
	// endregion wang
}
