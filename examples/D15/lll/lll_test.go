package lll

import (
	"fmt"
	"math/big"
	"math/rand/v2"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/D15/walks"
)

func rq(a, b int64) *big.Rat { return big.NewRat(a, b) }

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

// runFix runs Fix on f with the bits of r, and returns the run and the bits that it read.
func runFix(f *CNF, nb [][]int, r *rand.Rand, limit int) (*Fixer, []bool) {
	next, read := BitSource(r)
	s := NewFixer(f, nb, next)
	s.Limit = limit
	s.Solve()
	return s, *read
}

// checkDecode reruns the run with the bits read and every limit t <= T, and checks the decoding and the length
// of the log against m + t(k-1) - 1 when the lists Γ[C] have at most 2^{k-3} clauses.
func checkDecode(t *testing.T, f *CNF, nb [][]int, bits []bool, calls, k int, all bool) {
	t.Helper()
	m := len(f.Clauses)
	for lim := 1; lim <= calls; lim++ {
		if !all && lim != calls {
			continue
		}
		s := NewFixer(f, nb, FromBits(bits))
		s.Limit = lim
		s.Solve()
		got, r, ok := Decode(f, s.Nbr, s.B, lim, s.Log, s.X)
		if !ok {
			t.Fatalf("decode failed at t = %d", lim)
		}
		used := f.N + lim*k
		for i := 0; i < used; i++ {
			if r[i] != bits[i] {
				t.Fatalf("bit %d differs at t = %d", i, lim)
			}
		}
		for i := range got {
			if got[i] != s.Calls[i] {
				t.Fatalf("call %d differs at t = %d", i, lim)
			}
		}
		if s.B <= k-3 && len(s.Log) > m+lim*(k-1)-1 {
			t.Fatalf("log of %d bits, more than m + t(k-1) - 1 = %d", len(s.Log), m+lim*(k-1)-1)
		}
	}
}

// Section 8.1: the ring of 8 clauses.
func TestRing(t *testing.T) {
	f := Ring()
	nb := f.Nbr()
	for c := range nb {
		wantInt(t, "|Γ[C]|", len(nb[c]), 3)
	}
	s := NewFixer(f, nil, nil)
	wantInt(t, "B", s.B, 2)
	for seed := uint64(1); seed <= 2000; seed++ {
		s, bits := runFix(f, nb, rand.New(rand.NewPCG(2026, seed)), 0)
		if !f.Satisfied(s.X) {
			t.Fatal("Fix returned a false clause")
		}
		checkDecode(t, f, nb, bits, len(s.Calls), 3, true)
	}
}

// fixRandom holds the totals over the 1000 runs for each k that the text prints.
var fixRandom = map[int]string{
	6:  "n = 576, m = 64, calls 1037, root calls 985, largest T 6",
	7:  "n = 627, m = 128, calls 1053, root calls 995, largest T 6",
	8:  "n = 819, m = 256, calls 1022, root calls 952, largest T 6",
	9:  "n = 987, m = 512, calls 1008, root calls 962, largest T 6",
	10: "n = 1219, m = 1024, calls 1024, root calls 966, largest T 5",
}

// fixMean holds the mean number of calls per run with the half-width of its 95% interval.
var fixMean = map[int]string{
	6:  "1.0370 +- 0.0661",
	7:  "1.0530 +- 0.0652",
	8:  "1.0220 +- 0.0660",
	9:  "1.0080 +- 0.0645",
	10: "1.0240 +- 0.0652",
}

