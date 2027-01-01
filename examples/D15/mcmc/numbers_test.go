package mcmc

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"strings"
	"testing"
)

// The numbers of the text of D15 Chapter 9, each checked against the value that the text prints.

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

func colStr(x []int) string {
	var s strings.Builder
	for _, c := range x {
		s.WriteByte(byte('a' + c))
	}
	return s.String()
}

// mix returns t_mix(eps) from the given starts, with the largest distances at t and t - 1, by doubling the
// horizon until the mixing time is found.
func mix(c *Chain, starts []int, pi []*big.Rat, eps *big.Rat) (int, *big.Rat, *big.Rat) {
	for tmax := 32; tmax <= 1<<14; tmax *= 2 {
		if t, d, p := c.MixingTime(starts, pi, eps, tmax); t >= 0 {
			return t, d, p
		}
	}
	panic("no mixing time found")
}

func dec(r *big.Rat, k int) string { return r.FloatString(k) }

func wantInt(t *testing.T, name string, got, w int) {
	t.Helper()
	if got != w {
		t.Errorf("%s = %d, want %d", name, got, w)
	}
}

// Section 9.1: a run of 20 steps on the 3-colourings of C_5.
func TestNumbersOpening(t *testing.T) {
	g := Cycle(5)
	x := []int{0, 1, 0, 1, 2}
	rng := rand.New(rand.NewPCG(2026, 90))
	seen := map[string]bool{colStr(x): true}
	w := Winding(x)
	var steps []string
	for s := 0; s < 20; s++ {
		v := rng.IntN(5)
		a := Allowed(g, 3, x, v)
		x[v] = a[rng.IntN(len(a))]
		seen[colStr(x)] = true
		steps = append(steps, fmt.Sprintf("%d:%s", v, colStr(x)))
		if Winding(x) != w {
			t.Fatalf("winding changed")
		}
	}
	t.Logf("start ababc, winding %d; steps %s; distinct %d", w, strings.Join(steps, " "), len(seen))
	wantInt(t, "distinct colourings", len(seen), 3)
	wantStr(t, "last colouring", colStr(x), "acabc")
}

// Section 9.2: the Metropolis chain on 1, ..., 6 with weights 1 to 6.
func TestNumbersMetropolis(t *testing.T) {
	w := make([]*big.Rat, 6)
	pi := make([]*big.Rat, 6)
	for i := range w {
		w[i] = big.NewRat(int64(i+1), 1)
		pi[i] = big.NewRat(int64(i+1), 21)
	}
	c := Metropolis(Path(6), 2, w)
	if !c.Stationary(pi) || !c.DetailedBalance(pi) || !c.Irreducible() {
		t.Fatalf("Metropolis")
	}
	for i := 0; i < 6; i++ {
		var row []string
		for j := 0; j < 6; j++ {
			row = append(row, c.P(i, j).RatString())
		}
		t.Logf("row %d: %s", i+1, strings.Join(row, " "))
	}
	tm, d, p := mix(c, []int{0, 1, 2, 3, 4, 5}, pi, big.NewRat(1, 4))
	t.Logf("t_mix(1/4) = %d, d = %s, d(t-1) = %s", tm, dec(d, 4), dec(p, 4))
	wantInt(t, "t_mix", tm, 9)
	wantStr(t, "d(9)", dec(d, 4), "0.2351")
	wantStr(t, "d(8)", dec(p, 4), "0.2751")
	for _, s := range []int{0, 5} {
		ds := c.Distances(s, pi, 12)
		var out []string
		for _, v := range ds {
			out = append(out, dec(v, 4))
		}
		t.Logf("from %d: %s", s+1, strings.Join(out, " "))
	}
}

