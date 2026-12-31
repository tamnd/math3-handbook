package lll

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D15/walks"
)

// The numbers of the text of D15 Chapter 8, each checked against the value that the text prints.

func bitstr(b []bool) string {
	var s strings.Builder
	for _, x := range b {
		if x {
			s.WriteByte('1')
		} else {
			s.WriteByte('0')
		}
	}
	return s.String()
}

func meanCI(sum, sq float64, n int) string {
	m := sum / float64(n)
	v := (sq - float64(n)*m*m) / float64(n-1)
	return fmt.Sprintf("%.4f +- %.4f", m, 1.96*math.Sqrt(v/float64(n)))
}

func wantStr(t *testing.T, name, got, w string) {
	t.Helper()
	if got != w {
		t.Errorf("%s = %s, want %s", name, got, w)
	}
}

func cycleAdj(n int) [][]bool {
	var e [][2]int
	for i := 0; i < n; i++ {
		e = append(e, [2]int{i, (i + 1) % n})
	}
	return Adjacency(n, e)
}

// Sections 8.1, 8.2 and 8.4: the ring of 8 clauses.
func TestNumbersRing(t *testing.T) {
	f := Ring()
	nb := f.Nbr()
	good := 0
	x := make([]bool, 16)
	for s := 0; s < 1<<16; s++ {
		for v := range x {
			x[v] = s>>v&1 == 1
		}
		if f.Satisfied(x) {
			good++
		}
	}
	wantInt(t, "satisfying assignments", good, 18464)
	// Neighbouring clauses cannot both be false, so P(no false clause) = q_empty of C_8 at p = 1/8.
	adj := cycleAdj(8)
	p := Same(8, rq(1, 8))
	q0 := Q(adj, p, 0)
	want(t, "P(satisfied)", rq(int64(good), 65536), rq(577, 2048))
	want(t, "q_empty(C8)", q0, rq(577, 2048))
	sum := new(big.Rat)
	for i := 0; i < 8; i++ {
		sum.Add(sum, Q(adj, p, 1<<i))
	}
	want(t, "sum q_i / q_empty", new(big.Rat).Quo(sum, q0), rq(956, 577))
	// The run by hand of Section 8.1: the loop of Moser and Tardos with the generator PCG(2026, 50).
	r := rand.New(rand.NewPCG(2026, 50))
	x = make([]bool, 16)
	for v := range x {
		x[v] = r.IntN(2) == 1
	}
	wantStr(t, "start", bitstr(x), "1000000110000100")
	var redrawn []string
	for {
		c := -1
		for d := range f.Clauses {
			if f.False(d, x) {
				c = d
				break
			}
		}
		if c < 0 {
			break
		}
		for _, l := range f.Clauses[c] {
			x[Var(l)] = r.IntN(2) == 1
		}
		redrawn = append(redrawn, fmt.Sprint(c+1))
	}
	wantStr(t, "redrawn clauses", strings.Join(redrawn, " "), "1 2 5 5")
	wantStr(t, "end", bitstr(x), "1111000111000100")
	// Fix on the same bits: the same clauses, the log of 18 bits, and the decoding.
	s, bits := runFix(f, nb, rand.New(rand.NewPCG(2026, 50)), 0)
	wantStr(t, "Fix calls", fmt.Sprint(s.Calls), "[0 1 4 4]")
	wantStr(t, "Fix log", bitstr(s.Log), "110100000110100000")
	wantStr(t, "Fix end", bitstr(s.X), "1111000111000100")
	// The run stopped right after the fourth call, and its decoding.
	st, _ := runFix(f, nb, rand.New(rand.NewPCG(2026, 50)), 4)
	wantStr(t, "stopped log", bitstr(st.Log), "1101000001101")
	calls, back, ok := Decode(f, nb, st.B, 4, st.Log, st.X)
	if !ok || fmt.Sprint(calls) != "[0 1 4 4]" || bitstr(back) != bitstr(bits) {
		t.Fatal("decoding of the run of seed 50")
	}
	wantStr(t, "start from decoding", bitstr(back[:16]), "1000000110000100")
	wantStr(t, "drawn bits", bitstr(back[16:]), "111110100110")
	// The mean number of resamplings over 10^5 runs.
	r = rand.New(rand.NewPCG(2026, 81))
	sm, sq := 0.0, 0.0
	zero := 0
	const runs = 100000
	for i := 0; i < runs; i++ {
		_, k := MoserTardos(f, r)
		sm += float64(k)
		sq += float64(k * k)
		if k == 0 {
			zero++
		}
	}
	wantStr(t, "MT mean on the ring", meanCI(sm, sq, runs), "1.6541 +- 0.0104")
	wantInt(t, "runs with no resampling", zero, 28243)
}