// Section 8.4: Fix on 1000 random formulas for each k = 6, ..., 10 in which each clause meets at most 2^{k-3} - 1
// others.
func TestFixRandom(t *testing.T) {
	start := time.Now()
	r := rand.New(rand.NewPCG(2026, 84))
	for k := 6; k <= 10; k++ {
		d := 1<<(k-3) - 1
		m := 1 << k
		n := k * k * m / (d * 2 / 3)
		calls, maxT, roots := 0, 0, 0
		sq := 0.0
		for i := 0; i < 1000; i++ {
			f := RandomCNF(n, m, k, d, r)
			if f == nil {
				t.Fatalf("k = %d: no formula", k)
			}
			nb := f.Nbr()
			s, bits := runFix(f, nb, r, 0)
			for _, l := range s.Nbr {
				if len(l) > 1<<(k-3) {
					t.Fatal("a list Γ[C] is too long")
				}
			}
			if !f.Satisfied(s.X) {
				t.Fatal("Fix returned a false clause")
			}
			T := len(s.Calls)
			if T > 0 {
				checkDecode(t, f, nb, bits, T, k, i < 20)
			}
			calls += T
			sq += float64(T * T)
			maxT = max(maxT, T)
			roots += countRoots(s)
		}
		got := fmt.Sprintf("n = %d, m = %d, calls %d, root calls %d, largest T %d", n, m, calls, roots, maxT)
		t.Logf("k = %d: %s", k, got)
		if got != fixRandom[k] {
			t.Errorf("k = %d: %s, want %s", k, got, fixRandom[k])
		}
		mean := meanCI(float64(calls), sq, 1000)
		t.Logf("k = %d: mean T %s", k, mean)
		if mean != fixMean[k] {
			t.Errorf("k = %d: mean T %s, want %s", k, mean, fixMean[k])
		}
	}
	t.Logf("time %v", time.Since(start))
}

// countRoots returns the number of root calls of a finished run: the calls on a clause i made by Solve.
func countRoots(s *Fixer) int {
	m := len(s.F.Clauses)
	pos, roots := 0, 0
	var skip func()
	skip = func() {
		for {
			bit := s.Log[pos]
			pos++
			if !bit {
				return
			}
			pos += s.B
			skip()
		}
	}
	for c := 0; c < m; c++ {
		bit := s.Log[pos]
		pos++
		if bit {
			roots++
			skip()
		}
	}
	return roots
}

func k4() [][2]int { return [][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}} }

func c4() [][2]int { return [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}} }

func cube() [][2]int {
	var e [][2]int
	for v := 0; v < 8; v++ {
		for b := 1; b < 8; b <<= 1 {
			if v&b == 0 {
				e = append(e, [2]int{v, v | b})
			}
		}
	}
	return e
}

// Sections 8.6 and 8.7: the counts of sink-free orientations and Shearer's numbers.
func TestSinkFreeCounts(t *testing.T) {
	for _, g := range []struct {
		name  string
		n     int
		edges [][2]int
		none  int
		z1    int
	}{{"K4", 4, k4(), 32, 32}, {"C4", 4, c4(), 2, 12}, {"cube", 8, cube(), 962, 2232}} {
		none, only := SinkCounts(g.n, g.edges)
		m := len(g.edges)
		t.Logf("%s: %d sink-free of %d, only-sink counts %v", g.name, none, 1<<m, only)
		wantInt(t, g.name+" sink-free", none, g.none)
		// The dependency graph of the sinks is the graph itself; check q_empty and q_v against the counts.
		adj := Adjacency(g.n, g.edges)
		p := make([]*big.Rat, g.n)
		for v := range p {
			deg := 0
			for _, e := range g.edges {
				if e[0] == v || e[1] == v {
					deg++
				}
			}
			p[v] = rq(1, 1<<deg)
		}
		want(t, g.name+" q_empty", Q(adj, p, 0), rq(int64(none), 1<<m))
		sum := new(big.Rat)
		for v := 0; v < g.n; v++ {
			qv := Q(adj, p, 1<<v)
			want(t, g.name+" q_v", qv, rq(int64(only[v]), 1<<m))
			sum.Add(sum, qv)
		}
		et := new(big.Rat).Quo(sum, Q(adj, p, 0))
		t.Logf("%s: mean resampled events by Theorem 13 of GJL: %v", g.name, et)
		z1 := 0
		for _, c := range only {
			z1 += c
		}
		wantInt(t, g.name+" Z1", z1, g.z1)
		want(t, g.name+" Z1/Z0", et, rq(int64(z1), int64(none)))
	}
}