// Sections 9.3 and 9.4 and the Compute exercise: exact mixing times of the colourings of cycles.
func TestNumbersCycleMixing(t *testing.T) {
	for _, cs := range []struct{ n, q, states, tmix, bound int }{{6, 5, 4100, 17, 58}, {6, 4, 732, 21, 0}, {5, 5, 1020, 13, 45}} {
		g := Cycle(cs.n)
		st := Colourings(g, cs.q, true)
		c := GlauberColouring(g, cs.q, st)
		starts := OrbitStarts(st, cs.q, Dihedral(cs.n))
		pi := Uniform(len(st))
		tm, d, p := mix(c, starts, pi, big.NewRat(1, 4))
		bound := "outside the theorem"
		if cs.q > 4 {
			a := float64(cs.q-2) / float64(cs.q-4) * float64(cs.n) * math.Log(4*float64(cs.n))
			bound = fmt.Sprintf("%.3f, ceiling %d", a, int(math.Ceil(a)))
			wantInt(t, "bound", int(math.Ceil(a)), cs.bound)
		}
		var worst []string
		for _, s := range starts {
			ds := c.Distances(s, pi, tm)
			worst = append(worst, colStr(st[s])+"="+dec(ds[tm], 4))
		}
		t.Logf("C_%d, q = %d: %d states, %d orbits, t_mix(1/4) = %d, d = %s, d(t-1) = %s; bound %s",
			cs.n, cs.q, len(st), len(starts), tm, dec(d, 4), dec(p, 4), bound)
		t.Logf("  distances at t_mix: %s", strings.Join(worst, " "))
		wantInt(t, "states", len(st), cs.states)
		wantInt(t, "t_mix", tm, cs.tmix)
	}
}

// The Compute exercise, the part by simulation: the chance that vertex 0 keeps its first colour at time t.
func TestNumbersComputeSimulation(t *testing.T) {
	g := Cycle(5)
	const q = 5
	st := Colourings(g, q, true)
	c := GlauberColouring(g, q, st)
	index := map[int]int{}
	for i, x := range st {
		index[Code(x, q)] = i
	}
	x0 := []int{0, 1, 2, 3, 4}
	wantExact := map[int]string{5: "0.5350", 10: "0.3539", 20: "0.2379"}
	for _, steps := range []int{5, 10, 20} {
		law := c.Law(index[Code(x0, q)], steps)
		exact := new(big.Rat)
		for i, x := range st {
			if x[0] == x0[0] {
				exact.Add(exact, law[i])
			}
		}
		rng := rand.New(rand.NewPCG(2026, 95))
		const runs = 100000
		hit := 0
		for r := 0; r < runs; r++ {
			x := append([]int(nil), x0...)
			for s := 0; s < steps; s++ {
				v := rng.IntN(5)
				a := Allowed(g, q, x, v)
				x[v] = a[rng.IntN(len(a))]
			}
			if x[0] == x0[0] {
				hit++
			}
		}
		f := float64(hit)
		t.Logf("t = %d: exact %s; simulated %s with %d runs", steps, dec(exact, 4), meanCI(f, f, runs), runs)
		wantStr(t, "exact", dec(exact, 4), wantExact[steps])
	}
}

// Section 9.5 and its exercise: the hardcore model on the path with 3 vertices.
func TestNumbersHardcoreP3(t *testing.T) {
	g := Path(3)
	sets := IndependentSets(g)
	names := map[int]string{0: "{}", 1: "{1}", 2: "{2}", 4: "{3}", 5: "{1,3}"}
	wantMix := []int{8, 5}
	for li, lam := range []*big.Rat{big.NewRat(1, 1), big.NewRat(1, 2)} {
		law, z := HardcoreLaw(sets, lam)
		c := GlauberHardcore(g, sets, lam)
		t.Logf("lambda = %s: Z = %s", lam.RatString(), z.RatString())
		for i, m := range sets {
			var row []string
			for j := range sets {
				row = append(row, c.P(i, j).RatString())
			}
			t.Logf("  %s: pi %s; row %s", names[m], law[i].RatString(), strings.Join(row, " "))
		}
		var all []int
		for i := range sets {
			all = append(all, i)
		}
		tm, d, p := mix(c, all, law, big.NewRat(1, 4))
		t.Logf("  t_mix(1/4) = %d, d = %s, d(t-1) = %s", tm, dec(d, 4), dec(p, 4))
		wantInt(t, "t_mix", tm, wantMix[li])
	}
	b := 9 * math.Log(12)
	t.Logf("bound 9 ln 12 = %.4f", b)
	if int(math.Ceil(b)) != 23 {
		t.Errorf("bound")
	}
}

