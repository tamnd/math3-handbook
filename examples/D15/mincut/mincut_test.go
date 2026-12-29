package mincut

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

// complete is the complete graph K_n.
func complete(n int) Graph {
	g := Graph{N: n}
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			g.Edges = append(g.Edges, Edge{u, v})
		}
	}
	return g
}

// cycle is the cycle C_n with the edges {i, i+1}.
func cycle(n int) Graph {
	g := Graph{N: n}
	for i := 0; i < n; i++ {
		g.Edges = append(g.Edges, Edge{i, (i + 1) % n})
	}
	return g
}

// bridge is two copies of K_4, on 0..3 and 4..7, joined by the edge {3, 4}.
func bridge() Graph {
	g := Graph{N: 8}
	for _, off := range []int{0, 4} {
		for _, e := range complete(4).Edges {
			g.Edges = append(g.Edges, Edge{e.U + off, e.V + off})
		}
	}
	g.Edges = append(g.Edges, Edge{3, 4})
	return g
}

// twoCenters is K_{2,n-2}: s = 0 and t = 1, each joined to 2, ..., n-1.
func twoCenters(n int) Graph {
	g := Graph{N: n}
	for v := 2; v < n; v++ {
		g.Edges = append(g.Edges, Edge{0, v}, Edge{1, v})
	}
	return g
}

func binom(n, k int) int64 {
	return new(big.Int).Binomial(int64(n), int64(k)).Int64()
}

func full(n int) uint64 { return 1<<n - 2 } // all vertices but 0

func TestK4(t *testing.T) {
	law := Law(complete(4))
	if len(law) != 7 {
		t.Fatalf("K_4 has 7 cuts, the law has %d", len(law))
	}
	small := new(big.Rat)
	for mask, p := range law {
		size := MaskSize(complete(4), mask)
		want := big.NewRat(1, 15) // the three cuts into two pairs
		if size == 3 {
			want = big.NewRat(1, 5) // the four cuts of one vertex
			small.Add(small, p)
		}
		if p.Cmp(want) != 0 {
			t.Errorf("cut %b of size %d has probability %v, want %v", mask, size, p, want)
		}
	}
	if small.Cmp(big.NewRat(4, 5)) != 0 {
		t.Errorf("a minimum cut of K_4 has probability %v, want 4/5", small)
	}
}

func TestCycleSix(t *testing.T) {
	law := Law(cycle(6))
	if len(law) != 15 {
		t.Fatalf("the law of C_6 has %d cuts, want 15", len(law))
	}
	for mask, p := range law {
		if MaskSize(cycle(6), mask) != 2 || p.Cmp(big.NewRat(1, 15)) != 0 {
			t.Errorf("cut %b has size %d and probability %v", mask, MaskSize(cycle(6), mask), p)
		}
	}
}

func TestCycles(t *testing.T) {
	for n := 3; n <= 8; n++ {
		law := Law(cycle(n))
		if int64(len(law)) != binom(n, 2) {
			t.Errorf("C_%d: %d cuts, want %d", n, len(law), binom(n, 2))
		}
		for _, p := range law {
			if p.Cmp(big.NewRat(1, binom(n, 2))) != 0 {
				t.Errorf("C_%d: probability %v", n, p)
			}
		}
	}
}

func TestBridge(t *testing.T) {
	g := bridge()
	if l, c := Brute(g); l != 1 || c != 1 {
		t.Fatalf("the bridge graph has minimum cut %d with %d cuts", l, c)
	}
	p := Law(g)[0xF0]
	if p.Cmp(big.NewRat(6571, 15015)) != 0 {
		t.Errorf("the bridge survives with probability %v, want 6571/15015", p)
	}
	f, _ := p.Float64()
	if math.Abs(f-0.4376) > 5e-5 {
		t.Errorf("6571/15015 = %.6f", f)
	}
	miss := math.Pow(1-f, 10) // ten runs miss the bridge
	if math.Abs(miss-0.0032) > 5e-5 {
		t.Errorf("ten runs miss with probability %.6f", miss)
	}
}