// Sections 8.2 and 8.4: a formula with k = 10.
func TestNumbersK10(t *testing.T) {
	r := rand.New(rand.NewPCG(2026, 10))
	n, m, k, d := 1200, 1024, 10, 127
	f := RandomCNF(n, m, k, d, r)
	nb := f.Nbr()
	most := 0
	for _, l := range nb {
		most = max(most, len(l))
	}
	wantInt(t, "largest list", most, 110)
	s, bits := runFix(f, nb, rand.New(rand.NewPCG(2026, 105)), 0)
	wantInt(t, "B", s.B, 7)
	wantInt(t, "calls", len(s.Calls), 2)
	wantInt(t, "log", len(s.Log), 1026)
	wantInt(t, "bits read", len(bits), 1220)
	sm, sq := 0.0, 0.0
	const runs = 10000
	rr := rand.New(rand.NewPCG(2026, 11))
	for i := 0; i < runs; i++ {
		s, _ := runFix(f, nb, rr, 0)
		c := float64(len(s.Calls))
		sm += c
		sq += c * c
	}
	wantStr(t, "mean calls", meanCI(sm, sq, runs), "1.0383 +- 0.0202")
	// The bound of D4: the largest d with e(d + 1) <= 2^10.
	wantInt(t, "largest d of D4", int(math.Floor(1024/math.E-1)), 375)
}

func chi2(counts map[string]int, cells, runs int) float64 {
	e := float64(runs) / float64(cells)
	c := 0.0
	for _, o := range counts {
		c += (float64(o) - e) * (float64(o) - e) / e
	}
	return c + float64(cells-len(counts))*e
}

// Section 8.7 and its exercise: partial rejection sampling of sink-free orientations, 10^5 runs.
func TestNumbersSinkSim(t *testing.T) {
	for _, g := range []struct {
		name  string
		n     int
		edges [][2]int
		w     string
	}{
		{"K4", 4, k4(), "32 of 32, counts 2989 to 3224, chi2 29.5, rounds 0.9981 +- 0.0088, events 0.9981 +- 0.0088"},
		{"cube", 8, cube(), "962 of 962, counts 76 to 134, chi2 1008.3, rounds 1.9049 +- 0.0122, events 2.3184 +- 0.0152"},
	} {
		in := SinkFree(g.n, g.edges)
		none, _ := SinkCounts(g.n, g.edges)
		r := rand.New(rand.NewPCG(2026, 8))
		const runs = 100000
		counts := map[string]int{}
		sr, qr, se, qe := 0.0, 0.0, 0.0, 0.0
		for i := 0; i < runs; i++ {
			x, rounds, ev := PRS(in, r)
			if len(Sinks(g.n, g.edges, x)) != 0 {
				t.Fatal("a sink")
			}
			counts[fmt.Sprint(x)]++
			sr += float64(rounds)
			qr += float64(rounds * rounds)
			se += float64(ev)
			qe += float64(ev * ev)
		}
		lo, hi := runs, 0
		for _, c := range counts {
			lo, hi = min(lo, c), max(hi, c)
		}
		got := fmt.Sprintf("%d of %d, counts %d to %d, chi2 %.1f, rounds %s, events %s", len(counts), none, lo, hi,
			chi2(counts, none, runs), meanCI(sr, qr, runs), meanCI(se, qe, runs))
		wantStr(t, g.name, got, g.w)
	}
}

// Section 8.7: the bound of Kolipaka and Szegedy, p/(p_c - p) times the number of events, against the exact mean.
func TestNumbersSinkBounds(t *testing.T) {
	pc := rq(4, 27) // (d-1)^(d-1)/d^d for d = 3
	p := rq(1, 8)
	gap := new(big.Rat).Sub(pc, p)
	per := new(big.Rat).Quo(p, gap)
	want(t, "p/(pc - p)", per, rq(27, 5))
	want(t, "cube bound", new(big.Rat).Mul(per, rq(8, 1)), rq(216, 5))
	want(t, "K4 bound", new(big.Rat).Mul(per, rq(4, 1)), rq(108, 5))
	want(t, "cube q_empty", rq(962, 4096), rq(481, 2048))
	want(t, "cube mean", new(big.Rat).Quo(rq(8*279, 4096), rq(962, 4096)), rq(1116, 481))
	// The cycles C_n have 2 sink-free orientations, the star K_{1,3} none.
	for n := 3; n <= 10; n++ {
		var e [][2]int
		for i := 0; i < n; i++ {
			e = append(e, [2]int{i, (i + 1) % n})
		}
		none, _ := SinkCounts(n, e)
		wantInt(t, fmt.Sprintf("C_%d", n), none, 2)
	}
	none, _ := SinkCounts(4, [][2]int{{0, 1}, {0, 2}, {0, 3}})
	wantInt(t, "K_{1,3}", none, 0)
}

