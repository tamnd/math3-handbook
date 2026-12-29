package walks

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func rq(a, b int64) *big.Rat { return big.NewRat(a, b) }

func powRat(x *big.Rat, e int) *big.Rat {
	p := rq(1, 1)
	for i := 0; i < e; i++ {
		p.Mul(p, x)
	}
	return p
}

func binom(n, k int) *big.Rat {
	return new(big.Rat).SetInt(new(big.Int).Binomial(int64(n), int64(k)))
}

// The values of the exercises on stars, the cube, paths, C_5 and K_n.
func TestExerciseValues(t *testing.T) {
	for n := 1; n <= 8; n++ {
		g := Star(n)
		m := int64(g.M())
		want(t, "pi(centre)", rq(int64(g.Deg(0)), 2*m), rq(1, 2))
		want(t, "pi(leaf)", rq(int64(g.Deg(1)), 2*m), rq(1, int64(2*n)))
		ret := new(big.Rat).Add(rq(1, 1), Hitting(g, 1, 0))
		want(t, "return to the centre", ret, rq(2, 1))
		ret = new(big.Rat).Add(rq(1, 1), Hitting(g, 0, 1))
		want(t, "return to a leaf", ret, rq(int64(2*n), 1))
	}
	want(t, "commute on the cube", Commute(Cube(3), 0, 7), rq(20, 1))
	for n := 2; n <= 10; n++ {
		want(t, "path commute", Commute(Path(n), 0, n-1), rq(int64(2*(n-1)*(n-1)), 1))
	}
	h := HittingTimes(Cycle(5), 0)
	for j, w := range []int64{0, 4, 6, 6, 4} {
		want(t, fmt.Sprintf("H(%d, 0) on C_5", j), h[j], rq(w, 1))
	}
	for n := 3; n <= 12; n++ {
		h := HittingTimes(Cycle(n), 0)
		for j := 0; j < n; j++ {
			want(t, "H on C_n", h[j], rq(int64(j*(n-j)), 1))
		}
		// the arc of i visited vertices grows after a mean time of i
		s := 0
		for i := 1; i <= n-1; i++ {
			s += i
		}
		wantInt(t, "cycle cover sum", s, n*(n-1)/2)
	}
	// Matthews on K_n: max H = n - 1 and the bound (n - 1) H_{n-1} is the cover time; m R_max = n - 1.
	for n := 3; n <= 9; n++ {
		g := Complete(n)
		want(t, "H on K_n", Hitting(g, 0, 1), rq(int64(n-1), 1))
		want(t, "m R on K_n", mul(rq(int64(g.M()), 1), Resistance(g, 0, 1)), rq(int64(n-1), 1))
	}
	// parallel paths: C_4 has R = 1 between opposite corners, the bound 1/(1/2 + 1/2) = 1; three internally disjoint
	// paths of 1, 2 and 3 edges give R = 1/(1 + 1/2 + 1/3) = 6/11.
	want(t, "C_4 opposite", Resistance(Cycle(4), 0, 2), rq(1, 1))
	theta := NewGraph(5, [][2]int{{0, 1}, {0, 2}, {2, 1}, {0, 3}, {3, 4}, {4, 1}})
	want(t, "theta graph", Resistance(theta, 0, 1), rq(6, 11))
	// the series and parallel figure: two edges in series, then in parallel with one edge: 2/3
	sp := NewGraph(3, [][2]int{{0, 1}, {1, 2}, {0, 2}})
	want(t, "series then parallel", Resistance(sp, 0, 2), rq(2, 3))
}

