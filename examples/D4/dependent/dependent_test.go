package dependent

import (
	"math"
	"math/rand/v2"
	"testing"
)

func part(from, n int) []int {
	p := make([]int, n)
	for i := range p {
		p[i] = from + i
	}
	return p
}

func TestSubsets(t *testing.T) {
	count := 0
	var prev []int
	Subsets(6, 3, func(pos []int) bool {
		count++
		for i := 1; i < len(pos); i++ {
			if pos[i-1] >= pos[i] {
				t.Fatalf("subset %v is not increasing", pos)
			}
		}
		if prev != nil && !less(prev, pos) {
			t.Fatalf("subset %v does not come after %v", pos, prev)
		}
		prev = append(prev[:0], pos...)
		return true
	})
	if count != 20 {
		t.Fatalf("C(6, 3) = %d subsets, want 20", count)
	}
}

// less reports whether p comes before q in lexicographic order. Since the subsets come in strictly increasing
// order, they are distinct.
func less(p, q []int) bool {
	for i := range p {
		if p[i] != q[i] {
			return p[i] < q[i]
		}
	}
	return false
}

func TestChooseRich(t *testing.T) {
	// A bipartite graph with 100 vertices on each side and p = 1/2 (seed 1). Two vertices of X have about 25
	// common neighbors, so with m = 25 many pairs are bad and the deletion step has work to do.
	g := RandomBipartite(100, 0.5, rand.New(rand.NewPCG(1, 2)))
	const r, m = 2, 25
	deleted := 0
	for seed := uint64(1); seed <= 10; seed++ {
		tset, a, u := Choose(g, part(100, 100), 3, r, m, rand.New(rand.NewPCG(seed, 2)))
		// A is the common neighborhood of T, checked edge by edge.
		inA := make(map[int]bool)
		for _, v := range a {
			inA[v] = true
		}
		for v := 0; v < g.N; v++ {
			all := true
			for _, w := range tset {
				all = all && g.HasEdge(v, w)
			}
			if all != inA[v] {
				t.Fatalf("seed %d: vertex %d is wrongly in or out of A", seed, v)
			}
		}
		for _, v := range u {
			if !inA[v] {
				t.Fatalf("seed %d: %d is in U but not in A", seed, v)
			}
		}
		if !Rich(g, u, r, m) {
			t.Fatalf("seed %d: some pair of U has fewer than %d common neighbors", seed, m)
		}
		if bad := BadSets(g, a, r, m); len(a)-len(u) > bad {
			t.Fatalf("seed %d: removed %d vertices for %d bad pairs", seed, len(a)-len(u), bad)
		}
		deleted += len(a) - len(u)
	}
	if deleted == 0 {
		t.Fatalf("no seed removed a vertex, so the deletion step was not tested")
	}
}

func TestChooseAgainstLemma(t *testing.T) {
	// A bipartite graph with 100 vertices on each side and p = 0.7 (seed 1), with t = 3, r = 2 and m = 10.
	// The lemma bounds the mean of |A| - Z, and |U| >= |A| - Z. The test checks this bound on these seeds:
	// the mean of |U| over 40 seeds must reach it.
	g := RandomBipartite(100, 0.7, rand.New(rand.NewPCG(1, 2)))
	bound := BipartiteBound(100, g.Edges(), 2, 10, 3)
	if bound < 20 {
		t.Fatalf("the bound %.2f is too small for a useful test", bound)
	}
	sum := 0
	for seed := uint64(1); seed <= 40; seed++ {
		_, _, u := Choose(g, part(100, 100), 3, 2, 10, rand.New(rand.NewPCG(seed, 2)))
		if !Rich(g, u, 2, 10) {
			t.Fatalf("seed %d: U is not rich", seed)
		}
		sum += len(u)
	}
	if mean := float64(sum) / 40; mean < bound {
		t.Fatalf("mean |U| = %.2f is below the bound %.2f", mean, bound)
	}
}

