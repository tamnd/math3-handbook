// Package puzzle holds the programs of D11, Chapter 2: the state graph of the 8-puzzle and the parity test that
// decides which positions can be solved. A position lists the tiles of the 3 by 3 board row by row, with 0 for the
// blank. BFS walks the state graph from a position and finds every position it can reach, with the fewest moves to
// each one. Solvable is the test of the chapter: the parity of the permutation and the parity of the distance of the
// blank from its home corner must agree. The text quotes the parts between a line "// region <name>" and the line
// "// endregion".
package puzzle

// Position is a board of the 8-puzzle, row by row, with 0 for the blank.
type Position [9]int8

// Solved is the position with the tiles 1 to 8 in order and the blank in the bottom right corner.
var Solved = Position{1, 2, 3, 4, 5, 6, 7, 8, 0}

// Moves returns the positions that one move reaches: a tile next to the blank slides into it.
func Moves(p Position) []Position {
	b := 0
	for p[b] != 0 {
		b++
	}
	r, c := b/3, b%3
	var out []Position
	for _, d := range [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}} {
		r2, c2 := r+d[0], c+d[1]
		if r2 < 0 || r2 > 2 || c2 < 0 || c2 > 2 {
			continue
		}
		q := p
		j := 3*r2 + c2
		q[b], q[j] = q[j], q[b]
		out = append(out, q)
	}
	return out
}

// BFS returns every position that can be reached from start, each with the fewest moves that reach it.
func BFS(start Position) map[Position]int {
	// region bfs
	dist := map[Position]int{start: 0}
	queue := []Position{start}
	for len(queue) > 0 {
		p := queue[0]
		queue = queue[1:]
		for _, q := range Moves(p) {
			if _, seen := dist[q]; !seen {
				dist[q] = dist[p] + 1 // q is new: one move further than p
				queue = append(queue, q)
			}
		}
	}
	return dist
	// endregion
}

// Inversions counts the pairs of entries that stand in the wrong order, with the blank read as the number 9.
func Inversions(p Position) int {
	n := 0
	for i := 0; i < 9; i++ {
		for j := i + 1; j < 9; j++ {
			if value(p[i]) > value(p[j]) {
				n++
			}
		}
	}
	return n
}

func value(t int8) int8 {
	if t == 0 {
		return 9
	}
	return t
}

// Solvable reports whether p can be moved to Solved: the number of inversions and the distance of the blank from
// the bottom right corner must have the same parity.
func Solvable(p Position) bool {
	// region parity
	b := 0
	for p[b] != 0 {
		b++
	}
	distance := (2 - b/3) + (2 - b%3) // moves of the blank to its home corner
	return (Inversions(p)+distance)%2 == 0
	// endregion
}