// Exercise: a graph has a sink-free orientation exactly when no component is a tree; all graphs with at most 6
// vertices.
func TestNumbersSinkFreeExists(t *testing.T) {
	for n := 1; n <= 6; n++ {
		for _, g := range walks.Graphs(n) {
			edges := g.Edges()
			none, _ := SinkCounts(n, edges)
			// a component is a tree when it has one edge less than vertices; an isolated vertex is a tree too, but
			// Sinks counts only vertices with an edge, as the exercise does
			comp := make([]int, n)
			for i := range comp {
				comp[i] = -1
			}
			c := 0
			for s := 0; s < n; s++ {
				if comp[s] >= 0 {
					continue
				}
				stack := []int{s}
				comp[s] = c
				for len(stack) > 0 {
					u := stack[len(stack)-1]
					stack = stack[:len(stack)-1]
					for _, v := range g.Adj[u] {
						if comp[v] < 0 {
							comp[v] = c
							stack = append(stack, v)
						}
					}
				}
				c++
			}
			vs, es := make([]int, c), make([]int, c)
			for v := 0; v < n; v++ {
				vs[comp[v]]++
			}
			for _, e := range edges {
				es[comp[e[0]]]++
			}
			tree := false
			for i := 0; i < c; i++ {
				if vs[i] >= 2 && es[i] == vs[i]-1 {
					tree = true
				}
			}
			if (none > 0) == tree {
				t.Fatalf("n = %d, edges %v: %d sink-free orientations", n, edges, none)
			}
		}
	}
}

// Exercise: Algorithm 7 of Guo, Jerrum and Liu with lambda = 1 on the path with 3 vertices, and the rule that
// resamples no boundary.
func TestNumbersHardCore(t *testing.T) {
	edges := [][2]int{{0, 1}, {1, 2}}
	adj := Adjacency(3, edges)
	bad := func(x []int, boundary bool) ([]int, int) {
		in := make([]bool, 3)
		for _, e := range edges {
			if x[e[0]] == 1 && x[e[1]] == 1 {
				in[e[0]], in[e[1]] = true, true
			}
		}
		res := append([]bool(nil), in...)
		if boundary {
			for v := 0; v < 3; v++ {
				for u := 0; u < 3; u++ {
					if in[u] && adj[u][v] {
						res[v] = true
					}
				}
			}
		}
		var vs []int
		for v, b := range res {
			if b {
				vs = append(vs, v)
			}
		}
		return vs, len(vs)
	}
	dom := []int{2, 2, 2}
	for _, c := range []struct {
		boundary bool
		w        string
	}{
		{true, "[0 0 0]:1/5 [1 0 0]:1/5 [0 1 0]:1/5 [0 0 1]:1/5 [1 0 1]:1/5 rounds 3/5"},
		{false, "[0 0 0]:5/21 [1 0 0]:4/21 [0 1 0]:5/21 [0 0 1]:4/21 [1 0 1]:1/7 rounds 11/21"},
	} {
		law, rounds, _ := Exact(dom, func(x []int) ([]int, int) { return bad(x, c.boundary) })
		var parts []string
		for s, p := range law {
			if p.Sign() != 0 {
				parts = append(parts, fmt.Sprintf("%v:%v", Values(dom, s), p))
			}
		}
		wantStr(t, fmt.Sprint("boundary ", c.boundary), strings.Join(parts, " ")+" rounds "+rounds.RatString(), c.w)
	}
}

