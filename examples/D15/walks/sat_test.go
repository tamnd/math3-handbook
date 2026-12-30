package walks

import (
	"math/big"
	"testing"
)

// TestSchoeningQ checks 1/q for k = 3, which is (3n + 1)(4/3)^n, and the bases 2(k - 1)/k.
func TestSchoeningQ(t *testing.T) {
	inv := func(n int) *big.Rat {
		return new(big.Rat).Mul(big.NewRat(int64(3*n+1), 1), powRat(big.NewRat(4, 3), n))
	}
	want(t, "1/q for n = 10", inv(10), big.NewRat(32505856, 59049))
	if got := inv(10).FloatString(1); got != "550.5" {
		t.Fatalf("n=10: %s", got)
	}
	if got := inv(20).FloatString(1); got != "19235.5" {
		t.Fatalf("n=20: %s", got)
	}
	for k, b := range map[int]*big.Rat{3: big.NewRat(4, 3), 4: big.NewRat(3, 2), 5: big.NewRat(8, 5)} {
		want(t, "base", SchoeningBase(k), b)
	}
}

// TestExerciseExtra checks the values in the solutions that the other tests do not cover.
func TestExerciseExtra(t *testing.T) {
	// Star: H(a, b) = 2s between two leaves, and H(centre, b) = 2s - 1.
	for s := 2; s <= 9; s++ {
		g := Star(s)
		want(t, "star leaf to leaf", Hitting(g, 1, 2), ri(int64(2*s)))
		want(t, "star centre to leaf", Hitting(g, 0, 2), ri(int64(2*s-1)))
	}
	// The 4 x 4 grid, vertex 4i + j: the four classes of edges and Foster's sum.
	g := Grid(4, 4)
	want(t, "corner edge", Resistance(g, 0, 1), big.NewRat(157, 224))
	want(t, "boundary middle edge", Resistance(g, 1, 2), big.NewRat(75, 112))
	want(t, "boundary to inner edge", Resistance(g, 1, 5), big.NewRat(127, 224))
	want(t, "inner edge", Resistance(g, 5, 6), big.NewRat(61, 112))
	sum := new(big.Rat)
	for _, e := range g.Edges() {
		sum.Add(sum, Resistance(g, e[0], e[1]))
	}
	want(t, "Foster on the grid", sum, ri(15))
	// The 3 x 3 grid with the root 4: R to the root and the mean time 14; the root 0 gives 23.
	g = Grid(3, 3)
	want(t, "corner to centre", Resistance(g, 0, 4), big.NewRat(7, 8))
	want(t, "side to centre", Resistance(g, 1, 4), big.NewRat(7, 12))
	for root, mean := range map[int]int64{4: 14, 0: 23} {
		s := new(big.Rat)
		for x := 0; x < g.N; x++ {
			if x != root {
				s.Add(s, new(big.Rat).Mul(ri(int64(g.Deg(x))), Resistance(g, x, root)))
			}
		}
		want(t, "Wilson mean", s, ri(mean))
	}
	// The lollipop L(6, 3) contains the path 0, ..., 8 and has 10 more edges.
	l := Lollipop(6, 3)
	if l.M() != 18 {
		t.Fatalf("m = %d", l.M())
	}
	for i := 0; i < 8; i++ {
		if !l.HasEdge(i, i+1) {
			t.Fatalf("no edge %d %d", i, i+1)
		}
	}
	want(t, "H(0, 8)", Hitting(l, 0, 8), ri(104))
	want(t, "H(8, 0)", Hitting(l, 8, 0), ri(16))
	want(t, "H(5, 0)", Hitting(l, 5, 0), ri(7))
	want(t, "lollipop commute", Commute(l, 0, 8), ri(120))
	want(t, "path commute", Commute(Path(9), 0, 8), ri(128))
	// The chord graph of the opening: H(0, 2) = 5/2.
	c := Cycle(4)
	c.AddEdge(0, 2)
	want(t, "chord H(0, 2)", Hitting(c, 0, 2), big.NewRat(5, 2))
	// The loop-erasures of the check questions.
	le := LoopErase([]int{0, 1, 2, 1, 0, 3, 4})
	if len(le) != 3 || le[0] != 0 || le[1] != 3 || le[2] != 4 {
		t.Fatalf("LE = %v", le)
	}
	// C_n: an edge has R = (n - 1)/n.
	for n := 3; n <= 9; n++ {
		want(t, "cycle edge", Resistance(Cycle(n), 0, 1), big.NewRat(int64(n-1), int64(n)))
	}
}
