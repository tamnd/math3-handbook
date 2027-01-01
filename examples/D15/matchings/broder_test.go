package matchings

import (
	"math"
	"math/big"
	"math/bits"
	"testing"
)

// TestBroder checks Theorem canp-broder on small bipartite graphs.
func TestBroder(t *testing.T) {
	graphs := map[string]*Graph{
		"K22": CompleteBipartite(2), "K33": CompleteBipartite(3), "C6": Cycle(6),
		"C8": Cycle(8), "H1": Hexagons(1), "G23": Grid(2, 3), "G24": Grid(2, 4),
	}
	for name, g := range graphs {
		c := BroderChain(g)
		n := g.N / 2
		if !c.DetailedBalance() {
			t.Fatalf("%s: not symmetric", name)
		}
		var perfect []uint64
		for _, s := range c.States {
			if Size(s) == n {
				perfect = append(perfect, s)
			}
		}
		p, near := PerfectNear(g)
		if int64(len(perfect)) != p || int64(len(c.States)) != p+near {
			t.Fatalf("%s: counts", name)
		}
		q := big.NewRat(near, p)
		l := checkPaths(t, g, c, perfect, true, r(1, 1))
		for _, i := range c.States {
			for _, f := range perfect {
				if f != i {
					for _, s := range g.CanonicalPath(i, f, true) {
						if Size(s.Eta) < n-2 {
							t.Fatalf("%s: encoding too small", name)
						}
					}
				}
			}
		}
		onePlusQ := new(big.Rat).Add(r(1, 1), q)
		bnd := new(big.Rat).Mul(r(int64(2*g.M()), 1), onePlusQ)
		if l.Rho.Cmp(bnd) > 0 || l.Length > g.N {
			t.Fatalf("%s: B %s > %s or length %d", name, l.Rho.RatString(), bnd.RatString(), l.Length)
		}
		// 1/gamma <= 2 l B (1 + q) <= 8 m n (1 + q)^2.
		sharp := new(big.Rat).Mul(r(int64(2*l.Length), 1), new(big.Rat).Mul(l.Rho, onePlusQ))
		if !c.GapAtLeast(new(big.Rat).Inv(sharp)) {
			t.Fatalf("%s: gap below the path bound", name)
		}
		thm := new(big.Rat).Mul(r(int64(8*g.M()*n), 1), new(big.Rat).Mul(onePlusQ, onePlusQ))
		tf, _ := thm.Float64()
		bf, _ := l.Rho.Float64()
		t.Logf("%s: n=%d m=%d |P|=%d |N|=%d q=%s B=%.3f (bound %s) l=%d gap=%.6f 1/(8mn(1+q)^2)=%.2e",
			name, n, g.M(), p, near, q.RatString(), bf, bnd.RatString(), l.Length, c.Gap(), 1/tf)
	}
}

// TestLogConcave checks Lemma canp-log-concave on small graphs.
func TestLogConcave(t *testing.T) {
	for _, g := range []*Graph{Cycle(8), Grid(3, 3), Complete(6), CompleteBipartite(4), Hexagons(2), Path(7)} {
		m := BySize(g)
		for k := 1; k+1 < len(m); k++ {
			if m[k-1]*m[k+1] > m[k]*m[k] {
				t.Fatalf("not log-concave: %v", m)
			}
		}
	}
}

// TestDense checks Proposition canp-dense-ratio on bipartite graphs with
// minimum degree at least n/2.
func TestDense(t *testing.T) {
	k44 := CompleteBipartite(4)
	var e [][2]int
	for _, x := range k44.Edges {
		if x[1] != x[0]+4 {
			e = append(e, x)
		}
	}
	graphs := map[string]*Graph{
		"K33": CompleteBipartite(3), "K44": k44, "K55": CompleteBipartite(5),
		"C6": Cycle(6), "C8": Cycle(8), "K44-M": NewGraph(8, e),
	}
	for name, g := range graphs {
		n := g.N / 2
		if 2*g.MinDegree() < n {
			t.Fatalf("%s is not dense", name)
		}
		image := map[[3]uint64]bool{}
		for _, s := range AllMatchings(g) {
			if Size(s) != n-1 {
				continue
			}
			f, ok := g.DenseExtend(s)
			if !ok || Size(f) != n || !g.IsMatching(f) {
				t.Fatalf("%s: no extension", name)
			}
			h := g.Holes(s)
			key := [3]uint64{uint64(h[0]), uint64(h[1]), f}
			if image[key] {
				t.Fatalf("%s: not injective", name)
			}
			image[key] = true
		}
		ratio := Ratio(g)
		if ratio.Cmp(r(int64(n*n), 1)) > 0 {
			t.Fatalf("%s: ratio %s", name, ratio.RatString())
		}
		t.Logf("%s: ratio %s, n^2 = %d", name, ratio.RatString(), n*n)
	}
	for _, n := range []int{4, 6, 8} {
		g := NoPerfect(n)
		p, _ := PerfectNear(g)
		if g.MinDegree() != n/2-1 || p != 0 {
			t.Fatalf("NoPerfect(%d): degree %d, %d perfect", n, g.MinDegree(), p)
		}
	}
}

