package edgecolor

import (
	"math/rand"
	"testing"

	d1col "github.com/tamnd/math3-handbook/examples/D1/coloring"
	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

func random(r *rand.Rand, n int, p float64) *graphs.Graph {
	g := graphs.New(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if r.Float64() < p {
				_ = g.AddEdge(u, v)
			}
		}
	}
	return g
}

func randomBipartite(r *rand.Rand, a, b int, p float64) *graphs.Graph {
	g := graphs.New(a + b)
	for u := 0; u < a; u++ {
		for v := a; v < a+b; v++ {
			if r.Float64() < p {
				_ = g.AddEdge(u, v)
			}
		}
	}
	return g
}

func TestMisraGriesRandom(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 60; trial++ {
		n := 2 + r.Intn(199)
		g := random(r, n, r.Float64()*0.5)
		c := MisraGries(g)
		if !Proper(g, c, MaxDegree(g)+1) {
			t.Fatalf("trial %d: n = %d, not a proper coloring with Δ + 1 colors", trial, n)
		}
	}
	for _, g := range []*graphs.Graph{graphs.Petersen(), graphs.Complete(9), graphs.Complete(10), graphs.Hypercube(5)} {
		if !Proper(g, MisraGries(g), MaxDegree(g)+1) {
			t.Fatalf("%v: not proper", g)
		}
	}
}

func TestBipartite(t *testing.T) {
	r := rand.New(rand.NewSource(16))
	for trial := 0; trial < 200; trial++ {
		g := randomBipartite(r, 1+r.Intn(60), 1+r.Intn(60), r.Float64())
		if !Proper(g, Bipartite(g), MaxDegree(g)) {
			t.Fatalf("trial %d: not a proper coloring with Δ colors", trial)
		}
	}
	g := graphs.CompleteBipartite(3, 3)
	if !Proper(g, Bipartite(g), 3) {
		t.Fatal("K33")
	}
}

func TestChromaticIndex(t *testing.T) {
	cases := []struct {
		name string
		g    *graphs.Graph
		want int
	}{
		{"Petersen", graphs.Petersen(), 4},
		{"K4", graphs.Complete(4), 3},
		{"K5", graphs.Complete(5), 5},
		{"C5", graphs.Cycle(5), 3},
		{"C6", graphs.Cycle(6), 2},
		{"K33", graphs.CompleteBipartite(3, 3), 3},
		{"Q3", graphs.Hypercube(3), 3},
		{"C4 with a chord", d1col.FromEdges(4, [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}, {0, 2}}), 3},
		{"K5 minus an edge", d1col.FromEdges(5, [][2]int{{0, 1}, {0, 2}, {0, 3}, {0, 4}, {1, 2}, {1, 3}, {1, 4}, {2, 3}, {2, 4}}), 5},
		{"K4 with a subdivided edge", d1col.FromEdges(5, [][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 4}, {4, 3}}), 4},
	}
	for _, tc := range cases {
		if got := ChromaticIndex(tc.g); got != tc.want {
			t.Errorf("%s: χ' = %d, want %d", tc.name, got, tc.want)
		}
	}
}

func TestLineGraph(t *testing.T) {
	l := LineGraph(graphs.Petersen())
	if l.N() != 15 || l.M() != 30 {
		t.Fatalf("L(Petersen) has %d vertices and %d edges", l.N(), l.M())
	}
	for v := 0; v < l.N(); v++ {
		if l.Degree(v) != 4 {
			t.Fatalf("L(Petersen) is not 4-regular")
		}
	}
	// χ'(G) = χ(L(G)) on small graphs.
	r := rand.New(rand.NewSource(26))
	for trial := 0; trial < 40; trial++ {
		g := random(r, 3+r.Intn(5), 0.5)
		if g.M() == 0 {
			continue
		}
		if a, b := ChromaticIndex(g), d1col.ChromaticNumber(LineGraph(g)); a != b {
			t.Fatalf("trial %d: χ' = %d but χ(L) = %d", trial, a, b)
		}
	}
	k4 := LineGraph(graphs.Complete(4)) // the octahedron
	if k4.N() != 6 || k4.M() != 12 {
		t.Fatalf("L(K4) has %d vertices and %d edges", k4.N(), k4.M())
	}
}