// The exact law of the Aldous-Broder tree on C_4 from 0, by the arc of visited vertices: the gambler's ruin values
// 2/3 and 3/4.
func TestAldousBroderCycle(t *testing.T) {
	half := rq(1, 2)
	// C_4 with the vertices 0, 1, 2, 3 and the walk from 0. Given the first step to 1, the walk next enters 2
	// (from 1) with probability 2/3 or 3 (from 0) with probability 1/3, by gambler's ruin on 3, 0, 1, 2 from 1.
	// After {0, 1, 2} it enters 3 from 2 with probability 3/4 (edge 03 left out) or from 0 with probability 1/4
	// (edge 23 left out). After {3, 0, 1} it enters 2 from 3 with probability 3/4 (edge 12 left out) or from 1
	// with probability 1/4 (edge 23 left out).
	miss03 := mul(rq(2, 3), rq(3, 4))
	miss23 := new(big.Rat).Add(mul(rq(2, 3), rq(1, 4)), mul(rq(1, 3), rq(1, 4)))
	miss12 := mul(rq(1, 3), rq(3, 4))
	want(t, "given 1: missing 03", miss03, rq(1, 2))
	want(t, "given 1: missing 23", miss23, rq(1, 4))
	want(t, "given 1: missing 12", miss12, rq(1, 4))
	// The first step to 3 is the mirror image: 01 with 1/2, 12 and 23 with 1/4 each. Average the two.
	want(t, "missing 03", mul(half, miss03), rq(1, 4))
	want(t, "missing 01", mul(half, miss03), rq(1, 4))
	want(t, "missing 12", new(big.Rat).Add(mul(half, miss12), mul(half, miss23)), rq(1, 4))
	want(t, "missing 23", new(big.Rat).Add(mul(half, miss23), mul(half, miss12)), rq(1, 4))
	// the gambler's ruin values on the path 0, ..., N from a: P(hit N first) = a/N
	p := Path(4)
	want(t, "ruin 2/3", HitFirst(p, 3, 0)[2], rq(2, 3))
	p = Path(5)
	want(t, "ruin 3/4", HitFirst(p, 4, 0)[3], rq(3, 4))
	law := AldousBroderLaw(Cycle(4), 0)
	for _, q := range law {
		want(t, "law", q, rq(1, 4))
	}
}

// reach returns P_j(the walk Y reaches 0 within s steps), where Y steps down with probability 1/k and up with
// probability (k - 1)/k.
func reach(j, s, k int) *big.Rat {
	dist := map[int]*big.Rat{j: rq(1, 1)}
	hit := new(big.Rat)
	if j == 0 {
		return rq(1, 1)
	}
	down, up := rq(1, int64(k)), rq(int64(k-1), int64(k))
	for step := 0; step < s; step++ {
		nd := map[int]*big.Rat{}
		for x, p := range dist {
			if nd[x-1] == nil {
				nd[x-1] = new(big.Rat)
			}
			if nd[x+1] == nil {
				nd[x+1] = new(big.Rat)
			}
			nd[x-1].Add(nd[x-1], mul(p, down))
			nd[x+1].Add(nd[x+1], mul(p, up))
		}
		if q, ok := nd[0]; ok {
			hit.Add(hit, q)
			delete(nd, 0)
		}
		dist = nd
	}
	return hit
}

