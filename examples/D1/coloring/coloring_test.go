package coloring

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

func maxDeg(g *graphs.Graph) int {
	d := 0
	for v := range g.N() {
		d = max(d, g.Degree(v))
	}
	return d
}

func identity(n int) []int {
	o := make([]int, n)
	for i := range o {
		o[i] = i
	}
	return o
}

func TestGreedyBound(t *testing.T) {
	for _, g := range []*graphs.Graph{graphs.Complete(6), graphs.Cycle(7), graphs.Cycle(8), Wheel(5), Wheel(6), graphs.Petersen(), Crown(5)} {
		for _, order := range [][]int{identity(g.N()), WelshPowell(g)} {
			c := Greedy(g, order)
			if !Proper(g, c) {
				t.Fatalf("greedy coloring not proper: %v", c)
			}
			if Colors(c) > maxDeg(g)+1 {
				t.Fatalf("greedy used %d colors, max degree %d", Colors(c), maxDeg(g))
			}
		}
	}
}

func TestChromaticNumbers(t *testing.T) {
	cases := []struct {
		name string
		g    *graphs.Graph
		chi  int
	}{
		{"K5", graphs.Complete(5), 5}, {"C7", graphs.Cycle(7), 3}, {"C8", graphs.Cycle(8), 2}, {"W5", Wheel(5), 4},
		{"W6", Wheel(6), 3}, {"Petersen", graphs.Petersen(), 3}, {"Crown5", Crown(5), 2},
		{"Grotzsch", Mycielski(graphs.Cycle(5)), 4},
	}
	for _, tc := range cases {
		if got := ChromaticNumber(tc.g); got != tc.chi {
			t.Errorf("%s: chromatic number %d, want %d", tc.name, got, tc.chi)
		}
	}
}

func TestCrownOrders(t *testing.T) {
	m := 5
	g := Crown(m)
	var bad []int
	for i := 0; i < m; i++ {
		bad = append(bad, i, m+i)
	}
	if k := Colors(Greedy(g, bad)); k != m {
		t.Fatalf("crown in the bad order: %d colors, want %d", k, m)
	}
	if k := Colors(Greedy(g, identity(2*m))); k != 2 {
		t.Fatalf("crown in the order a then b: %d colors, want 2", k)
	}
}

func TestTwoColor(t *testing.T) {
	if _, ok := TwoColor(graphs.Cycle(9)); ok {
		t.Fatal("C9 has an odd cycle")
	}
	c, ok := TwoColor(graphs.Cycle(10))
	if !ok || !Proper(graphs.Cycle(10), c) {
		t.Fatal("C10 is bipartite")
	}
	if _, ok := TwoColor(Crown(4)); !ok {
		t.Fatal("the crown graph is bipartite")
	}
}

func TestMycielskiTriangleFree(t *testing.T) {
	g := Mycielski(graphs.Cycle(5))
	for u := range g.N() {
		for _, v := range g.Neighbors(u) {
			for _, w := range g.Neighbors(v) {
				for _, x := range g.Neighbors(w) {
					if x == u {
						t.Fatalf("triangle %d %d %d", u, v, w)
					}
				}
			}
		}
	}
}

func TestRandomOrders(t *testing.T) {
	if k := BestOfRandomOrders(graphs.Petersen(), 200, 1); k != 3 {
		t.Fatalf("Petersen: best of random orders %d, want 3", k)
	}
	if k := BestOfRandomOrders(Crown(6), 50, 2); k != 2 {
		t.Fatalf("crown: best %d, want 2", k)
	}
}

func TestRoundRobin(t *testing.T) {
	for n := 2; n <= 12; n += 2 {
		col := RoundRobin(n)
		for v := 0; v < n; v++ {
			seen := map[int]bool{}
			for u := 0; u < n; u++ {
				if u == v {
					continue
				}
				x := col[v][u]
				if x < 0 || x >= n-1 || seen[x] {
					t.Fatalf("n=%d: vertex %d has color %d twice or out of range", n, v, x)
				}
				seen[x] = true
			}
		}
	}
}
