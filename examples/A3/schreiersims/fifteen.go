package schreiersims

import (
	"strings"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// Fifteen returns the permutation of the 16 cells of the 4 by 4 board of
// the fifteen puzzle that a walk of the blank makes. The cells are numbered
// 0 to 15 row by row, the blank starts in the cell start, and each letter
// U, D, L or R of moves slides the blank one cell up, down, left or right.
// The piece that starts in cell x ends in cell p[x].
func Fifteen(start int, moves string) perm.Perm {
	at := perm.Identity(16) // at[x] is the cell of the piece that started in x
	where := perm.Identity(16)
	blank := start
	step := map[rune][2]int{'U': {-1, 0}, 'D': {1, 0}, 'L': {0, -1}, 'R': {0, 1}}
	for _, m := range strings.ToUpper(moves) {
		d, ok := step[m]
		if !ok {
			panic("schreiersims: a move is one of U, D, L, R")
		}
		r, c := blank/4+d[0], blank%4+d[1]
		if r < 0 || r > 3 || c < 0 || c > 3 {
			panic("schreiersims: the blank leaves the board")
		}
		next := 4*r + c
		// the tile in next slides into the blank, which moves to next
		tile, gap := where[next], where[blank]
		at[tile], at[gap] = blank, next
		where[blank], where[next] = tile, gap
		blank = next
	}
	return at
}