// Section 8.5: the polynomials q_empty of the triangle, the path P_3 and the cycle C_4, and their first zeros.
func TestNumbersShearer(t *testing.T) {
	k3 := Adjacency(3, [][2]int{{0, 1}, {1, 2}, {0, 2}})
	p3 := Adjacency(3, [][2]int{{0, 1}, {1, 2}})
	c4 := cycleAdj(4)
	// At p = 1/10: 1 - 3p, 1 - 3p + p^2 and 1 - 4p + 2p^2.
	want(t, "K3", Q(k3, Same(3, rq(1, 10)), 0), rq(7, 10))
	want(t, "P3", Q(p3, Same(3, rq(1, 10)), 0), rq(71, 100))
	want(t, "C4", Q(c4, Same(4, rq(1, 10)), 0), rq(62, 100))
	// The triangle with any weights: q_empty = 1 - p1 - p2 - p3 and q_i = p_i.
	pw := []*big.Rat{rq(1, 5), rq(1, 3), rq(1, 4)}
	want(t, "K3 weights", Q(k3, pw, 0), rq(13, 60))
	for i := 0; i < 3; i++ {
		want(t, "K3 q_i", Q(k3, pw, 1<<i), pw[i])
	}
	// Just below the zero every q_I is positive, just above q_empty is negative.
	for _, g := range []struct {
		name string
		adj  [][]bool
		root float64
	}{{"K3", k3, 1.0 / 3}, {"P3", p3, (3 - math.Sqrt(5)) / 2}, {"C4", c4, 1 - 1/math.Sqrt(2)}} {
		n := len(g.adj)
		for _, delta := range []float64{-1e-6, 1e-6} {
			ps := Same(n, new(big.Rat).SetFloat64(g.root+delta))
			pos := true
			for mask := 0; mask < 1<<n; mask++ {
				if Independent(g.adj, mask) && Q(g.adj, ps, mask).Sign() <= 0 {
					pos = false
				}
			}
			if pos != (delta < 0) {
				t.Errorf("%s: wrong sign at %g", g.name, delta)
			}
		}
	}
	wantStr(t, "numbers", fmt.Sprintf("%.4f %.4f %.4f %.4f", (3-math.Sqrt(5))/2, 1-1/math.Sqrt(2), 1/(3*math.E), 4.0/27),
		"0.3820 0.2929 0.1226 0.1481")
	wantStr(t, "ring LLL", fmt.Sprintf("%.3f %.3f %.4f %.4f", 3*math.E/8, 4.0/27, math.Pow(2.0/3, 8), 577.0/2048),
		"1.019 0.148 0.0390 0.2817")
}

// Sections 8.3 and the exercises: sums and binomial bounds.
func TestNumbersCounting(t *testing.T) {
	for n := 1; n <= 40; n++ {
		sum := new(big.Int)
		for j := 0; j < n; j++ {
			sum.Add(sum, new(big.Int).Lsh(big.NewInt(int64(j)), uint(j)))
		}
		w := new(big.Int).Lsh(big.NewInt(int64(n-2)), uint(n))
		w.Add(w, big.NewInt(2))
		if sum.Cmp(w) != 0 {
			t.Fatalf("sum of j 2^j at N = %d", n)
		}
	}
	for m := 1; m <= 300; m++ {
		c := new(big.Int).Binomial(int64(2*m), int64(m))
		l := new(big.Int).Mul(c, c)
		l.Mul(l, big.NewInt(int64(3*m+1)))
		if l.Cmp(new(big.Int).Lsh(big.NewInt(1), uint(4*m))) > 0 {
			t.Fatalf("C(2M, M)^2 (3M + 1) > 16^M at M = %d", m)
		}
		// Esperet and Parreau: the words with t zeros and at most t ones number C(2t + 1, t) <= 4^t.
		s := new(big.Int)
		for j := 0; j <= m; j++ {
			s.Add(s, new(big.Int).Binomial(int64(m+j), int64(j)))
		}
		if s.Cmp(new(big.Int).Binomial(int64(2*m+1), int64(m))) != 0 || s.Cmp(new(big.Int).Lsh(big.NewInt(1), uint(2*m))) > 0 {
			t.Fatalf("the count of words at t = %d", m)
		}
	}
}

// The data of the figure d15-alll-prs: a run of partial rejection sampling on the cube with two rounds and at
// least two sinks at the start.
func TestFigurePRS(t *testing.T) {
	g := cube()
	in := SinkFree(8, g)
	for seed := uint64(1); seed <= 200; seed++ {
		r := rand.New(rand.NewPCG(2026, seed))
		x := make([]int, len(g))
		for i := range x {
			x[i] = r.IntN(2)
		}
		first := Sinks(8, g, x)
		var lines []string
		for round := 0; ; round++ {
			vars, bad := in.Resample(x)
			lines = append(lines, fmt.Sprintf("round %d: x %v sinks %v redraw %v", round, x, Sinks(8, g, x), vars))
			if bad == 0 {
				break
			}
			for _, i := range vars {
				x[i] = r.IntN(2)
			}
		}
		if len(lines) == 3 && len(first) >= 2 {
			t.Logf("seed %d: edges %v", seed, g)
			for _, l := range lines {
				t.Logf("  %s", l)
			}
			wantInt(t, "seed", int(seed), 13)
			wantStr(t, "rounds", strings.Join(lines, "; "),
				"round 0: x [0 1 0 0 0 0 0 1 1 1 1 1] sinks [3 4] redraw [2 3 5 7 8 9]; "+
					"round 1: x [0 1 1 0 0 0 0 0 1 0 1 1] sinks [6] redraw [6 9 11]; "+
					"round 2: x [0 1 1 0 0 0 0 0 1 1 1 1] sinks [] redraw []")
			return
		}
	}
}