// TestHexagons checks Proposition canp-exponential-ratio.
func TestHexagons(t *testing.T) {
	for k := 1; k <= 8; k++ {
		g := Hexagons(k)
		p, near := PerfectNear(g)
		// The near-perfect matchings with the holes u and v are the
		// perfect matchings of the graph without u and v.
		var e [][2]int
		for _, x := range g.Edges {
			if x[0] != 0 && x[1] != g.N-1 {
				e = append(e, [2]int{x[0] - 1, x[1] - 1})
			}
		}
		puv, _ := PerfectNear(NewGraph(g.N-2, e))
		if p != 1 || puv != 1<<uint(k) || g.M() != 7*k+1 {
			t.Fatalf("H_%d: %d perfect, %d with holes u, v, %d edges", k, p, puv, g.M())
		}
		t.Logf("H_%d: %d vertices, %d edges, 1 perfect, %d near-perfect, %d with holes u and v", k, g.N, g.M(), near, puv)
		if k <= 3 {
			c := BroderChain(g)
			t.Logf("H_%d: Broder chain on %d states, gap %.6f, share of P %.6f", k, len(c.States), c.Gap(), 1/float64(len(c.States)))
		}
	}
}

// TestActivities checks Proposition canp-activity-steps.
func TestActivities(t *testing.T) {
	for _, g := range []*Graph{Path(6), Grid(3, 3), CompleteBipartite(3), Cycle(8), Complete(5)} {
		l := Activities(g.N, g.M(), r(1, 1))
		m := BySize(g)
		for i := 1; i < len(l); i++ {
			ratio, _ := new(big.Rat).Quo(Z(m, l[i-1]), Z(m, l[i])).Float64()
			if ratio < math.Exp(-1) || ratio > 1 {
				t.Fatalf("ratio %v", ratio)
			}
		}
		n, mm := float64(g.N), float64(g.M())
		bound := 2 + (n+2)*math.Log(mm)/2
		steps := len(l) - 1
		exact := 1 + int(math.Ceil(math.Log(mm)/math.Log(1+2/n)))
		if float64(steps) > bound || steps != exact {
			t.Fatalf("steps %d, exact %d, bound %v", steps, exact, bound)
		}
		t.Logf("n=%d m=%d: %d activities after 0, bound %.2f, Z(1)=%s", g.N, g.M(), steps, bound, Z(m, r(1, 1)).RatString())
	}
	g := Path(6)
	l := Activities(g.N, g.M(), r(1, 1))
	m := BySize(g)
	for i := 1; i < len(l); i++ {
		ratio, _ := new(big.Rat).Quo(Z(m, l[i-1]), Z(m, l[i])).Float64()
		lf, _ := l[i].Float64()
		t.Logf("P_6: lambda_%d = %s = %.4f, ratio %.4f", i, l[i].RatString(), lf, ratio)
	}
}

// TestTrees gives the numbers of the exercise on spanning trees and of the
// exercise on the theorem of Mihail and Vazirani.
func TestTrees(t *testing.T) {
	g := Complete(4)
	c := TreeChain(g)
	if len(c.States) != 16 || !c.DetailedBalance() {
		t.Fatalf("K_4 trees")
	}
	l := RouteCongestion(c, g.TreeRoute)
	rho, _ := l.Rho.Float64()
	t.Logf("K_4 trees: rho %s, l %d, 1/(rho l) %.5f, gap %.5f", l.Rho.RatString(), l.Length, 1/(rho*float64(l.Length)), c.Gap())
	if l.Length > g.N-1 {
		t.Fatalf("tree route too long")
	}
	for _, x := range []struct{ n, k int }{{4, 2}, {5, 2}, {6, 3}, {6, 2}} {
		b := JohnsonBases(x.n, x.k)
		h := MinExpansion(b)
		if h.Cmp(r(int64(x.n), 2)) < 0 {
			t.Fatalf("J(%d,%d): %s", x.n, x.k, h.RatString())
		}
		// The mean distance is |V|/n: sum of distances over ordered pairs
		// divided by the number of directed edges.
		sum, edges := 0, 0
		for _, u := range b {
			for _, v := range b {
				d := bits.OnesCount64(u^v) / 2
				sum += d
				if d == 1 {
					edges++
				}
			}
		}
		if big.NewRat(int64(sum), int64(edges)).Cmp(big.NewRat(int64(len(b)), int64(x.n))) != 0 {
			t.Fatalf("J(%d,%d): load %d/%d", x.n, x.k, sum, edges)
		}
		t.Logf("J(%d,%d): %d bases, min expansion %s, load %d/%d", x.n, x.k, len(b), h.RatString(), sum, edges)
	}
	for name, h := range map[string]*Graph{"K4": Complete(4), "diamond": NewGraph(4, [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}, {0, 2}}), "C5": Cycle(5)} {
		t.Logf("%s: %d spanning trees, min expansion %s", name, len(SpanningTrees(h)), MinExpansion(SpanningTrees(h)).RatString())
	}
}

// TestC8 gives the worked example of Section 11.4 on C_8.
func TestC8(t *testing.T) {
	g := Cycle(8)
	i := uint64(1<<0 | 1<<2 | 1<<4 | 1<<6)
	f := uint64(1<<1 | 1<<3 | 1<<5 | 1<<7)
	for k, s := range g.CanonicalPath(i, f, false) {
		t.Logf("step %d: %08b -> %08b, eta %08b, tau %v", k, s.From, s.To, s.Eta, s.Tau)
	}
	c := JSChain(Cycle(6), r(1, 1))
	g6 := Cycle(6)
	l6 := g6.Congestion(c, c.States, false)
	t.Logf("C_6: rho %s worst %06b -> %06b", l6.Rho.RatString(), l6.Worst[0], l6.Worst[1])
	for _, a := range c.States {
		for _, b := range c.States {
			if a == b {
				continue
			}
			for _, s := range g6.CanonicalPath(a, b, false) {
				if s.From == l6.Worst[0] && s.To == l6.Worst[1] {
					t.Logf("  I %06b F %06b eta %06b", a, b, s.Eta)
				}
			}
		}
	}
}
