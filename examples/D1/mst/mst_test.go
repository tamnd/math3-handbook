package mst

import (
	"math"
	"math/rand"
	"testing"
)

// randomGraph returns a random graph on n vertices with integer weights, so that sums are exact.
func randomGraph(r *rand.Rand, n int, p float64) []Edge {
	var edges []Edge
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if r.Float64() < p {
				edges = append(edges, Edge{u, v, float64(1 + r.Intn(20))})
			}
		}
	}
	return edges
}

func components(n int, edges []Edge) int {
	uf := NewUnionFind(n)
	c := n
	for _, e := range edges {
		if uf.Union(e.U, e.V) {
			c--
		}
	}
	return c
}

// brute returns the smallest weight of a spanning tree, by trying all sets of n-1 edges.
func brute(n int, edges []Edge) float64 {
	best := math.Inf(1)
	m := len(edges)
	for mask := 0; mask < 1<<m; mask++ {
		var s []Edge
		w := 0.0
		for i := 0; i < m; i++ {
			if mask>>i&1 == 1 {
				s = append(s, edges[i])
				w += edges[i].W
			}
		}
		if len(s) == n-1 && components(n, s) == 1 && w < best {
			best = w
		}
	}
	return best
}

func TestSmallBrute(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		n := 2 + r.Intn(5)
		edges := randomGraph(r, n, 0.7)
		if len(edges) > 12 || components(n, edges) != 1 {
			continue
		}
		want := brute(n, edges)
		tk, wk := Kruskal(n, edges)
		tp, wp := Prim(n, edges)
		if wk != want || wp != want || len(tk) != n-1 || len(tp) != n-1 {
			t.Fatalf("n=%d %v: brute %v, Kruskal %v %v, Prim %v %v", n, edges, want, wk, tk, wp, tp)
		}
		if components(n, tk) != 1 || components(n, tp) != 1 {
			t.Fatalf("not spanning")
		}
	}
}

func TestLarge(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 50; trial++ {
		n := 50 + r.Intn(200)
		edges := randomGraph(r, n, 0.1)
		if components(n, edges) != 1 {
			continue
		}
		_, wk := Kruskal(n, edges)
		_, wp := Prim(n, edges)
		if wk != wp {
			t.Fatalf("Kruskal %v, Prim %v", wk, wp)
		}
	}
}

func TestForest(t *testing.T) {
	edges := []Edge{{0, 1, 3}, {2, 3, 1}, {3, 4, 2}, {2, 4, 5}}
	tree, w := Kruskal(6, edges)
	if len(tree) != 3 || w != 6 {
		t.Fatalf("%v %v", tree, w)
	}
}

func TestUnionFind(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	n := 100
	uf := NewUnionFind(n)
	label := make([]int, n)
	for x := range label {
		label[x] = x
	}
	for step := 0; step < 300; step++ {
		x, y := r.Intn(n), r.Intn(n)
		diff := label[x] != label[y]
		if uf.Union(x, y) != diff {
			t.Fatal("Union")
		}
		if diff {
			old := label[y]
			for z := range label {
				if label[z] == old {
					label[z] = label[x]
				}
			}
		}
		for i := 0; i < 20; i++ {
			a, b := r.Intn(n), r.Intn(n)
			if (uf.Find(a) == uf.Find(b)) != (label[a] == label[b]) {
				t.Fatal("Find")
			}
		}
	}
}