// Section 5.6 and the exercise on the comparison walk: the bound of the proof of Schöning's theorem, the gambler's
// ruin value (k - 1)^(-j), and the binomial sums.
func TestSchoeningBounds(t *testing.T) {
	for _, k := range []int{3, 4, 5} {
		base := rq(int64(k), int64(2*(k-1)))
		for n := k; n <= 10; n++ {
			c := powRat(rq(1, int64(k-1)), k-3)
			total, sum := new(big.Rat), new(big.Rat)
			for j := 0; j <= n; j++ {
				q := reach(j, 3*n, k)
				lo := mul(mul(c, powRat(rq(1, int64(k-1)), j)), rq(1, int64(3*n+1)))
				if q.Cmp(lo) < 0 {
					t.Errorf("k = %d, n = %d, j = %d: %v below the bound", k, n, j, q)
				}
				if q.Cmp(powRat(rq(1, int64(k-1)), j)) > 0 {
					t.Errorf("above (k - 1)^(-j)")
				}
				w := mul(binom(n, j), powRat(rq(1, 2), n))
				total.Add(total, mul(w, q))
				sum.Add(sum, mul(w, powRat(rq(1, int64(k-1)), j)))
			}
			want(t, "binomial sum", sum, powRat(base, n))
			bound := mul(mul(c, powRat(base, n)), rq(1, int64(3*n+1)))
			if total.Cmp(bound) < 0 || total.Cmp(powRat(base, n)) > 0 {
				t.Errorf("round probability out of range")
			}
		}
		// the mode trick: Bin(m, i/m) at i is at least 1/(m + 1), for m = jk/(k - 2)
		for j := k - 2; j <= 30; j += k - 2 {
			i, m := j/(k-2), j*k/(k-2)
			r := rq(int64(i), int64(m))
			p := mul(mul(binom(m, i), powRat(r, i)), powRat(new(big.Rat).Sub(rq(1, 1), r), m-i))
			if p.Cmp(rq(1, int64(m+1))) < 0 {
				t.Errorf("mode trick fails")
			}
			if m-2*i != j || m > 3*j {
				t.Errorf("m - 2i = %d, m = %d", m-2*i, m)
			}
		}
		// the padded start j' < j + k - 2 has m' < 2j + k <= 3n when n >= k >= 4
		if k >= 4 {
			for n := k; n <= 40; n++ {
				for j := 0; j <= n; j++ {
					jp := (j + k - 3) / (k - 2) * (k - 2)
					mp := jp * k / (k - 2)
					if jp-j > k-3 || mp >= 2*j+k || mp > 3*n {
						t.Errorf("padding fails at k = %d, n = %d, j = %d", k, n, j)
					}
				}
			}
		}
		// rounds: (1 - q)^N <= exp(-qN) <= delta for N >= ln(1/delta)/q
		q, delta := 0.001, 0.01
		N := math.Ceil(math.Log(1/delta) / q)
		if math.Pow(1-q, N) > math.Exp(-q*N) || math.Exp(-q*N) > delta {
			t.Errorf("the rounds bound fails")
		}
	}
	// the exercise: P_j(Y ever reaches 0) = (k - 1)^(-j); the probabilities within s steps increase to it
	for _, k := range []int{3, 4} {
		q := reach(3, 200, k)
		near(t, "ever reach", F(q), math.Pow(float64(k-1), -3), 1e-6)
	}
}

// The 2-SAT walk on a satisfiable formula stops within 2n^2 steps with probability at least 1/2 (Markov), and the
// error after r blocks is at most 2^(-r).
func TestTwoSATBlocks(t *testing.T) {
	r := rand.New(rand.NewPCG(2026, 12))
	const n = 20
	sol := make([]bool, n)
	f := planted(n, 2, 3*n, sol, r)
	late := 0
	const runs = 4000
	for i := 0; i < runs; i++ {
		a := make([]bool, n)
		for j := range a {
			a[j] = r.IntN(2) == 1
		}
		if _, ok := WalkSAT(f, a, 2*n*n, r); !ok {
			late++
		}
	}
	if float64(late)/runs > 0.5 {
		t.Errorf("share of late runs %.3f > 1/2", float64(late)/runs)
	}
}

// The loop-erasure of @def:rwg-loop-erased, by last exits, is the path that LoopErase gets by erasing each loop at
// once.
func TestLoopEraseLastExit(t *testing.T) {
	r := rand.New(rand.NewPCG(2026, 13))
	g := Grid(4, 4)
	for run := 0; run < 2000; run++ {
		w := []int{r.IntN(16)}
		for len(w) < 2+r.IntN(40) {
			x := w[len(w)-1]
			w = append(w, g.Adj[x][r.IntN(len(g.Adj[x]))])
		}
		last := map[int]int{}
		for i, x := range w {
			last[x] = i
		}
		p := []int{w[0]}
		for x := w[0]; x != w[len(w)-1]; {
			x = w[last[x]+1]
			p = append(p, x)
		}
		if fmt.Sprint(p) != fmt.Sprint(LoopErase(w)) {
			t.Fatalf("walk %v: last exits %v, LoopErase %v", w, p, LoopErase(w))
		}
	}
}