// Section 9.6: the bottleneck of K_{n,n}.
func TestNumbersBottleneck(t *testing.T) {
	for n := 1; n <= 5; n++ {
		g := CompleteBipartite(n, n)
		sets := IndependentSets(g)
		lam := big.NewRat(1, 1)
		law, z := HardcoreLaw(sets, lam)
		c := GlauberHardcore(g, sets, lam)
		left := 1<<n - 1
		inA := func(i int) bool { return sets[i] != 0 && sets[i]&^left == 0 }
		notA := func(i int) bool { return !inA(i) }
		pa := Mass(law, inA)
		qa := c.Flow(law, inA, notA)
		phi := new(big.Rat).Quo(qa, pa)
		lb := new(big.Rat).Quo(big.NewRat(1, 4), phi)
		var starts []int
		index := map[int]int{}
		for i, m := range sets {
			index[m] = i
		}
		for k := 0; k <= n; k++ {
			starts = append(starts, index[1<<k-1])
		}
		tm, d, p := mix(c, starts, law, big.NewRat(1, 4))
		t.Logf("K_{%d,%d}: Z = %s, pi(A) = %s, Q = %s, Phi = %s, bound %s, t_mix(1/4) = %d, d = %s, d(t-1) = %s",
			n, n, z.RatString(), pa.RatString(), qa.RatString(), phi.RatString(), lb.RatString(), tm, dec(d, 4), dec(p, 4))
		wantInt(t, "t_mix", tm, []int{3, 12, 30, 63, 124}[n-1])
		if lb.Cmp(big.NewRat(int64(1<<n-1), 1)) != 0 {
			t.Errorf("bound not 2^n - 1")
		}
		if n == 3 {
			wantStr(t, "Z", z.RatString(), "15")
			wantStr(t, "pi(A)", pa.RatString(), "7/15")
			wantStr(t, "Q", qa.RatString(), "1/60")
			wantStr(t, "Phi", phi.RatString(), "1/28")
		}
	}
	n := 1
	for 1<<n-1 <= 1000000 {
		n++
	}
	t.Logf("least n with 2^n - 1 > 10^6: %d", n)
	wantInt(t, "n", n, 20)
}

// The star exercise: 3 colours on K_{1,n}.
func TestNumbersStar(t *testing.T) {
	for n := 2; n <= 5; n++ {
		g := Star(n)
		st := Colourings(g, 3, true)
		c := GlauberColouring(g, 3, st)
		pi := Uniform(len(st))
		inS := func(i int) bool { return st[i][0] == 0 }
		notS := func(i int) bool { return !inS(i) }
		ps := Mass(pi, inS)
		ratio := new(big.Rat).Quo(c.Flow(pi, inS, notS), ps)
		want := big.NewRat(1, int64((n+1)<<n))
		if ratio.Cmp(want) != 0 || ps.Cmp(big.NewRat(1, 3)) != 0 || !c.Irreducible() {
			t.Errorf("star %d: ratio %s", n, ratio.RatString())
		}
		var vmaps [][]int
		for _, p := range Permutations(n) {
			m := []int{0}
			for _, v := range p {
				m = append(m, v+1)
			}
			vmaps = append(vmaps, m)
		}
		starts := OrbitStarts(st, 3, vmaps)
		tm, d, p := mix(c, starts, pi, big.NewRat(1, 4))
		t.Logf("K_{1,%d}: %d colourings, ratio %s, bound %s, t_mix(1/4) = %d, d = %s, d(t-1) = %s",
			n, len(st), ratio.RatString(), big.NewRat(int64((n+1)<<n), 4).RatString(), tm, dec(d, 4), dec(p, 4))
		wantInt(t, "t_mix", tm, []int{13, 33, 81, 184}[n-2])
	}
}

// Section 9.8: the threshold of uniqueness.
func TestNumbersThreshold(t *testing.T) {
	want := map[int]string{3: "4", 4: "27/16", 5: "256/243", 6: "3125/4096"}
	for dl := 3; dl <= 10; dl++ {
		a := new(big.Int).Exp(big.NewInt(int64(dl-1)), big.NewInt(int64(dl-1)), nil)
		b := new(big.Int).Exp(big.NewInt(int64(dl-2)), big.NewInt(int64(dl)), nil)
		lc := new(big.Rat).SetFrac(a, b)
		if w, ok := want[dl]; ok {
			wantStr(t, "lambda_c", lc.RatString(), w)
		}
		inv := big.NewRat(1, int64(dl-1))
		if lc.Cmp(inv) <= 0 {
			t.Errorf("lambda_c below 1/(Δ-1)")
		}
		t.Logf("Δ = %d: lambda_c = %s = %s, 1/(Δ-1) = %s, ratio %s, e/(Δ-2) = %.4f", dl, lc.RatString(), dec(lc, 4),
			dec(inv, 4), dec(new(big.Rat).Quo(lc, inv), 4), math.E/float64(dl-2))
	}
}

