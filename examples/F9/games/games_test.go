package games

import (
	"slices"
	"testing"
)

// remainders lists the r such that player I wins the game Ones(n, m, r).
func remainders(n, m int) []int {
	var list []int
	for r := 0; r < m; r++ {
		if OnesWinner(n, m, r) == I {
			list = append(list, r)
		}
	}
	return list
}

// TestOpeningTable checks the table of the worked example: the winning remainders of player I modulo 3.
func TestOpeningTable(t *testing.T) {
	want := [][]int{1: {0, 1}, 2: nil, 3: {1, 2}, 4: nil, 5: {0, 2}, 6: nil, 7: {0, 1}, 8: nil}
	for n := 1; n <= 8; n++ {
		if got := remainders(n, 3); !slices.Equal(got, want[n]) {
			t.Errorf("n=%d: I wins for %v, the table says %v", n, got, want[n])
		}
		for r := 0; r < 3; r++ {
			if Ones(n, 3, r).Winner(nil) != OnesWinner(n, 3, r) {
				t.Errorf("n=%d r=%d: the two programs differ", n, r)
			}
		}
	}
}

// TestStrategies checks that the strategy of the least good move wins against each play of the other player.
func TestStrategies(t *testing.T) {
	for m := 1; m <= 5; m++ {
		for n := 0; n <= 8; n++ {
			for r := 0; r < m; r++ {
				g := Ones(n, m, r)
				if !g.Beats(g.Least, g.Winner(nil)) {
					t.Errorf("n=%d m=%d r=%d: the strategy loses a play", n, m, r)
				}
			}
		}
	}
}

// TestOpposite checks the strategies that the text gives for the games with five, four and six moves, remainder 0
// modulo 3.
func TestOpposite(t *testing.T) {
	if !Ones(5, 3, 0).Beats(Opposite(1), I) {
		t.Error("five moves: first 1, then the opposite bit does not win for I")
	}
	if Ones(5, 3, 0).Beats(Opposite(0), I) {
		t.Error("five moves: first 0, then the opposite bit wins for I")
	}
	if !Ones(4, 3, 0).Beats(Opposite(0), II) {
		t.Error("four moves: the opposite bit does not win for II")
	}
	if Ones(6, 3, 0).Beats(Opposite(0), II) {
		t.Error("six moves: the opposite bit wins for II")
	}
	six := func(p []int) int {
		if len(p) == 5 {
			return p[4]
		}
		return 1 - p[len(p)-1]
	}
	if !Ones(6, 3, 0).Beats(six, II) {
		t.Error("six moves: the opposite bit, and at the end the same bit, does not win for II")
	}
}

// TestRule compares the proven rule with the table for each remainder, and it checks the printed table of the
// exercise: the lengths n <= 20 for which player I wins with the remainder 0.
func TestRule(t *testing.T) {
	want := [][]int{
		1: {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20},
		2: {1, 3, 5, 7, 9, 11, 13, 15, 17, 19},
		3: {1, 5, 7, 11, 13, 17, 19},
		4: {1, 7, 9, 15, 17},
		5: {1, 9, 11, 19},
		6: {1, 11, 13},
		7: {1, 13, 15},
		8: {1, 15, 17},
	}
	for m := 1; m <= 8; m++ {
		var got []int
		for n := 1; n <= 20; n++ {
			if OnesWinner(n, m, 0) == I {
				got = append(got, n)
			}
			for r := 0; r < m && m > 1; r++ {
				if OnesWinner(n, m, r) != Rule(n, m, r) {
					t.Errorf("n=%d m=%d r=%d: the rule is wrong", n, m, r)
				}
			}
		}
		if !slices.Equal(got, want[m]) {
			t.Errorf("m=%d: I wins for n in %v, the table says %v", m, got, want[m])
		}
	}
}

// TestCounts checks the numbers of positions and of strategies that the text gives for the game with five moves.
func TestCounts(t *testing.T) {
	positions, winning := 0, 0
	g := Ones(5, 3, 0)
	var walk func(p []int)
	walk = func(p []int) {
		positions++
		if g.Winner(p) == I {
			winning++
		}
		if len(p) < g.N {
			walk(append(p, 0))
			walk(append(p, 1))
		}
	}
	walk(nil)
	if positions != 63 || winning != 30 {
		t.Errorf("positions: %d, won by I: %d", positions, winning)
	}
}