// The exercise on recurrence: 8k + 4 edges between the l1 spheres k and k + 1 of Z^2, the sum of 1/(8k + 4), and the
// flow of Doyle and Snell in the octant of Z^3, with its divergence and its energy below 1.
func TestRecurrence(t *testing.T) {
	l1 := func(p [3]int) int {
		s := 0
		for _, c := range p {
			if c < 0 {
				c = -c
			}
			s += c
		}
		return s
	}
	for k := 0; k <= 30; k++ {
		cnt := 0
		for x := -k; x <= k; x++ {
			for y := -k; y <= k; y++ {
				if l1([3]int{x, y, 0}) != k {
					continue
				}
				for _, d := range [][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}} {
					if l1([3]int{x + d[0], y + d[1], 0}) == k+1 {
						cnt++
					}
				}
			}
		}
		wantInt(t, "edges between spheres", cnt, 8*k+4)
	}
	s := 0.0
	for k := 0; k < 1000; k++ {
		s += 1 / float64(8*k+4)
		if s < F(Harmonic(k+1))/8-1e-12 || s < math.Log(float64(k+2))/8 {
			t.Errorf("sum of 1/(8k + 4) below H_N/8 or ln(N + 1)/8")
		}
	}
	// the octant flow: from (x, y, z) at level n = x + y + z to (x + 1, y, z) flows 2(x + 1)/((n + 1)(n + 2)(n + 3))
	flow := func(c, n int) *big.Rat { return rq(int64(2*(c+1)), int64((n+1)*(n+2)*(n+3))) }
	energy := new(big.Rat)
	for n := 0; n <= 25; n++ {
		lev := new(big.Rat)
		for x := 0; x <= n; x++ {
			for y := 0; x+y <= n; y++ {
				z := n - x - y
				out := new(big.Rat).Add(new(big.Rat).Add(flow(x, n), flow(y, n)), flow(z, n))
				in := new(big.Rat)
				for _, c := range []int{x, y, z} {
					if c > 0 {
						in.Add(in, flow(c-1, n-1))
					}
				}
				if n == 0 {
					want(t, "out of the origin", out, rq(1, 1))
				} else {
					want(t, "divergence 0", out, in)
				}
				for _, c := range []int{x, y, z} {
					f := flow(c, n)
					lev.Add(lev, mul(f, f))
					if f.Cmp(rq(2, int64((n+2)*(n+3)))) > 0 {
						t.Errorf("edge flow above 2/((n + 2)(n + 3))")
					}
				}
			}
		}
		if lev.Cmp(rq(2, int64((n+2)*(n+3)))) > 0 {
			t.Errorf("level energy above max times 1")
		}
		energy.Add(energy, lev)
		want(t, "telescoping", partial(n), rq(int64(n+1), int64(n+3)))
	}
	if energy.Cmp(rq(1, 1)) >= 0 {
		t.Errorf("energy %v not below 1", energy)
	}
}

// partial returns the sum of 2/((i + 2)(i + 3)) for i = 0, ..., n, which telescopes to 1 - 2/(n + 3).
func partial(n int) *big.Rat {
	s := new(big.Rat)
	for i := 0; i <= n; i++ {
		s.Add(s, rq(2, int64((i+2)*(i+3))))
	}
	return s
}

