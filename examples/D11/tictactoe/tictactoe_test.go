package tictactoe

import "testing"

// TestDraw searches every position that a play from the empty board can reach and checks that the value of the
// game is a draw.
func TestDraw(t *testing.T) {
	s := NewSolver()
	if v := s.Value(Board{}, 1); v != 0 {
		t.Fatalf("value of the empty board = %d, want 0", v)
	}
	// The reachable positions: a play stops at a full line, so no position has two winners.
	if n := s.Positions(); n != 5478 {
		t.Errorf("positions met = %d, want 5478", n)
	}
}

// TestThreat checks two small positions where the player to move completes a line at once.
func TestThreat(t *testing.T) {
	s := NewSolver()
	// X X .
	// O O .
	// . . .
	if v := s.Value(Board{1, 1, 0, 2, 2, 0, 0, 0, 0}, 1); v != 1 {
		t.Errorf("X to move with two in a row: value %d, want 1", v)
	}
	// X X .
	// O O .
	// X . .
	if v := s.Value(Board{1, 1, 0, 2, 2, 0, 1, 0, 0}, 2); v != -1 {
		t.Errorf("O to move with two in a row: value %d, want -1", v)
	}
}

// TestFirstMoves checks that every first move of X leads to a draw or a loss for X, and that the best of them is a
// draw.
func TestFirstMoves(t *testing.T) {
	s := NewSolver()
	best := -1
	for i := 0; i < 9; i++ {
		var b Board
		b[i] = 1
		if v := s.Value(b, 2); v > best {
			best = v
		}
	}
	if best != 0 {
		t.Errorf("best first move has value %d, want 0", best)
	}
}
