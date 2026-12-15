package factors

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/coloring"
	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

func key(u, v int) [2]int { return [2]int{min(u, v), max(u, v)} }

// TestRoundRobin checks that the rounds of the round robin are perfect matchings of K_n that use each edge once.
func TestRoundRobin(t *testing.T) {
	for n := 2; n <= 20; n += 2 {
		col := coloring.RoundRobin(n)
		for r := 0; r < n-1; r++ {
			deg := make([]int, n)
			for i := 0; i < n; i++ {
				for j := i + 1; j < n; j++ {
					if col[i][j] == r {
						deg[i]++
						deg[j]++
					}
				}
			}
			for v, d := range deg {
				if d != 1 {
					t.Fatalf("n = %d: round %d meets %d %d times", n, r, v, d)
				}
			}
		}
	}
}

// TestWalecki checks that the k cycles are Hamiltonian and use each edge of K_{2k+1} exactly once.
func TestWalecki(t *testing.T) {
	for k := 1; k <= 15; k++ {
		n := 2*k + 1
		used := map[[2]int]int{}
		for _, c := range Walecki(k) {
			seen := make([]bool, n)
			for i, v := range c {
				if seen[v] {
					t.Fatalf("k = %d: cycle %v repeats %d", k, c, v)
				}
				seen[v] = true
				used[key(v, c[(i+1)%n])]++
			}
			if len(c) != n {
				t.Fatalf("k = %d: cycle %v is not Hamiltonian", k, c)
			}
		}
		if len(used) != n*(n-1)/2 {
			t.Fatalf("k = %d: the cycles use %d edges", k, len(used))
		}
		for e, c := range used {
			if c != 1 {
				t.Fatalf("k = %d: edge %v used %d times", k, e, c)
			}
		}
	}
}

// randomRegular returns a random 2k-regular graph on n vertices as a union of k random Hamiltonian cycles, or nil
// when two cycles share an edge.
func randomRegular(r *rand.Rand, n, k int) *graphs.Graph {
	g := graphs.New(n)
	for i := 0; i < k; i++ {
		p := r.Perm(n)
		for j := range p {
			if g.AddEdge(p[j], p[(j+1)%n]) != nil {
				return nil
			}
		}
	}
	return g
}

// TestTwoFactorization checks on random 2k-regular graphs, connected or not, that each 2-factor gives each vertex
// degree 2 and that the k factors use each edge once.
func TestTwoFactorization(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	tried := 0
	for tried < 300 {
		n, k := 5+r.Intn(10), 1+r.Intn(3)
		g := randomRegular(r, n, k)
		if g == nil {
			continue
		}
		if r.Intn(2) == 0 { // add a second component, a copy shifted by n
			h := graphs.New(2 * n)
			for _, e := range g.Edges() {
				_ = h.AddEdge(e[0], e[1])
				_ = h.AddEdge(e[0]+n, e[1]+n)
			}
			g = h
		}
		tried++
		used := map[[2]int]int{}
		fs := TwoFactorization(g)
		if len(fs) != k {
			t.Fatalf("%v: %d factors, want %d", g, len(fs), k)
		}
		for _, f := range fs {
			deg := make([]int, g.N())
			for _, e := range f {
				if !g.HasEdge(e[0], e[1]) {
					t.Fatalf("%v: %v is not an edge", g, e)
				}
				deg[e[0]]++
				deg[e[1]]++
				used[key(e[0], e[1])]++
			}
			for v, d := range deg {
				if d != 2 {
					t.Fatalf("%v: vertex %d has degree %d in %v", g, v, d, f)
				}
			}
		}
		if len(used) != g.M() {
			t.Fatalf("%v: the factors use %d of %d edges", g, len(used), g.M())
		}
	}
}

// hasFactor decides by brute force over all sets of edges whether g has an f-factor.
func hasFactor(g *graphs.Graph, f []int) bool {
	edges := g.Edges()
	for s := 0; s < 1<<len(edges); s++ {
		deg := make([]int, g.N())
		for i, e := range edges {
			if s>>i&1 == 1 {
				deg[e[0]]++
				deg[e[1]]++
			}
		}
		ok := true
		for v := range deg {
			ok = ok && deg[v] == f[v]
		}
		if ok {
			return true
		}
	}
	return false
}

// TestFFactor compares FFactor with a search over all sets of edges on random graphs with at most 8 vertices.
func TestFFactor(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 1500; trial++ {
		n := 1 + r.Intn(8)
		g := graphs.New(n)
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				if r.Float64() < 0.45 && g.M() < 15 {
					_ = g.AddEdge(u, v)
				}
			}
		}
		f := make([]int, n)
		for v := range f {
			f[v] = r.Intn(g.Degree(v) + 2)
		}
		got := FFactor(g, f)
		if (got != nil) != hasFactor(g, f) {
			t.Fatalf("%v, f = %v: FFactor gives %v", g, f, got)
		}
		deg := make([]int, n)
		for _, e := range got {
			deg[e[0]]++
			deg[e[1]]++
		}
		for v := range deg {
			if got != nil && deg[v] != f[v] {
				t.Fatalf("%v, f = %v: %v is not an f-factor", g, f, got)
			}
		}
	}
	// For f = 1 the f-factors are the perfect matchings: the Petersen graph has one.
	p := graphs.Petersen()
	one := []int{1, 1, 1, 1, 1, 1, 1, 1, 1, 1}
	if len(FFactor(p, one)) != 5 {
		t.Fatal("the Petersen graph has a perfect matching")
	}
}
