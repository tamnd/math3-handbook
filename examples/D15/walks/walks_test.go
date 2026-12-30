package walks

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func want(t *testing.T, name string, got, w *big.Rat) {
	t.Helper()
	if got.Cmp(w) != 0 {
		t.Errorf("%s = %v, want %v", name, got, w)
	}
}

func wantInt(t *testing.T, name string, got, w int) {
	t.Helper()
	if got != w {
		t.Errorf("%s = %d, want %d", name, got, w)
	}
}

func near(t *testing.T, name string, got, w, tol float64) {
	t.Helper()
	if math.Abs(got-w) > tol {
		t.Errorf("%s = %.9g, want %.9g within %.3g", name, got, w, tol)
	}
}

func F(r *big.Rat) float64 { f, _ := r.Float64(); return f }

func ri(a int64) *big.Rat { return big.NewRat(a, 1) }

func mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }

// Section 5.1: the cycle C_4, then C_4 with the chord 0-2 from the start to the opposite corner.
func TestOpening(t *testing.T) {
	c4 := Cycle(4)
	want(t, "H(0, 2) on C_4", Hitting(c4, 0, 2), ri(4))
	want(t, "C(0, 2) on C_4", Commute(c4, 0, 2), ri(8))
	want(t, "R(0, 2) on C_4", Resistance(c4, 0, 2), ri(1))
	want(t, "H(1, 2) on C_4", Hitting(c4, 1, 2), ri(3))
	ch := Cycle(4)
	ch.AddEdge(0, 2)
	wantInt(t, "m with the chord", ch.M(), 5)
	want(t, "C(0, 2) with the chord", Commute(ch, 0, 2), ri(5))
	want(t, "R(0, 2) with the chord", Resistance(ch, 0, 2), big.NewRat(1, 2))
	want(t, "H(0, 2) with the chord", Hitting(ch, 0, 2), big.NewRat(5, 2))
	// The voltages of the unit current from 0 to 2 on C_4: 1 at 0, 1/2 at 1 and 3, 0 at 2.
	phi := Voltages(c4, 0, 2)
	for x, w := range []*big.Rat{ri(1), big.NewRat(1, 2), ri(0), big.NewRat(1, 2)} {
		want(t, fmt.Sprintf("phi(%d) on C_4", x), phi[x], w)
	}
}

// Section 5.2 and the worked example of the path: h(k) = n^2 - k^2 on the path 0, ..., n with the target n, and the
// end-to-end time (n - 1)^2 on the path with n vertices.
func TestPath(t *testing.T) {
	for n := 1; n <= 12; n++ {
		h := HittingTimes(Path(n+1), n)
		for k := 0; k <= n; k++ {
			want(t, fmt.Sprintf("h(%d) for n = %d", k, n), h[k], ri(int64(n*n-k*k)))
		}
		// the telescoping sum over the edges i -> i+1, each of mean time 2i + 1
		s := 0
		for i := 0; i < n; i++ {
			s += 2*i + 1
		}
		wantInt(t, "sum of 2i + 1", s, n*n)
	}
}

