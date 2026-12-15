package dfs

import (
	"math/rand"
	"testing"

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

// components counts the components of g without the edge skip, by repeated merging of labels.
func components(g *graphs.Graph, skip [2]int) int {
	n := g.N()
	label := make([]int, n)
	for v := range label {
		label[v] = v
	}
	for changed := true; changed; {
		changed = false
		for _, e := range g.Edges() {
			if e == skip {
				continue
			}
			a, b := label[e[0]], label[e[1]]
			if a != b {
				for v := range label {
					if label[v] == b {
						label[v] = a
					}
				}
				changed = true
			}
		}
	}
	seen := map[int]bool{}
	for _, l := range label {
		seen[l] = true
	}
	return len(seen)
}

func ancestor(parent []int, a, v int) bool {
	for ; v != -1; v = parent[v] {
		if v == a {
			return true
		}
	}
	return false
}

func TestSearchTree(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 500; trial++ {
		n := 1 + r.Intn(15)
		g := random(r, n, r.Float64()*0.5)
		order, parent := Search(g, 0)
		in := map[int]bool{}
		for _, v := range order {
			in[v] = true
			if v != 0 && !g.HasEdge(v, parent[v]) {
				t.Fatalf("tree edge %d %d is not an edge", v, parent[v])
			}
		}
		for _, e := range g.Edges() {
			u, v := e[0], e[1]
			if in[u] && !ancestor(parent, u, v) && !ancestor(parent, v, u) {
				t.Fatalf("edge %v joins two vertices of which neither is above the other", e)
			}
		}
	}
}

func TestBridges(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 500; trial++ {
		n := 1 + r.Intn(14)
		g := random(r, n, r.Float64()*0.4)
		c := components(g, [2]int{-1, -1})
		var want [][2]int
		for _, e := range g.Edges() {
			if components(g, e) > c {
				want = append(want, e)
			}
		}
		got := Bridges(g)
		if len(got) != len(want) {
			t.Fatalf("bridges %v, want %v", got, want)
		}
		for i := range got {
			if got[i] != want[i] {
				t.Fatalf("bridges %v, want %v", got, want)
			}
		}
	}
	if b := Bridges(graphs.Path(5)); len(b) != 4 {
		t.Fatalf("P_5 has 4 bridges, got %v", b)
	}
	if b := Bridges(graphs.Cycle(5)); len(b) != 0 {
		t.Fatalf("C_5 has no bridge, got %v", b)
	}
}
