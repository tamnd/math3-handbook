package hamilton

import (
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
	"github.com/tamnd/math3-handbook/examples/D3/flow"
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

// backtrack decides by a search over all paths from 0 whether g has a Hamiltonian cycle.
func backtrack(g *graphs.Graph) bool {
	n := g.N()
	if n < 3 {
		return false
	}
	used := make([]bool, n)
	var grow func(v, k int) bool
	grow = func(v, k int) bool {
		if k == n {
			return g.HasEdge(v, 0)
		}
		for _, w := range g.Neighbors(v) {
			if !used[w] {
				used[w] = true
				if grow(w, k+1) {
					return true
				}
				used[w] = false
			}
		}
		return false
	}
	used[0] = true
	return grow(0, 1)
}

func isHamiltonian(g *graphs.Graph, c []int) bool {
	n := g.N()
	if len(c) != n {
		return false
	}
	seen := make([]bool, n)
	for i, v := range c {
		if v < 0 || v >= n || seen[v] || !g.HasEdge(v, c[(i+1)%n]) {
			return false
		}
		seen[v] = true
	}
	return true
}

func alpha(g *graphs.Graph) int {
	n, best := g.N(), 0
	for mask := 0; mask < 1<<n; mask++ {
		ok, k := true, 0
		for u := 0; u < n && ok; u++ {
			if mask>>u&1 == 0 {
				continue
			}
			k++
			for _, w := range g.Neighbors(u) {
				if mask>>w&1 == 1 {
					ok = false
				}
			}
		}
		if ok {
			best = max(best, k)
		}
	}
	return best
}

func TestHeldKarp(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 1))
	yes := 0
	for trial := 0; trial < 3000; trial++ {
		n := 3 + r.IntN(9)
		g := random(r, n, 0.15+0.5*r.Float64())
		c := HeldKarp(g)
		if (c != nil) != backtrack(g) {
			t.Fatalf("HeldKarp disagrees with the search on %v", g)
		}
		if c != nil {
			yes++
			if !isHamiltonian(g, c) {
				t.Fatalf("HeldKarp returned %v, not a Hamiltonian cycle of %v", c, g)
			}
		}
	}
	if yes < 300 {
		t.Fatalf("only %d Hamiltonian graphs", yes)
	}
	if HeldKarp(graphs.Petersen()) != nil {
		t.Fatal("the Petersen graph has no Hamiltonian cycle")
	}
}

func TestClosure(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 2))
	for trial := 0; trial < 2000; trial++ {
		n := 3 + r.IntN(8)
		g := random(r, n, 0.3+0.5*r.Float64())
		c := Closure(g)
		if (HeldKarp(g) != nil) != (HeldKarp(c) != nil) {
			t.Fatalf("G and its closure differ on %v", g)
		}
		if Chvatal(g) && c.M() != n*(n-1)/2 {
			t.Fatalf("Chvátal's condition holds, but the closure is not complete: %v", g)
		}
		if Chvatal(g) && HeldKarp(g) == nil {
			t.Fatalf("Chvátal's condition holds, but there is no Hamiltonian cycle: %v", g)
		}
	}
}

func TestChvatalErdos(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 3))
	tried := 0
	for trial := 0; trial < 3000; trial++ {
		n := 3 + r.IntN(7)
		g := random(r, n, 0.3+0.6*r.Float64())
		if flow.Kappa(g) >= alpha(g) {
			tried++
			if HeldKarp(g) == nil {
				t.Fatalf("kappa >= alpha but no Hamiltonian cycle: %v", g)
			}
		}
	}
	if tried < 200 {
		t.Fatalf("only %d graphs with kappa >= alpha", tried)
	}
}

func TestToughness(t *testing.T) {
	if s, c, ok := Toughness(graphs.Petersen()); !ok || 3*s != 4*c {
		t.Fatalf("Petersen toughness %d/%d, want 4/3", s, c)
	}
	for m := 1; m <= 4; m++ {
		for n := m; n <= 5; n++ {
			if n == 1 {
				continue
			}
			if s, c, ok := Toughness(graphs.CompleteBipartite(m, n)); !ok || s*n != m*c {
				t.Fatalf("K_%d,%d toughness %d/%d, want %d/%d", m, n, s, c, m, n)
			}
		}
	}
	if _, _, ok := Toughness(graphs.Complete(5)); ok {
		t.Fatal("K_5 has no separating set")
	}
	r := rand.New(rand.NewPCG(4, 4))
	for trial := 0; trial < 1000; trial++ {
		g := random(r, 3+r.IntN(7), 0.4+0.4*r.Float64())
		if s, c, ok := Toughness(g); ok && s < c && HeldKarp(g) != nil {
			t.Fatalf("a Hamiltonian graph with toughness %d/%d < 1: %v", s, c, g)
		}
	}
}

func TestPosa(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 5))
	found := 0
	for trial := 0; trial < 200; trial++ {
		n := 20 + r.IntN(80)
		g := random(r, n, 0.3)
		c := Posa(g, r, 100*n*n)
		if c != nil {
			found++
			if !isHamiltonian(g, c) {
				t.Fatalf("Posa returned %v, not a Hamiltonian cycle", c)
			}
		}
	}
	if found < 190 {
		t.Fatalf("Posa found only %d cycles in 200 dense random graphs", found)
	}
	if Posa(graphs.Petersen(), r, 10000) != nil {
		t.Fatal("the Petersen graph has no Hamiltonian cycle")
	}
}