// Sections 5.2 and 5.4 to 5.5 on all connected graphs with at most 7 vertices, up to isomorphism: the stationary law,
// the edge commute bound, C(u, v) = 2 m R(u, v), the Green function, the triangle inequality, Foster's sum, and
// P[e in T] = R(e) by counting trees.
func TestAllSmallGraphs(t *testing.T) {
	graphs := 0
	for n := 2; n <= 7; n++ {
		for _, g := range ConnectedGraphs(n) {
			graphs++
			m := int64(g.M())
			H := make([][]*big.Rat, n)
			for v := 0; v < n; v++ {
				col := HittingTimes(g, v)
				for u := 0; u < n; u++ {
					if H[u] == nil {
						H[u] = make([]*big.Rat, n)
					}
					H[u][v] = col[u]
				}
			}
			R := make([][]*big.Rat, n)
			for u := range R {
				R[u] = make([]*big.Rat, n)
				R[u][u] = new(big.Rat)
			}
			for u := 0; u < n; u++ {
				for v := u + 1; v < n; v++ {
					R[u][v] = Resistance(g, u, v)
					R[v][u] = R[u][v]
					if R[u][v].Cmp(Resistance(g, v, u)) != 0 {
						t.Fatalf("R not symmetric")
					}
				}
			}
			// Kac: the mean return time to v is 2m/d(v), that is 1 + the mean of H(y, v) over the neighbours y.
			for v := 0; v < n; v++ {
				ret := new(big.Rat)
				for _, y := range g.Adj[v] {
					ret.Add(ret, H[y][v])
				}
				ret.Quo(ret, ri(int64(g.Deg(v))))
				ret.Add(ret, ri(1))
				want(t, "Kac", ret, big.NewRat(2*m, int64(g.Deg(v))))
			}
			fos := new(big.Rat)
			tau := TreeCount(g)
			for u := 0; u < n; u++ {
				for v := 0; v < n; v++ {
					if u == v {
						continue
					}
					c := new(big.Rat).Add(H[u][v], H[v][u])
					want(t, "C = 2mR", c, mul(ri(2*m), R[u][v]))
					want(t, "Green", Green(g, u, v), mul(ri(int64(g.Deg(u))), R[u][v]))
					for w := 0; w < n; w++ {
						if new(big.Rat).Add(R[u][w], R[w][v]).Cmp(R[u][v]) < 0 {
							t.Errorf("triangle inequality fails")
						}
					}
					if g.HasEdge(u, v) {
						if c.Cmp(ri(2*m)) > 0 {
							t.Errorf("edge commute time %v > 2m = %d", c, 2*m)
						}
						if u < v {
							fos.Add(fos, R[u][v])
							share := new(big.Rat).SetFrac(TreesWith(g, u, v), tau)
							want(t, "P[e in T]", share, R[u][v])
						}
					}
				}
			}
			want(t, "Foster", fos, ri(int64(n-1)))
		}
	}
	wantInt(t, "connected graphs with 2 to 7 vertices", graphs, 1+2+6+21+112+853)
}

// The numbers of graphs on n <= 8 vertices up to isomorphism, and of connected ones (OEIS A000088 and A001349).
func TestGraphCounts(t *testing.T) {
	if testing.Short() {
		t.Skip("the list for n = 8 takes a few seconds")
	}
	all := []int{1, 2, 4, 11, 34, 156, 1044, 12346}
	conn := []int{1, 1, 2, 6, 21, 112, 853, 11117}
	for n := 1; n <= 8; n++ {
		gs := Graphs(n)
		wantInt(t, fmt.Sprintf("graphs on %d vertices", n), len(gs), all[n-1])
		c := 0
		for _, g := range gs {
			if g.Connected() {
				c++
			}
		}
		wantInt(t, fmt.Sprintf("connected graphs on %d vertices", n), c, conn[n-1])
	}
}

