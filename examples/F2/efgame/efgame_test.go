package efgame

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

var orders = &fol.Language{Rels: map[string]int{"<": 2}}

// TestLinearOrdersRank checks Proposition prop:dfn-linear-orders-rank for n ≤ 3 and the sizes 1 to 9, and that its
// bound is sharp: Duplicator wins the game of n rounds on orders of sizes m and k exactly when m = k or both sizes
// are at least 2^n - 1.
func TestLinearOrdersRank(t *testing.T) {
	for n := 0; n <= 3; n++ {
		bound := 1<<n - 1
		for m := 1; m <= 9; m++ {
			for k := 1; k <= 9; k++ {
				want := m == k || m >= bound && k >= bound
				if got := Winner(orders, LinearOrder(m), LinearOrder(k), n) == "Duplicator"; got != want {
					t.Errorf("n = %d, sizes %d and %d: Duplicator wins is %v, want %v", n, m, k, got, want)
				}
			}
		}
	}
}

// TestGameAndSentences checks the easy half of Theorem thm:dfn-ef on small orders: when Duplicator wins n rounds,
// each sentence of quantifier rank at most n has the same truth value in the two orders.
func TestGameAndSentences(t *testing.T) {
	sentences := []string{
		"∃x ∀y (x = y ∨ x < y)",
		"∃x ∃y (x < y ∧ ¬∃z (x < z ∧ z < y))",
		"∃x ∃y ∃z (x < y ∧ y < z)",
		"∀x ∃y (x < y ∨ x = y)",
		"∃x ∃y (x < y ∧ ∃z (x < z ∧ (z < y ∧ ∃w (z < w ∧ w < y))))",
		"∃x (∃y (y < x ∧ ∃z (z < y)) ∧ ∃y (x < y ∧ ∃z (y < z)))",
	}
	for m := 1; m <= 8; m++ {
		for k := 1; k <= 8; k++ {
			A, B := LinearOrder(m), LinearOrder(k)
			for _, s := range sentences {
				f := orders.MustParse(s)
				n := f.QuantifierDepth()
				if Winner(orders, A, B, n) == "Duplicator" && A.True(f) != B.True(f) {
					t.Errorf("sizes %d and %d: Duplicator wins %d rounds, but they disagree on %s", m, k, n, s)
				}
			}
		}
	}
}

// TestNotLinear plays the game on two graphs: a path with 3 vertices and a triangle. Spoiler wins in 2 rounds, by
// two vertices of the path that are not joined, and Duplicator wins 1 round. On the path and the cycle with 4
// vertices Duplicator wins 2 rounds and Spoiler wins 3, by an end of the path.
func TestNotLinear(t *testing.T) {
	graphs := &fol.Language{Rels: map[string]int{"E": 2}}
	path := &fol.Structure{N: 3, Rels: map[string]func([]int) bool{
		"E": func(a []int) bool { return a[0]-a[1] == 1 || a[1]-a[0] == 1 },
	}}
	triangle := &fol.Structure{N: 3, Rels: map[string]func([]int) bool{
		"E": func(a []int) bool { return a[0] != a[1] },
	}}
	if r := Rank(graphs, path, triangle, 3); r != 1 {
		t.Errorf("rank of path and triangle is %d, want 1", r)
	}
	path4 := &fol.Structure{N: 4, Rels: map[string]func([]int) bool{
		"E": func(a []int) bool { return a[0]-a[1] == 1 || a[1]-a[0] == 1 },
	}}
	cycle4 := &fol.Structure{N: 4, Rels: map[string]func([]int) bool{
		"E": func(a []int) bool { d := (a[0] - a[1] + 4) % 4; return d == 1 || d == 3 },
	}}
	if r := Rank(graphs, path4, cycle4, 4); r != 2 {
		t.Errorf("rank of path and cycle with 4 vertices is %d, want 2", r)
	}
}

// TestTable checks the first rows of the table of the compute exercise.
func TestTable(t *testing.T) {
	want := "3 1 1 1 1 1 \n1 3 1 1 1 1 \n1 1 3 2 2 2 \n1 1 2 3 2 2 \n1 1 2 2 3 2 \n1 1 2 2 2 3 \n"
	if got := Table(6, 3); got != want {
		t.Errorf("table:\n%s\nwant:\n%s", got, want)
	}
}