// The cut {s} of K_{2,n-2} is a minimum s-t cut, and it survives with the
// probability 1/C(2n-4, n-2).
func TestTwoCenters(t *testing.T) {
	for n := 4; n <= 9; n++ {
		g := twoCenters(n)
		st := -1
		for k := 1; k < 1<<(n-1); k++ {
			mask := uint64(2 * k)
			if mask&2 != 0 && (st < 0 || MaskSize(g, mask) < st) {
				st = MaskSize(g, mask)
			}
		}
		if st != n-2 || MaskSize(g, full(n)) != n-2 {
			t.Errorf("n = %d: minimum s-t cut %d", n, st)
		}
		if l, _ := Brute(g); l != 2 {
			t.Errorf("n = %d: minimum cut %d, want 2", n, l)
		}
		p := Law(g)[full(n)]
		if p.Cmp(big.NewRat(1, binom(2*n-4, n-2))) != 0 {
			t.Errorf("n = %d: the cut {s} has probability %v, want 1/%d", n, p, binom(2*n-4, n-2))
		}
	}
}

// randomGraph is a connected multigraph with n vertices: a random tree, and
// then each pair of vertices with 0 to 2 more edges.
func randomGraph(rnd *rand.Rand, n int) Graph {
	g := Graph{N: n}
	for v := 1; v < n; v++ {
		g.Edges = append(g.Edges, Edge{rnd.Intn(v), v})
	}
	p := rnd.Float64()
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			for k := 0; k < 2; k++ {
				if rnd.Float64() < p/2 {
					g.Edges = append(g.Edges, Edge{u, v})
				}
			}
		}
	}
	return g
}

// Each minimum cut comes out with probability at least 2/(n(n-1)), so there
// are at most C(n, 2) of them, and the near-minimum cuts obey the bound.
func TestKargerBound(t *testing.T) {
	rnd := rand.New(rand.NewSource(2))
	for trial := 0; trial < 300; trial++ {
		n := 2 + rnd.Intn(6)
		g := randomGraph(rnd, n)
		lambda, count := Brute(g)
		law := Law(g)
		bound := big.NewRat(2, int64(n*(n-1)))
		for mask, p := range law {
			if MaskSize(g, mask) == lambda && p.Cmp(bound) < 0 {
				t.Fatalf("%v: a minimum cut has probability %v < %v", g, p, bound)
			}
		}
		if int64(count) > binom(n, 2) {
			t.Fatalf("%v has %d minimum cuts", g, count)
		}
	}
}

func TestNearMinimum(t *testing.T) {
	rnd := rand.New(rand.NewSource(3))
	for trial := 0; trial < 300; trial++ {
		n := 2 + rnd.Intn(9)
		g := randomGraph(rnd, n)
		lambda, _ := Brute(g)
		sizes := AllCuts(g)
		for r := 2; r <= n; r++ {
			near := 0
			for k := 1; k < 1<<(n-1); k++ {
				if 2*sizes[2*k] <= r*lambda {
					near++
				}
			}
			b := (int64(1)<<(r-1) - 1) * binom(n, r)
			if int64(near) > b || float64(near) >= math.Pow(float64(n), float64(r)) {
				t.Fatalf("%v, r = %d: %d cuts, bound %d", g, r, near, b)
			}
		}
	}
	for n := 4; n <= 12; n++ { // the cuts of C_n with at most 3 edges
		near := 0
		sizes := AllCuts(cycle(n))
		for k := 1; k < 1<<(n-1); k++ {
			if sizes[2*k] <= 3 {
				near++
			}
		}
		if int64(near) != binom(n, 2) {
			t.Errorf("C_%d has %d cuts with at most 3 edges", n, near)
		}
	}
}