// Section 5.3: the cover time of K_n is (n - 1) H_{n-1}, 25/3 for n = 5 and 7129/280 for n = 10, and the cover time
// of C_n is n(n - 1)/2. On all connected graphs with at most 6 vertices, from every start, the cover time is at
// most 2m(n - 1) and at most max H times H_{n-1} (Matthews), and the largest over the starts is at least m R_max.
func TestCover(t *testing.T) {
	want(t, "cover K_5", CoverTime(Complete(5), 0), big.NewRat(25, 3))
	want(t, "cover K_10", CoverTime(Complete(10), 0), big.NewRat(7129, 280))
	for n := 2; n <= 9; n++ {
		want(t, "cover K_n", CoverTime(Complete(n), 0), mul(ri(int64(n-1)), Harmonic(n-1)))
		// the telescoping sum of the means (n - 1)/(n - i) of the waits for a new vertex
		s := new(big.Rat)
		for i := 1; i <= n-1; i++ {
			s.Add(s, big.NewRat(int64(n-1), int64(n-i)))
		}
		want(t, "coupon sum", s, mul(ri(int64(n-1)), Harmonic(n-1)))
	}
	for n := 3; n <= 10; n++ {
		want(t, "cover C_n", CoverTime(Cycle(n), 0), big.NewRat(int64(n*(n-1)/2), 1))
	}
	for n := 2; n <= 6; n++ {
		for _, g := range ConnectedGraphs(n) {
			m := int64(g.M())
			hmax, rmax := new(big.Rat), new(big.Rat)
			for v := 0; v < n; v++ {
				for u, h := range HittingTimes(g, v) {
					if h.Cmp(hmax) > 0 {
						hmax = h
					}
					if u != v {
						if r := Resistance(g, u, v); r.Cmp(rmax) > 0 {
							rmax = r
						}
					}
				}
			}
			tcov := new(big.Rat)
			for x := 0; x < n; x++ {
				c := CoverTime(g, x)
				if c.Cmp(ri(2*m*int64(n-1))) > 0 {
					t.Errorf("cover time above 2m(n - 1)")
				}
				if c.Cmp(mul(hmax, Harmonic(n-1))) > 0 {
					t.Errorf("cover time above the Matthews bound")
				}
				if c.Cmp(tcov) > 0 {
					tcov = c
				}
			}
			if tcov.Cmp(mul(ri(m), rmax)) < 0 {
				t.Errorf("cover time below m R_max")
			}
			if tcov.Cmp(mul(mul(ri(2*m), rmax), Harmonic(n-1))) > 0 {
				t.Errorf("cover time above 2m R_max H_{n-1}")
			}
		}
	}
}

// Section 5.4: the cube {0, 1}^3, the series and parallel rules on small cases, and Rayleigh: adding an edge never
// raises a resistance.
func TestNetworks(t *testing.T) {
	want(t, "R on the cube", Resistance(Cube(3), 0, 7), big.NewRat(5, 6))
	want(t, "series: path of 4 edges", Resistance(Path(5), 0, 4), ri(4))
	want(t, "parallel: C_6 at distance 3", Resistance(Cycle(6), 0, 3), big.NewRat(3, 2))
	want(t, "parallel: C_6 at distance 1", Resistance(Cycle(6), 0, 1), big.NewRat(5, 6))
	for n := 2; n <= 6; n++ {
		for _, g := range ConnectedGraphs(n) {
			for _, e := range Complete(n).Edges() {
				if g.HasEdge(e[0], e[1]) {
					continue
				}
				h := NewGraph(n, g.Edges())
				h.AddEdge(e[0], e[1])
				for u := 0; u < n; u++ {
					for v := u + 1; v < n; v++ {
						if Resistance(h, u, v).Cmp(Resistance(g, u, v)) > 0 {
							t.Errorf("an added edge raised R")
						}
					}
				}
			}
		}
	}
}

// Section 5.5: the lollipop graphs with clique sizes 6, 10, 20 and paths of 3, 5, 10 more vertices, against
// 4n^3/27, from a vertex of the clique other than the junction to the far end of the path; the other direction; and
// the cut-edge rule H(a, b) = 2 m_A + 1 along the path.
func TestLollipop(t *testing.T) {
	for _, c := range []struct{ k, l, h, back, bound int }{{6, 3, 104, 16, 108}, {10, 5, 484, 36, 500}, {20, 10, 3919, 121, 4000}} {
		g := Lollipop(c.k, c.l)
		n := g.N
		want(t, fmt.Sprintf("H on lollipop(%d, %d)", c.k, c.l), Hitting(g, 0, n-1), ri(int64(c.h)))
		want(t, "back", Hitting(g, n-1, 0), ri(int64(c.back)))
		wantInt(t, "formula", LollipopHitting(c.k, c.l), c.h)
		wantInt(t, "4n^3/27", 4*n*n*n/27, c.bound)
		if 4*n*n*n%27 != 0 {
			t.Errorf("4n^3/27 is not an integer for n = %d", n)
		}
		b, ks := BestLollipop(n)
		wantInt(t, "best lollipop", b, c.h)
		wantInt(t, "best k", ks[0], c.k)
		wantInt(t, "Brightwell-Winkler size", (2*n+1)/3, c.k)
		mA := c.k * (c.k - 1) / 2
		h := HittingTimes(g, n-1)
		for i := c.k - 1; i < n-1; i++ { // the edge from i to i+1 has m_A = mA + (i - (k - 1)) edges behind it
			step := new(big.Rat).Sub(h[i], h[i+1])
			_ = step
			hi := HittingTimes(g, i+1)[i]
			want(t, "cut edge", hi, ri(int64(2*(mA+i-(c.k-1))+1)))
		}
		// the telescoping sum of the l steps k(k - 1) + 2j + 1
		s := 0
		for j := 0; j < c.l; j++ {
			s += c.k*(c.k-1) + 2*j + 1
		}
		wantInt(t, "path part", s, c.l*c.k*(c.k-1)+c.l*c.l)
		want(t, "clique part", Hitting(g, 0, c.k-1), ri(int64(c.k-1)))
	}
}