// richSet returns the set U of Choose on G(60, 0.7) (seed 3), with T drawn from all vertices (seed 1).
func richSet(t *testing.T, tt, r, m int) (*Graph, []int) {
	g := Random(60, 0.7, rand.New(rand.NewPCG(3, 2)))
	_, _, u := Choose(g, part(0, 60), tt, r, m, rand.New(rand.NewPCG(1, 2)))
	if !Rich(g, u, r, m) {
		t.Fatalf("some %d-set of U has fewer than %d common neighbors", r, m)
	}
	return g, u
}

func TestEmbedK33(t *testing.T) {
	// K_{3,3} has a = b = 3, and each vertex of B has 3 neighbors, so r = 3 and m = a + b = 6.
	g, u := richSet(t, 2, 3, 6)
	a, hb := CompleteBipartite(3, 3)
	f, ok := Embed(g, u, a, hb)
	if !ok || !IsEmbedding(g, a, hb, f) {
		t.Fatalf("K_{3,3} does not embed in U of size %d", len(u))
	}
}

func TestEmbedCube(t *testing.T) {
	// Q_3 has parts of 4 vertices, and each vertex of B has 3 neighbors, so r = 3 and m = 8.
	g, u := richSet(t, 3, 3, 8)
	a, hb, _ := CubeParts(3)
	f, ok := Embed(g, u, a, hb)
	if !ok || !IsEmbedding(g, a, hb, f) {
		t.Fatalf("Q_3 does not embed in U of size %d", len(u))
	}
}

func TestEmbedSubdivision(t *testing.T) {
	// The 1-subdivision of K_5 has 5 branch vertices and 10 vertices of degree 2, so r = 2 and m = 15.
	g, u := richSet(t, 2, 2, 15)
	a, hb := Subdivision(5)
	f, ok := Embed(g, u, a, hb)
	if !ok || !IsEmbedding(g, a, hb, f) {
		t.Fatalf("the 1-subdivision of K_5 does not embed in U of size %d", len(u))
	}
}

func TestEmbedFails(t *testing.T) {
	// In the path 0-1-2-3, the vertices 0 and 2 have the one common neighbor 1, so K_{2,2} does not embed
	// with A sent to {0, 2}, and Embed must say so.
	g := NewGraph(4)
	g.AddEdge(0, 1)
	g.AddEdge(1, 2)
	g.AddEdge(2, 3)
	a, hb := CompleteBipartite(2, 2)
	if _, ok := Embed(g, []int{0, 2}, a, hb); ok {
		t.Fatalf("Embed reports a K_{2,2} in a path")
	}
}

func TestLemmaBound(t *testing.T) {
	cases := []struct {
		n       int
		d       float64
		r, m, t int
		want    float64
	}{
		{1000, 300, 2, 10, 2, 40.05},
		{1000, 300, 2, 10, 3, 26.5005},
		{1000, 300, 2, 20, 3, 23.004},
		{1000000, 100000, 3, 100, 4, 83.33338333333},
	}
	for _, c := range cases {
		if got := LemmaBound(c.n, c.d, c.r, c.m, c.t); math.Abs(got-c.want) > 1e-6*math.Max(1, math.Abs(c.want)) {
			t.Fatalf("LemmaBound(%d, %v, %d, %d, %d) = %v, want %v", c.n, c.d, c.r, c.m, c.t, got, c.want)
		}
	}
}

func TestHypercube(t *testing.T) {
	q := Hypercube(4)
	if q.N != 16 || q.Edges() != 32 {
		t.Fatalf("Q_4 has %d vertices and %d edges, want 16 and 32", q.N, q.Edges())
	}
	for v := 0; v < q.N; v++ {
		if len(q.Neighbors(v)) != 4 {
			t.Fatalf("vertex %d of Q_4 has degree %d", v, len(q.Neighbors(v)))
		}
	}
	a, hb, word := CubeParts(4)
	if a != 8 || len(hb) != 8 {
		t.Fatalf("Q_4 has parts %d and %d, want 8 and 8", a, len(hb))
	}
	if !IsEmbedding(q, a, hb, word) {
		t.Fatalf("the parts of CubeParts(4) do not give Q_4")
	}
}
