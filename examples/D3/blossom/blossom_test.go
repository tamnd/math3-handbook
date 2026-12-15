package blossom

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
	"github.com/tamnd/math3-handbook/examples/D1/matching"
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

// bruteNu is the largest size of a matching of g inside the vertex set mask, by trying both choices for the
// lowest vertex.
func bruteNu(g *graphs.Graph, mask uint, memo map[uint]int) int {
	if mask == 0 {
		return 0
	}
	if x, ok := memo[mask]; ok {
		return x
	}
	v := 0
	for mask&(1<<v) == 0 {
		v++
	}
	best := bruteNu(g, mask&^(1<<v), memo)
	for _, w := range g.Neighbors(v) {
		if mask&(1<<w) != 0 {
			best = max(best, 1+bruteNu(g, mask&^(1<<v|1<<w), memo))
		}
	}
	memo[mask] = best
	return best
}

// checkMatching fails unless mate is a matching of g of the given size.
func checkMatching(t *testing.T, g *graphs.Graph, mate []int, size int) {
	t.Helper()
	count := 0
	for v, w := range mate {
		if w == -1 {
			continue
		}
		if mate[w] != v || !g.HasEdge(v, w) {
			t.Fatalf("%v: mate is not a matching: %v", g, mate)
		}
		count++
	}
	if count != 2*size {
		t.Fatalf("%v: size %d, but %d matched vertices", g, size, count)
	}
}

func components(g *graphs.Graph, in []bool) [][]int {
	seen := make([]bool, g.N())
	var out [][]int
	for v := range in {
		if !in[v] || seen[v] {
			continue
		}
		comp, stack := []int{}, []int{v}
		seen[v] = true
		for len(stack) > 0 {
			u := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			comp = append(comp, u)
			for _, w := range g.Neighbors(u) {
				if in[w] && !seen[w] {
					seen[w] = true
					stack = append(stack, w)
				}
			}
		}
		out = append(out, comp)
	}
	return out
}

func maskOf(vs []int) uint {
	var m uint
	for _, v := range vs {
		m |= 1 << v
	}
	return m
}

// TestMaxAndGallaiEdmonds compares Max with the brute force on random graphs with at most 12 vertices, and checks
// every claim of the Gallai-Edmonds theorem on the sets that GallaiEdmonds returns.
func TestMaxAndGallaiEdmonds(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 3000; trial++ {
		n := 1 + r.Intn(12)
		g := random(r, n, 0.1+0.5*r.Float64())
		memo := map[uint]int{}
		all := uint(1)<<n - 1
		nu := bruteNu(g, all, memo)
		mate, size := Max(g)
		checkMatching(t, g, mate, size)
		if size != nu {
			t.Fatalf("%v: Max finds %d, brute force %d", g, size, nu)
		}
		d, a, c := GallaiEdmonds(g, mate)
		// D is the set of the vertices that some maximum matching misses.
		inD := make([]bool, n)
		for _, v := range d {
			inD[v] = true
		}
		for v := 0; v < n; v++ {
			if (bruteNu(g, all&^(1<<v), memo) == nu) != inD[v] {
				t.Fatalf("%v: D = %v is wrong at %d", g, d, v)
			}
		}
		// A is the set of the neighbours of D outside D, and C is the rest.
		for _, v := range a {
			if inD[v] {
				t.Fatalf("%v: A meets D", g)
			}
			ok := false
			for _, w := range g.Neighbors(v) {
				ok = ok || inD[w]
			}
			if !ok {
				t.Fatalf("%v: %d in A has no neighbour in D", g, v)
			}
		}
		for _, v := range c {
			for _, w := range g.Neighbors(v) {
				if inD[w] {
					t.Fatalf("%v: %d in C has a neighbour in D", g, v)
				}
			}
		}
		// The components of D are factor-critical, C has a perfect matching, and the barrier A attains the
		// Tutte-Berge formula.
		comps := components(g, inD)
		for _, comp := range comps {
			m := maskOf(comp)
			for _, v := range comp {
				if 2*bruteNu(g, m&^(1<<v), memo) != len(comp)-1 {
					t.Fatalf("%v: the component %v of D is not factor-critical", g, comp)
				}
			}
		}
		if 2*bruteNu(g, maskOf(c), memo) != len(c) {
			t.Fatalf("%v: C = %v has no perfect matching", g, c)
		}
		if n-2*nu != Odd(g, a)-len(a) || Odd(g, a) != len(comps) {
			t.Fatalf("%v: A = %v is not a barrier", g, a)
		}
		// The matching matches each vertex of A into its own component of D.
		compOf := make([]int, n)
		for i, comp := range comps {
			for _, v := range comp {
				compOf[v] = i
			}
		}
		used := map[int]bool{}
		for _, v := range a {
			w := mate[v]
			if w == -1 || !inD[w] || used[compOf[w]] {
				t.Fatalf("%v: %d in A is not matched into its own component of D", g, v)
			}
			used[compOf[w]] = true
		}
	}
}

// TestBipartite compares Max with the bipartite algorithm of D1 on random bipartite graphs.
func TestBipartite(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 500; trial++ {
		L, R := 1+r.Intn(15), 1+r.Intn(15)
		g := graphs.New(L + R)
		h := matching.Graph{L: L, R: R, Adj: make([][]int, L)}
		for u := 0; u < L; u++ {
			for v := 0; v < R; v++ {
				if r.Float64() < 0.2 {
					_ = g.AddEdge(u, L+v)
					h.Adj[u] = append(h.Adj[u], v)
				}
			}
		}
		_, _, want := matching.Max(h)
		if _, got := Max(g); got != want {
			t.Fatalf("%v: Max finds %d, D1 finds %d", g, got, want)
		}
	}
}

// TestNamed checks the graphs of the text.
func TestNamed(t *testing.T) {
	five := graphs.Cycle(5)
	if _, size := Max(five); size != 2 {
		t.Fatalf("C5: %d", size)
	}
	p := graphs.Petersen()
	if _, size := Max(p); size != 5 {
		t.Fatalf("Petersen: %d", size)
	}
	// The graph of pit:match-odd-cycles of D1: a 5-cycle with one more vertex at a has a perfect matching.
	g := graphs.Cycle(5)
	h := graphs.New(6)
	for _, e := range g.Edges() {
		_ = h.AddEdge(e[0], e[1])
	}
	_ = h.AddEdge(2, 5)
	if _, size := Max(h); size != 3 {
		t.Fatalf("C5 with a pendant vertex: %d", size)
	}
}