// Section 9.7: coupling from the past on the path with 6 vertices, against the exact Ising law.
func TestNumbersCFTPPath6(t *testing.T) {
	g := Path(6)
	law := IsingLaw(g, big.NewRat(2, 1))
	for m := range law {
		d := 0
		for v := 0; v+1 < 6; v++ {
			if (m >> v & 1) != (m >> (v + 1) & 1) {
				d++
			}
		}
		want := new(big.Rat).Mul(big.NewRat(16, 243), new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Lsh(big.NewInt(1), uint(d))))
		if law[m].Cmp(want) != 0 {
			t.Fatalf("law")
		}
	}
	c := GlauberIsing(g, big.NewRat(2, 1))
	var all []int
	for i := 0; i < 64; i++ {
		all = append(all, i)
	}
	tm, d, p := mix(c, all, law, big.NewRat(1, 4))
	t.Logf("heat bath on P_6, r = 2: t_mix(1/4) = %d, d = %s, d(t-1) = %s", tm, d.RatString(), dec(p, 4))
	wantInt(t, "t_mix", tm, 14)
	rng := rand.New(rand.NewPCG(2026, 91))
	const runs = 100000
	cnt := make([]float64, 64)
	var sT, qT, sS, qS float64
	maxT := 0
	for r := 0; r < runs; r++ {
		s, T, steps := MonotoneCFTP(g, 30, rng)
		cnt[s]++
		sT += float64(T)
		qT += float64(T) * float64(T)
		sS += float64(steps)
		qS += float64(steps) * float64(steps)
		if T > maxT {
			maxT = T
		}
	}
	chi := 0.0
	for m, o := range cnt {
		e, _ := law[m].Float64()
		e *= runs
		chi += (o - e) * (o - e) / e
	}
	pTop, _ := law[63].Float64()
	t.Logf("CFTP %d runs: chi-square %.2f with 63 degrees of freedom (95%% point 82.53); final T %s, max %d; moves %s",
		runs, chi, meanCI(sT, qT, runs), maxT, meanCI(sS, qS, runs))
	t.Logf("all +: exact %.4f, sampled %s", pTop, meanCI(cnt[63], cnt[63], runs))
	if chi > 82.53 {
		t.Errorf("chi-square %.2f", chi)
	}
}

// Section 9.7: the run on the path with 4 vertices that the figure shows.
func TestNumbersCFTPPath4(t *testing.T) {
	g := Path(4)
	rng := rand.New(rand.NewPCG(2026, 92))
	s, rounds := MonotoneCFTPTrace(g, IsingDen(g), rng)
	t.Logf("D = %d, sample %04b", IsingDen(g), s)
	wantInt(t, "sample", s, 8)
	wantInt(t, "last T", rounds[len(rounds)-1].T, 8)
	for _, r := range rounds {
		t.Logf("T = %d: top %v, bottom %v", r.T, r.Up, r.Lo)
	}
}

// The exercise on coupling from the future, with two states.
func TestNumbersTwoStates(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 96))
	draw := func() uint64 { return rng.Uint64() }
	const runs = 100000
	zero, one := 0.0, 0.0
	for r := 0; r < runs; r++ {
		if CFTP(2, twoState, draw) == 0 {
			zero++
		}
		if Forward(2, twoState, draw) == 1 {
			one++
		}
	}
	t.Logf("CFTP: state 0 in %s of %d runs (pi(0) = 1/3); forward: state 1 in %.0f of %d", meanCI(zero, zero, runs), runs, one, runs)
}

// The figure of the monotone coupling: one move applied to two ordered states of the path with 6 vertices.
func TestNumbersIsingFigure(t *testing.T) {
	g := Path(6)
	sigma, tau := 0b001001, 0b101011
	if sigma&^tau != 0 {
		t.Fatalf("not ordered")
	}
	mv := Move{2, 20}
	a, b := HeatBath(g, 30, sigma, mv), HeatBath(g, 30, tau, mv)
	t.Logf("sigma %06b -> %06b, tau %06b -> %06b; p(+) %s and %s", sigma, a, tau, b,
		IsingPlus(g, sigma, 2, big.NewRat(2, 1)).RatString(), IsingPlus(g, tau, 2, big.NewRat(2, 1)).RatString())
	if a&^b != 0 || a != sigma || b != 0b101111 {
		t.Errorf("order")
	}
}
