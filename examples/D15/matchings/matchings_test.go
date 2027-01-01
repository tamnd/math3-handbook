package matchings

import (
	"math"
	"math/big"
	"testing"
)

func r(a, b int64) *big.Rat { return big.NewRat(a, b) }

// TestRatios checks the counts of Sections 11.6 and 11.7: K_{n,n} has n!
// perfect and n^2 (n-1)! near-perfect matchings, and C_{2n} has 2 and n^2.
func TestRatios(t *testing.T) {
	want := map[int][2]int64{2: {2, 4}, 3: {6, 18}, 4: {24, 96}, 5: {120, 600}}
	for n, w := range want {
		p, q := PerfectNear(CompleteBipartite(n))
		if p != w[0] || q != w[1] {
			t.Fatalf("K_{%d,%d}: %d %d", n, n, p, q)
		}
		if Ratio(CompleteBipartite(n)).Cmp(r(int64(n), 1)) != 0 {
			t.Fatalf("ratio of K_{%d,%d}", n, n)
		}
	}
	for n := 2; n <= 6; n++ {
		p, q := PerfectNear(Cycle(2 * n))
		if p != 2 || q != int64(n*n) {
			t.Fatalf("C_%d: %d %d", 2*n, p, q)
		}
	}
	for n := 3; n <= 6; n++ {
		t.Logf("C_%d ratio %s", 2*n, Ratio(Cycle(2*n)).RatString())
	}
}

// TestCube checks Section 11.1 and the cube example of Section 11.3.
func TestCube(t *testing.T) {
	for d := 2; d <= 4; d++ {
		loads := CubeLoads(d)
		if len(loads) != d<<uint(d) {
			t.Fatalf("d=%d: %d directed edges used", d, len(loads))
		}
		for e, k := range loads {
			if k != 1<<uint(d-1) {
				t.Fatalf("d=%d: edge %v carries %d", d, e, k)
			}
		}
		c := CubeChain(d)
		l := RouteCongestion(c, CubeRoute(d))
		if l.Rho.Cmp(r(int64(d), 1)) != 0 || l.Length != d {
			t.Fatalf("d=%d: rho %s length %d", d, l.Rho.RatString(), l.Length)
		}
		g := c.Gap()
		if math.Abs(g-1/float64(d)) > 1e-12 {
			t.Fatalf("d=%d: gap %v", d, g)
		}
		if !c.GapAtLeast(r(1, int64(d))) || c.GapAtLeast(r(1001, 1000*int64(d))) {
			t.Fatalf("d=%d: exact gap test", d)
		}
	}
}

// TestCycleRoutes gives the numbers of the exercise on the cycle.
func TestCycleRoutes(t *testing.T) {
	for n := 4; n <= 12; n++ {
		c := CycleChain(n)
		l := RouteCongestion(c, CycleRoute(n))
		g := c.Gap()
		exact := (1 - math.Cos(2*math.Pi/float64(n))) / 2
		if math.Abs(g-exact) > 1e-12 {
			t.Fatalf("n=%d gap %v, want %v", n, g, exact)
		}
		rho, _ := l.Rho.Float64()
		if 1/g > rho*float64(l.Length)+1e-9 {
			t.Fatalf("n=%d: bound fails", n)
		}
		t.Logf("C_%d: rho %s, l %d, rho*l %.4f, 1/gap %.4f", n, l.Rho.RatString(), l.Length, rho*float64(l.Length), 1/g)
	}
}

// TestDirichletExamples checks the forms of Section 11.2 and its exercises.
func TestDirichletExamples(t *testing.T) {
	c := CycleChain(4)
	f := []*big.Rat{r(1, 1), r(0, 1), r(-1, 1), r(0, 1)}
	if c.Dirichlet(f).Cmp(r(1, 4)) != 0 || c.Variance(f).Cmp(r(1, 2)) != 0 {
		t.Fatalf("C_4: %s %s", c.Dirichlet(f).RatString(), c.Variance(f).RatString())
	}
	g := []*big.Rat{r(1, 1), r(-1, 1), r(1, 1), r(-1, 1)}
	if c.Dirichlet(g).Cmp(r(1, 1)) != 0 || c.Variance(g).Cmp(r(1, 1)) != 0 {
		t.Fatalf("C_4 alternating")
	}
	ev := c.Eigenvalues()
	t.Logf("lazy C_4 eigenvalues %v", ev)
	// The simple walk on K_3.
	k := newChain([]uint64{0, 1, 2})
	for i := 0; i < 3; i++ {
		k.Pi = append(k.Pi, r(1, 3))
		for j := 0; j < 3; j++ {
			if i != j {
				k.add(i, j, r(1, 2))
			}
		}
	}
	k.fillDiagonal()
	h := []*big.Rat{r(1, 1), r(0, 1), r(0, 1)}
	t.Logf("K_3: E(h)=%s Var(h)=%s eigenvalues %v", k.Dirichlet(h).RatString(), k.Variance(h).RatString(), k.Eigenvalues())
	if !k.GapAtLeast(r(3, 2)) || k.GapAtLeast(r(151, 100)) {
		t.Fatalf("K_3 gap")
	}
}