// Exercise exr:rwg-max-hitting (Compute): the largest hitting time over the connected graphs with n <= 8 vertices,
// found in floating point and checked exactly, is the best lollipop value, and every graph that reaches it is a
// lollipop.
func TestMaxHitting(t *testing.T) {
	if testing.Short() {
		t.Skip("the list for n = 8 takes a few seconds")
	}
	wants := []int{0, 1, 4, 9, 18, 31, 48, 73}
	classes := []int{0, 1, 1, 2, 1, 1, 2, 1}
	for n := 2; n <= 8; n++ {
		best := 0.0
		type pair struct {
			g    *Graph
			u, v int
		}
		var arg []pair
		for _, g := range ConnectedGraphs(n) {
			h := HittingFloat(g)
			for u := 0; u < n; u++ {
				for v := 0; v < n; v++ {
					if h[u][v] > best+1e-7 {
						best, arg = h[u][v], nil
					}
					if math.Abs(h[u][v]-best) <= 1e-7 {
						arg = append(arg, pair{g, u, v})
					}
				}
			}
		}
		b, ks := BestLollipop(n)
		wantInt(t, "best lollipop", b, wants[n-1])
		lol := map[uint64]bool{}
		for _, k := range ks {
			if k >= 2 {
				lol[Canon(Lollipop(k, n-k))] = true
			}
		}
		seen := map[uint64]bool{}
		for _, p := range arg {
			want(t, "exact max", Hitting(p.g, p.u, p.v), ri(int64(b)))
			c := Canon(p.g)
			if !lol[c] {
				t.Errorf("n = %d: a graph that is not a best lollipop reaches the max", n)
			}
			seen[c] = true
			if p.g.Deg(p.v) != 1 {
				t.Errorf("the target is not the end of a path")
			}
		}
		wantInt(t, fmt.Sprintf("classes for n = %d", n), len(seen), classes[n-1])
	}
}