// Section 5.5: the formula for the lollipop against the linear systems for n <= 12, and for n <= 30 the best clique
// size among the lollipops contains floor((2n + 1)/3), the size of Brightwell and Winkler.
func TestLollipopAll(t *testing.T) {
	for n := 3; n <= 12; n++ {
		for k := 2; k < n; k++ {
			g := Lollipop(k, n-k)
			want(t, "lollipop formula", Hitting(g, 0, n-1), ri(int64(LollipopHitting(k, n-k))))
			want(t, "from the junction", Hitting(g, k-1, n-1), ri(int64(LollipopHitting(k, n-k)-(k-1))))
		}
	}
	for n := 3; n <= 30; n++ {
		_, ks := BestLollipop(n)
		ok := false
		for _, k := range ks {
			ok = ok || k == (2*n+1)/3
		}
		if !ok {
			t.Errorf("n = %d: best clique sizes %v", n, ks)
		}
	}
	for _, c := range [][3]int{{6, 3, 99}, {10, 5, 475}, {20, 10, 3900}} {
		g := Lollipop(c[0], c[1])
		want(t, "junction value", Hitting(g, c[0]-1, g.N-1), ri(int64(c[2])))
	}
	// the exercise on the largest hitting times: Lol(4, 3) and Lol(5, 2) give 48 for n = 7;
	// the check of Section 5.5: the network of Section 5.4 has C(0, 4) = 16
	wantInt(t, "L(4,3)", LollipopHitting(4, 3), 48)
	wantInt(t, "L(5,2)", LollipopHitting(5, 2), 48)
	net := NewGraph(5, [][2]int{{0, 1}, {0, 2}, {1, 2}, {1, 3}, {2, 3}, {2, 4}, {3, 4}})
	want(t, "network R", Resistance(net, 0, 4), rq(8, 7))
	want(t, "network commute", Commute(net, 0, 4), rq(16, 1))
	want(t, "network without 12", Resistance(net.Without(1, 2), 0, 4), rq(13, 11))
	want(t, "C_4 neighbours", Resistance(Cycle(4), 0, 1), rq(3, 4))
	want(t, "C_4 neighbours commute", Commute(Cycle(4), 0, 1), rq(6, 1))
	// the path 0..8 inside Lol(6, 3): H(0, 8) = 64 and H(8, 0) = 64 on the path
	want(t, "path 9", Hitting(Path(9), 0, 8), rq(64, 1))
	want(t, "lollipop R", Resistance(Lollipop(6, 3), 0, 8), rq(10, 3))
}

// The run of Section 5.6: the 2-SAT walk of TestSAT. The test also runs Schöning's algorithm 200 times on one
// planted 3-CNF formula with 20 variables and 240 clauses, as a check of the code; the text does not use this run.
func TestSATExample(t *testing.T) {
	r := rand.New(rand.NewPCG(2026, 11))
	const n = 30
	sol := make([]bool, n)
	for i := range sol {
		sol[i] = r.IntN(2) == 1
	}
	f := planted(n, 2, 4*n, sol, r)
	total, most := 0, 0
	const runs = 2000
	for i := 0; i < runs; i++ {
		a := make([]bool, n)
		steps, _ := WalkSAT(f, a, 100*n*n, r)
		total += steps
		most = max(most, steps)
	}
	if s := fmt.Sprintf("%.2f %d", float64(total)/runs, most); s != "106.79 597" {
		t.Errorf("2-SAT runs: %s", s)
	}
	r2 := rand.New(rand.NewPCG(2026, 14))
	sol3 := make([]bool, 20)
	for i := range sol3 {
		sol3[i] = r2.IntN(2) == 1
	}
	g := planted(20, 3, 240, sol3, r2)
	rounds := 0
	for i := 0; i < 200; i++ {
		_, k := Schoening(g, 20, 1000000, r2)
		rounds += k
	}
	if s := fmt.Sprintf("%.2f %.1f", float64(rounds)/200, 61*math.Pow(4.0/3, 20)); s != "31.09 19235.5" {
		t.Errorf("Schoening runs: %s", s)
	}
}