func TestCompleteAndTrees(t *testing.T) {
	for n := 3; n <= 10; n++ {
		if l, c := Brute(complete(n)); l != n-1 || c != n {
			t.Errorf("K_%d: minimum cut %d with %d cuts", n, l, c)
		}
	}
	rnd := rand.New(rand.NewSource(4))
	for trial := 0; trial < 100; trial++ {
		n := 2 + rnd.Intn(12)
		g := Graph{N: n}
		for v := 1; v < n; v++ {
			g.Edges = append(g.Edges, Edge{rnd.Intn(v), v})
		}
		if l, c := Brute(g); l != 1 || c != n-1 {
			t.Errorf("a tree with %d vertices: minimum cut %d with %d cuts", n, l, c)
		}
	}
}

// The minimum cut found by the randomized algorithms agrees with the flows
// and with the search on 1000 random multigraphs.
func TestRandomGraphs(t *testing.T) {
	rnd := rand.New(rand.NewSource(5))
	for trial := 0; trial < 1000; trial++ {
		n := 2 + rnd.Intn(9)
		g := randomGraph(rnd, n)
		lambda, _ := Brute(g)
		if f := MinCutFlow(g); f != lambda {
			t.Fatalf("%v: flows give %d, the search %d", g, f, lambda)
		}
		runs := int(math.Ceil(float64(binom(n, 2)) * math.Log(1e6)))
		if c := CutSize(g, Repeat(g, runs, rnd)); c != lambda {
			t.Fatalf("%v: %d runs give %d, want %d", g, runs, c, lambda)
		}
		best := -1
		for i := 0; i < runs; i++ {
			if c := CutSize(g, RandomKruskalCut(g, rnd)); best < 0 || c < best {
				best = c
			}
		}
		if best != lambda {
			t.Fatalf("%v: Kruskal gives %d, want %d", g, best, lambda)
		}
		best = -1
		ksRuns := int(math.Ceil((math.Log2(float64(n)) + 19) * math.Log(1e6)))
		for i := 0; i < ksRuns; i++ {
			if c := CutSize(g, KargerStein(g, rnd)); best < 0 || c < best {
				best = c
			}
		}
		if best != lambda {
			t.Fatalf("%v: Karger and Stein give %d, want %d", g, best, lambda)
		}
	}
}

// permutations calls f on each permutation of 0, ..., m-1.
func permutations(m int, f func([]int)) {
	p := make([]int, m)
	for i := range p {
		p[i] = i
	}
	var rec func(k int)
	rec = func(k int) {
		if k == m {
			f(p)
			return
		}
		for i := k; i < m; i++ {
			p[k], p[i] = p[i], p[k]
			rec(k + 1)
			p[k], p[i] = p[i], p[k]
		}
	}
	rec(0)
}

// Kruskal's algorithm on a uniformly random order has the law of the
// contraction algorithm: all m! orders, counted exactly.
func TestKruskalIsContraction(t *testing.T) {
	multi := Graph{N: 4, Edges: []Edge{{0, 1}, {0, 1}, {1, 2}, {2, 3}, {0, 3}, {1, 3}, {1, 3}}}
	for _, g := range []Graph{complete(4), cycle(5), multi, twoCenters(5)} {
		count := map[uint64]int64{}
		var total int64
		permutations(len(g.Edges), func(order []int) {
			side := KruskalCut(g, order)
			var mask uint64
			for v, in := range side {
				if !in {
					mask |= 1 << v
				}
			}
			count[mask]++
			total++
		})
		law := Law(g)
		if len(count) != len(law) {
			t.Fatalf("%v: %d cuts against %d", g, len(count), len(law))
		}
		for mask, p := range law {
			if big.NewRat(count[mask], total).Cmp(p) != 0 {
				t.Errorf("%v: cut %b has %d/%d, want %v", g, mask, count[mask], total, p)
			}
		}
	}
}