// Section 5.6: the supermartingale step of the 2-SAT proof, the walk for 2-SAT on a formula with a planted
// solution, and Schöning's algorithm on 3-SAT formulas with a planted solution.
func TestSAT(t *testing.T) {
	// E[h(X')] <= h(X) - 1 for h(k) = n^2 - k^2, a step up with probability p >= 1/2, for 0 < X < n, and at X = 0.
	for n := 1; n <= 30; n++ {
		for x := 0; x < n; x++ {
			for _, p := range []*big.Rat{big.NewRat(1, 2), big.NewRat(2, 3), ri(1)} {
				if x == 0 && p.Cmp(ri(1)) != 0 {
					continue
				}
				up := ri(int64(n*n - (x+1)*(x+1)))
				e := mul(p, up)
				if x > 0 {
					down := ri(int64(n*n - (x-1)*(x-1)))
					e.Add(e, mul(new(big.Rat).Sub(ri(1), p), down))
				}
				if e.Cmp(ri(int64(n*n-x*x-1))) > 0 {
					t.Errorf("supermartingale step fails at n = %d, x = %d", n, x)
				}
			}
		}
	}
	r := rand.New(rand.NewPCG(2026, 11))
	const n = 30
	sol := make([]bool, n)
	for i := range sol {
		sol[i] = r.IntN(2) == 1
	}
	f := planted(n, 2, 4*n, sol, r)
	total := 0
	const runs = 2000
	for i := 0; i < runs; i++ {
		a := make([]bool, n)
		steps, ok := WalkSAT(f, a, 100*n*n, r)
		if !ok {
			t.Fatalf("the 2-SAT walk did not stop")
		}
		total += steps
	}
	if mean := float64(total) / runs; mean > n*n {
		t.Errorf("mean steps %.1f > n^2", mean)
	}
	for _, k := range []int{3, 4, 5} {
		g := planted(20, k, 4*20*k, sol[:20], r)
		if a, _ := Schoening(g, 20, 100000, r); a == nil || FirstFalse(g, a) >= 0 {
			t.Errorf("Schöning found no solution for k = %d", k)
		}
	}
	want(t, "base k = 3", SchoeningBase(3), big.NewRat(4, 3))
	want(t, "base k = 4", SchoeningBase(4), big.NewRat(3, 2))
	want(t, "base k = 5", SchoeningBase(5), big.NewRat(8, 5))
}

// planted returns a random k-CNF formula with the given number of clauses, each with k different variables and
// each true under sol.
func planted(n, k, clauses int, sol []bool, r *rand.Rand) []Clause {
	var f []Clause
	for len(f) < clauses {
		vs := r.Perm(n)[:k]
		c := make(Clause, k)
		for i, v := range vs {
			c[i] = v + 1
			if r.IntN(2) == 1 {
				c[i] = -c[i]
			}
		}
		if FirstFalse([]Clause{c}, sol) < 0 {
			f = append(f, c)
		}
	}
	return f
}

// Sections 5.7 and 5.8: the trees of K_4 and C_4, Cayley's formula, the exact law of the Aldous-Broder tree on all
// connected graphs with at most 5 vertices from every start, and the shares of the trees of C_4 and K_4 in 10^5
// runs of each algorithm.
func TestTrees(t *testing.T) {
	for n := 2; n <= 8; n++ {
		w := new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(n-2)), nil)
		if TreeCount(Complete(n)).Cmp(w) != 0 {
			t.Errorf("Cayley fails for n = %d", n)
		}
		share := new(big.Rat).SetFrac(TreesWith(Complete(n), 0, 1), TreeCount(Complete(n)))
		want(t, "share on K_n", share, big.NewRat(2, int64(n)))
		want(t, "R on K_n", Resistance(Complete(n), 0, 1), big.NewRat(2, int64(n)))
	}
	if TreeCount(Complete(4)).Int64() != 16 || TreesWith(Complete(4), 0, 1).Int64() != 8 {
		t.Errorf("K_4: want 16 trees, 8 with an edge")
	}
	if TreeCount(Cycle(4)).Int64() != 4 || TreesWith(Cycle(4), 0, 1).Int64() != 3 {
		t.Errorf("C_4: want 4 trees, 3 with an edge")
	}
	want(t, "R on C_4 edge", Resistance(Cycle(4), 0, 1), big.NewRat(3, 4))
	for n := 2; n <= 5; n++ {
		for _, g := range ConnectedGraphs(n) {
			tau := TreeCount(g)
			for s := 0; s < n; s++ {
				law := AldousBroderLaw(g, s)
				if int64(len(law)) != tau.Int64() {
					t.Errorf("Aldous-Broder misses trees")
				}
				for _, p := range law {
					want(t, "Aldous-Broder law", p, new(big.Rat).SetFrac(big.NewInt(1), tau))
				}
			}
		}
	}
	r := rand.New(rand.NewPCG(2026, 3))
	const runs = 100000
	for _, g := range []*Graph{Cycle(4), Complete(4)} {
		tau := float64(TreeCount(g).Int64())
		ab, wi := map[[16][2]int8]int{}, map[[16][2]int8]int{}
		for i := 0; i < runs; i++ {
			p, _ := AldousBroder(g, 0, r)
			ab[TreeKey(p)]++
			q, _ := Wilson(g, 0, r)
			wi[TreeKey(q)]++
		}
		sd := math.Sqrt(1 / tau * (1 - 1/tau) / runs)
		for _, m := range []map[[16][2]int8]int{ab, wi} {
			if float64(len(m)) != tau {
				t.Errorf("a tree never came out")
			}
			for _, c := range m {
				near(t, "share", float64(c)/runs, 1/tau, 5*sd)
			}
		}
	}
}