// checkPaths checks the canonical paths of Section 11.4 on all pairs of
// states of c, with targets as the ends, and returns the congestion.
func checkPaths(t *testing.T, g *Graph, c *Chain, targets []uint64, pathsFirst bool, lambda *big.Rat) Load {
	lbar := new(big.Rat).Set(lambda)
	if lbar.Cmp(r(1, 1)) < 0 {
		lbar.SetInt64(1)
	}
	seen := map[[3]uint64]bool{}
	for a, i := range c.States {
		for _, f := range targets {
			if f == i {
				continue
			}
			st := g.CanonicalPath(i, f, pathsFirst)
			if st[0].From != i || st[len(st)-1].To != f {
				t.Fatalf("path ends")
			}
			for k, s := range st {
				if k > 0 && st[k-1].To != s.From {
					t.Fatalf("path breaks")
				}
				ok := false
				for e := 0; e < g.M(); e++ {
					if to, y := g.Move(s.From, e); y && to == s.To {
						ok = true
					}
				}
				if !ok {
					t.Fatalf("step is not a move")
				}
				if _, in := c.Index[s.To]; !in {
					t.Fatalf("path leaves the states")
				}
				if !g.IsMatching(s.Eta) {
					t.Fatalf("encoding is not a matching")
				}
				tau := 0
				if s.Tau {
					tau = 1
				}
				if Size(i)+Size(f) != Size(s.From|s.To)+Size(s.Eta)+tau {
					t.Fatalf("size identity")
				}
				i2, f2, ok2 := g.Decode(s.From, s.To, s.Eta, pathsFirst)
				if !ok2 || i2 != i || f2 != f {
					t.Fatalf("decode fails for %b %b at %d", i, f, k)
				}
				key := [3]uint64{s.From, s.To, s.Eta}
				if seen[key] {
					t.Fatalf("encoding not injective")
				}
				seen[key] = true
				// pi(I)pi(F) <= lbar^2 min(pi(M), pi(M')) pi(eta), in
				// powers of lambda.
				lhs := ratPow(lambda, Size(i)+Size(f))
				mn := Size(s.From)
				if Size(s.To) < mn {
					mn = Size(s.To)
				}
				rhs := new(big.Rat).Mul(new(big.Rat).Mul(lbar, lbar), ratPow(lambda, mn+Size(s.Eta)))
				if lhs.Cmp(rhs) > 0 {
					t.Fatalf("weight inequality")
				}
			}
			_ = a
		}
	}
	return g.Congestion(c, targets, pathsFirst)
}

// TestJSChain checks Proposition canp-js-reversible, the encoding lemma and
// Theorem canp-monomer-dimer on small graphs.
func TestJSChain(t *testing.T) {
	graphs := map[string]*Graph{
		"C4": Cycle(4), "C5": Cycle(5), "C6": Cycle(6), "P5": Path(5),
		"K4": Complete(4), "K33": CompleteBipartite(3), "G23": Grid(2, 3),
	}
	for name, g := range graphs {
		for _, lam := range []*big.Rat{r(1, 3), r(1, 1), r(5, 2)} {
			c := JSChain(g, lam)
			if !c.DetailedBalance() {
				t.Fatalf("%s: detailed balance", name)
			}
			l := checkPaths(t, g, c, c.States, false, lam)
			lbar := new(big.Rat).Set(lam)
			if lbar.Cmp(r(1, 1)) < 0 {
				lbar.SetInt64(1)
			}
			bound := new(big.Rat).Mul(r(int64(2*g.M()), 1), new(big.Rat).Mul(lbar, lbar))
			if l.Rho.Cmp(bound) > 0 || l.Length > g.N {
				t.Fatalf("%s: rho %s > %s or length %d", name, l.Rho.RatString(), bound.RatString(), l.Length)
			}
			rl := new(big.Rat).Mul(l.Rho, r(int64(l.Length), 1))
			if !c.GapAtLeast(new(big.Rat).Inv(rl)) {
				t.Fatalf("%s: gap below 1/(rho l)", name)
			}
			gap := c.Gap()
			rho, _ := l.Rho.Float64()
			bf, _ := bound.Float64()
			t.Logf("%s lambda %s: states %d, rho %.4f (bound %.1f), l %d, gap %.6f, 1/(rho l) %.6f, 1/(2nm lbar^2) %.6f",
				name, lam.RatString(), len(c.States), rho, bf, l.Length, gap, 1/(rho*float64(l.Length)), 1/(bf*float64(g.N)))
		}
	}
}

// TestGrid gives the numbers of the Compute exercise: the 3 by 3 grid at
// lambda = 1.
func TestGrid(t *testing.T) {
	g := Grid(3, 3)
	c := JSChain(g, r(1, 1))
	if len(c.States) != 131 {
		t.Fatalf("grid: %d matchings", len(c.States))
	}
	ev := c.Eigenvalues()
	t.Logf("grid 3x3: n=%d m=%d states=%d lambda2=%.10f gap=%.10f 1/gap=%.4f min eigenvalue %.6f", g.N, g.M(), len(c.States), ev[1], 1-ev[1], 1/(1-ev[1]), ev[len(ev)-1])
	if !c.GapAtLeast(r(1, 216)) {
		t.Fatalf("grid: gap below 1/216")
	}
	l := g.Congestion(c, c.States, false)
	rho, _ := l.Rho.Float64()
	t.Logf("grid 3x3: rho=%s (%.4f) l=%d, 1/(rho l)=%.6f", l.Rho.RatString(), rho, l.Length, 1/(rho*float64(l.Length)))
	t.Logf("grid by size %v", BySize(g))
}
