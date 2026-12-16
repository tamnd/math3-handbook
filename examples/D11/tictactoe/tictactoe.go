// Package tictactoe holds a program of D11, Chapter 12: it searches all positions of tic-tac-toe on the 3 by 3
// board and finds the value of the game under best play by both players.
package tictactoe

// A Board lists the 9 cells row by row. A cell holds 0 when it is empty, 1 for the first player (X) and 2 for the
// second player (O).
type Board [9]int8

// lines lists the 8 rows, columns and diagonals of the board.
var lines = [8][3]int{
	{0, 1, 2}, {3, 4, 5}, {6, 7, 8},
	{0, 3, 6}, {1, 4, 7}, {2, 5, 8},
	{0, 4, 8}, {2, 4, 6},
}

// Winner returns the player who owns a full line of b, or 0 when there is none.
func Winner(b Board) int8 {
	for _, l := range lines {
		if p := b[l[0]]; p != 0 && b[l[1]] == p && b[l[2]] == p {
			return p
		}
	}
	return 0
}

// A Solver finds the values of positions and remembers each value it has found.
type Solver struct {
	memo map[Board]int
}

// NewSolver returns a Solver with no values found yet.
func NewSolver() *Solver {
	return &Solver{memo: make(map[Board]int)}
}

// Value returns the result of best play from b, with player p to move: +1 when X can force a win, -1 when O can
// force a win, and 0 when each player can force at least a draw. A position with a full line or a full board ends
// the play.
func (s *Solver) Value(b Board, p int8) int {
	if v, ok := s.memo[b]; ok {
		return v
	}
	var v int
	switch w := Winner(b); {
	case w == 1:
		v = 1
	case w == 2:
		v = -1
	default:
		moved := false
		best := 0
		for i := range b {
			if b[i] != 0 {
				continue
			}
			b[i] = p
			r := s.Value(b, 3-p)
			b[i] = 0
			if !moved || (p == 1 && r > best) || (p == 2 && r < best) {
				best = r
			}
			moved = true
		}
		v = best
	}
	s.memo[b] = v
	return v
}

// Positions returns the number of positions that the search has met, the empty board included. The player to move
// is a function of the board, since X moves when the two players own the same number of cells, so the board alone
// is the key of the memo.
func (s *Solver) Positions() int {
	return len(s.memo)
}