// Section 5.8: the example on the 3 by 3 grid with the root 4 and the seed (2026, 33), the loop-erasure, the mean
// number of steps 23 from the corner root 0, and Wilson against WilsonTrace.
func TestWilson(t *testing.T) {
	g := Grid(3, 3)
	walks, erased, next := WilsonTrace(g, 4, rand.New(rand.NewPCG(2026, 33)))
	if s := fmt.Sprint(walks, erased, next); s != "[[0 3 0 1 4] [2 5 8 7 4] [3 6 7]] [[0 1 4] [2 5 8 7 4] [3 6 7]] [1 4 5 6 -1 8 7 4 7]" {
		t.Errorf("example = %s", s)
	}
	n2, _ := Wilson(g, 4, rand.New(rand.NewPCG(2026, 33)))
	if fmt.Sprint(n2) != fmt.Sprint(next) {
		t.Errorf("Wilson and WilsonTrace differ")
	}
	if s := fmt.Sprint(LoopErase([]int{0, 1, 2, 1, 4, 5, 4, 3, 0, 1})); s != "[0 1]" {
		t.Errorf("LoopErase = %s", s)
	}
	sum := new(big.Rat)
	for u := 1; u < 9; u++ {
		sum.Add(sum, mul(ri(int64(g.Deg(u))), Resistance(g, u, 0)))
		// the same as pi(u) C(u, 0)
		want(t, "pi C", mul(big.NewRat(int64(g.Deg(u)), int64(2*g.M())), Commute(g, u, 0)), mul(ri(int64(g.Deg(u))), Resistance(g, u, 0)))
	}
	want(t, "mean steps on the 3 by 3 grid", sum, ri(23))
	r := rand.New(rand.NewPCG(2026, 8))
	tot := 0
	const runs = 100000
	for i := 0; i < runs; i++ {
		_, s := Wilson(g, 0, r)
		tot += s
	}
	near(t, "simulated mean steps", float64(tot)/runs, 23, 0.1)
	c := CoverTime(g, 0)
	near(t, "cover time of the grid from a corner", F(c), 31.17, 0.005)
}

// Exercise exr:rwg-wilson-grid (Compute): Wilson's algorithm on the 4 by 4 grid with the root 0 and the seed
// (2026, 7), 10^5 runs; the share of each edge against R(e) from the Laplacian.
func TestWilsonGrid(t *testing.T) {
	g := Grid(4, 4)
	r := rand.New(rand.NewPCG(2026, 7))
	cnt := map[[2]int]int{}
	const runs = 100000
	for i := 0; i < runs; i++ {
		nx, _ := Wilson(g, 0, r)
		for v, p := range nx {
			if p >= 0 {
				cnt[[2]int{min(v, p), max(v, p)}]++
			}
		}
	}
	worst := 0.0
	vals := map[string]bool{}
	fos := new(big.Rat)
	for _, e := range g.Edges() {
		R := Resistance(g, e[0], e[1])
		fos.Add(fos, R)
		vals[R.String()] = true
		worst = math.Max(worst, math.Abs(float64(cnt[e])/runs-F(R)))
	}
	want(t, "Foster on the grid", fos, ri(15))
	if len(vals) != 4 || !vals["157/224"] || !vals["75/112"] || !vals["127/224"] || !vals["61/112"] {
		t.Errorf("resistances = %v", vals)
	}
	near(t, "largest gap", worst, 0.0020, 0.00005)
}