// Section 8.6: the exact law of partial rejection sampling.
func TestPRSLaw(t *testing.T) {
	for _, g := range []struct {
		name           string
		n              int
		edges          [][2]int
		rounds, events *big.Rat
	}{{"K4", 4, k4(), rq(1, 1), rq(1, 1)}, {"C4", 4, c4(), rq(27, 5), rq(6, 1)}} {
		in := SinkFree(g.n, g.edges)
		law, rounds, events := Exact(in.Dom, in.Resample)
		none, _ := SinkCounts(g.n, g.edges)
		for s, pr := range law {
			x := Values(in.Dom, s)
			w := new(big.Rat)
			if len(Sinks(g.n, g.edges, x)) == 0 {
				w = rq(1, int64(none))
			}
			want(t, g.name+" law", pr, w)
		}
		t.Logf("%s: mean rounds %v, mean resampled events %v", g.name, rounds, events)
		want(t, g.name+" mean rounds", rounds, g.rounds)
		want(t, g.name+" mean events", events, g.events)
	}
	// Two events that share a variable and can both happen: A1 = {X1 = 1}, A2 = {X1 = 1, X2 = 1}.
	in := &Instance{Dom: []int{2, 2}, Vars: [][]int{{0}, {0, 1}}}
	in.Occurs = func(j int, x []int) bool {
		if j == 0 {
			return x[0] == 1
		}
		return x[0] == 1 && x[1] == 1
	}
	law, _, _ := Exact(in.Dom, in.Resample)
	t.Logf("not extremal: law %v", law)
	want(t, "P(X1 = 0, X2 = 0)", law[0], rq(2, 3))
	want(t, "P(X1 = 0, X2 = 1)", law[2], rq(1, 3))
}

// Section 8.7: cycle popping and the matrix-tree count on all graphs with at most 6 vertices, up to isomorphism,
// with every root.
func TestPoppingTrees(t *testing.T) {
	start := time.Now()
	graphs := 0
	for n := 1; n <= 6; n++ {
		for _, g := range walks.Graphs(n) {
			graphs++
			for root := 0; root < n; root++ {
				a := &Arrows{Adj: g.Adj, Root: root}
				got := a.Acyclic()
				w := 0
				if g.Connected() {
					w = int(walks.TreeCount(g).Int64())
				}
				if got != w {
					t.Fatalf("n = %d, root %d: %d acyclic, %d trees", n, root, got, w)
				}
			}
		}
	}
	t.Logf("%d graphs, time %v", graphs, time.Since(start))
	// The exact law of popping on the connected graphs with at most 4 vertices: uniform on the trees.
	for n := 2; n <= 4; n++ {
		for _, g := range walks.ConnectedGraphs(n) {
			a := &Arrows{Adj: g.Adj, Root: 0}
			dom, res := a.Popping()
			law, rounds, pops := Exact(dom, res)
			trees := walks.TreeCount(g).Int64()
			for s, pr := range law {
				w := new(big.Rat)
				if len(a.Cycles(Values(dom, s))) == 0 {
					w = rq(1, trees)
				}
				want(t, "popping law", pr, w)
			}
			t.Logf("n = %d, m = %d: %d trees, mean rounds %v, mean pops %v", n, g.M(), trees, rounds, pops)
		}
	}
}

// Section 8.7: Wilson's algorithm and partial rejection sampling on the same stacks give the same tree and pop
// the same number of arrows at each vertex.
func TestWilsonIsPRS(t *testing.T) {
	r := rand.New(rand.NewPCG(2026, 87))
	runs := 0
	for n := 2; n <= 7; n++ {
		for i := 0; i < 300; i++ {
			g := walks.NewGraph(n, nil)
			for u := 0; u < n; u++ {
				for v := u + 1; v < n; v++ {
					if r.IntN(2) == 0 {
						g.AddEdge(u, v)
					}
				}
			}
			if !g.Connected() {
				continue
			}
			a := &Arrows{Adj: g.Adj, Root: r.IntN(n)}
			s := RandomStacks(a, 400, r)
			t1, p1, ok1 := WilsonStacks(a, s)
			t2, p2, _, ok2 := PopRounds(a, s)
			if !ok1 || !ok2 {
				continue
			}
			runs++
			for x := range t1 {
				if x != a.Root && (t1[x] != t2[x] || p1[x] != p2[x]) {
					t.Fatalf("n = %d: the trees or the pops differ at %d", n, x)
				}
			}
		}
	}
	t.Logf("%d runs agree", runs)
}