// Among the connected graphs with 6 vertices, exactly the 60 cycles through
// all six vertices have 15 minimum cuts.
func TestSixVertices(t *testing.T) {
	var pairs []Edge
	for u := 0; u < 6; u++ {
		for v := u + 1; v < 6; v++ {
			pairs = append(pairs, Edge{u, v})
		}
	}
	most, hits := 0, 0
	for set := 0; set < 1<<15; set++ {
		g := Graph{N: 6}
		deg := make([]int, 6)
		for i, e := range pairs {
			if set>>i&1 == 1 {
				g.Edges = append(g.Edges, e)
				deg[e.U]++
				deg[e.V]++
			}
		}
		lambda, count := Brute(g)
		if lambda == 0 {
			continue // not connected
		}
		if count == 15 {
			hits++
			if len(g.Edges) != 6 {
				t.Errorf("%v has 15 minimum cuts", g)
			}
			for _, d := range deg {
				if d != 2 {
					t.Errorf("%v has 15 minimum cuts and a vertex of degree %d", g, d)
				}
			}
		} else if count > most {
			most = count
			t.Logf("%d minimum cuts of size %d: %v", count, lambda, g.Edges)
		}
	}
	if hits != 60 || most != 9 {
		t.Errorf("%d graphs with 15 minimum cuts, and at most %d for the others", hits, most)
	}
}

func TestRuns(t *testing.T) {
	runs := func(n int, eps float64) int { return int(math.Ceil(float64(binom(n, 2)) * math.Log(1/eps))) }
	least := func(n int, eps float64) int { // the least N with (1 - 1/C(n, 2))^N <= eps
		return int(math.Ceil(math.Log(eps) / math.Log1p(-1/float64(binom(n, 2)))))
	}
	for _, c := range []struct {
		n          int
		eps        float64
		runs, best int
	}{{100, 0.01, 22796, 22794}, {50, 1e-6, 16925, 16918}} {
		if r, l := runs(c.n, c.eps), least(c.n, c.eps); r != c.runs || l != c.best {
			t.Errorf("n = %d: %d runs by the bound and %d at least", c.n, r, l)
		}
	}
	rnd := rand.New(rand.NewSource(1)) // ten runs on K_4
	small := 0
	for i := 0; i < 10; i++ {
		if CutSize(complete(4), Run(complete(4), rnd)) == 3 {
			small++
		}
	}
	if small != 8 {
		t.Errorf("ten runs on K_4 gave %d minimum cuts", small)
	}
}

func TestKarger16(t *testing.T) {
	sizes := []int{16}
	for n := 16; n > 6; {
		n = KSSize(n)
		sizes = append(sizes, n)
	}
	want := []int{16, 13, 11, 9, 8, 7, 6}
	for i := range want {
		if i >= len(sizes) || sizes[i] != want[i] {
			t.Fatalf("the sizes for 16 are %v", sizes)
		}
	}
	if d := KSDepth(16); d != 6 {
		t.Errorf("depth %d", d)
	}
	// The cost of the tree for n = 16 in Example ex:mcut-ks16: each call
	// above the bottom makes two contractions of n_d^2 steps, and each of
	// the 2^D calls at the bottom makes one run on n_D vertices.
	D := len(sizes) - 1
	cost := 0
	for d := 0; d < D; d++ {
		cost += (1 << (d + 1)) * sizes[d] * sizes[d]
	}
	cost += (1 << D) * sizes[D] * sizes[D]
	if cost != 10940 {
		t.Errorf("the tree for 16 costs %d steps", cost)
	}
	if runs := 55 * 16 * 16; runs != 14080 {
		t.Errorf("the 55 runs cost %d steps", runs)
	}
	if b := KSBound(16); math.Abs(b-0.3657) > 5e-5 {
		t.Errorf("bound %v", b)
	}
	for n := 2; n <= 200000; n++ {
		t1 := KSSize(n)
		if float64(t1) < 1+float64(n)/math.Sqrt2-1e-9 || float64(t1-1) >= 1+float64(n)/math.Sqrt2 {
			t.Fatalf("KSSize(%d) = %d", n, t1)
		}
		if n >= 7 && 2*t1*(t1-1) < n*(n-1) {
			t.Fatalf("n = %d: the survival bound is below 1/2", n)
		}
		lg := math.Log2(float64(n))
		if d := KSDepth(n); float64(d) >= 2*lg+6.09 {
			t.Fatalf("n = %d: depth %d", n, d)
		}
		if n%997 == 0 && KSBound(n) < 1/(lg+19) {
			t.Fatalf("n = %d: bound %v", n, KSBound(n))
		}
	}
}
