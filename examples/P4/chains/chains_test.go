package chains

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/P4/data"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %g", what, got, want, tol)
	}
}

func rain(t *testing.T) []data.Day {
	t.Helper()
	days, err := data.Rain("../data")
	if err != nil {
		t.Fatal(err)
	}
	return days
}

// TestLAChain checks the numbers of Section 2.1 and the opening figure: the four counts, the fitted chain, its
// stationary law, its spells and its return times.
func TestLAChain(t *testing.T) {
	days := rain(t)
	n := data.Transitions(days)
	if n != [2][2]int{{1879, 269}, {265, 265}} {
		t.Fatalf("counts %v", n)
	}
	wet := 0
	for _, d := range days {
		if d.Wet() {
			wet++
		}
	}
	if len(days) != 2708 || wet != 536 {
		t.Fatalf("days %d wet %d", len(days), wet)
	}
	near(t, "observed wet fraction", float64(wet)/2708, 0.1979, 0.00005)
	a, b := Fit(n)
	if a != 269.0/2148 || b != 0.5 {
		t.Errorf("a = %v, b = %v", a, b)
	}
	near(t, "a", a, 0.1252, 0.00005)
	piWet := a / (a + b)
	near(t, "pi_wet = 269/1343", piWet, 269.0/1343, 1e-12)
	near(t, "pi_wet", piWet, 0.2003, 0.00005)
	near(t, "1 - a - b", 1-a-b, 0.3748, 0.00005)
	near(t, "mean dry spell 1/a", 1/a, 7.985, 0.0005)
	near(t, "mean wet spell 1/b", 1/b, 2, 0)
	near(t, "m_wet = 1/pi_wet", 1/piWet, 4.993, 0.0005)
	near(t, "m_dry = 1/pi_dry", 1/(1-piWet), 1.2505, 0.00005)

	ws := Winters(days)
	if len(ws) != 30 {
		t.Fatalf("winters %d", len(ws))
	}
	var dry, wetS []int
	for _, w := range ws {
		dry = append(dry, Spells(w, 0)...)
		wetS = append(wetS, Spells(w, 1)...)
	}
	maxDry := 0
	for _, l := range dry {
		maxDry = max(maxDry, l)
	}
	if len(dry) != 241 || len(wetS) != 263 || maxDry != 44 {
		t.Errorf("complete spells: %d dry, %d wet, longest dry %d", len(dry), len(wetS), maxDry)
	}
	near(t, "mean complete dry spell", Mean(dry), 7.17, 0.005)
	near(t, "mean complete wet spell", Mean(wetS), 1.97, 0.005)

	// The gaps between two wet days of the same winter with no wet day between them (Section 2.3).
	var gaps []int
	for _, w := range ws {
		last := -1
		for i, x := range w {
			if x == 1 {
				if last >= 0 {
					gaps = append(gaps, i-last)
				}
				last = i
			}
		}
	}
	ones := 0
	for _, g := range gaps {
		if g == 1 {
			ones++
		}
	}
	if len(gaps) != 506 || ones != 265 {
		t.Errorf("wet gaps: %d, of which %d of one day", len(gaps), ones)
	}
	near(t, "fraction of one-day gaps", float64(ones)/float64(len(gaps)), 0.524, 0.0005)
	near(t, "mean gap", Mean(gaps), 4.42, 0.005)

	// The forecast: P^n(wet, wet) and P^n(dry, wet) after one and seven days.
	p7 := TwoStatePower(a, b, 7)
	near(t, "P^7(wet, wet)", p7[1][1], 0.2011, 0.00005)
	near(t, "P^7(dry, wet)", p7[0][1], 0.2001, 0.00005)
	p3 := TwoStatePower(a, b, 3)
	near(t, "P^3(wet, wet)", p3[1][1], 0.2424, 0.00005)
	near(t, "P^3(dry, wet)", p3[0][1], 0.1898, 0.00005)
	near(t, "0.3748^7", math.Pow(1-a-b, 7), 0.00104, 0.000005)
	p1 := TwoStatePower(a, b, 1)
	near(t, "P^1(wet, wet)", p1[1][1], 0.5, 1e-12)
	near(t, "P^1(dry, wet)", p1[0][1], a, 1e-12)
}

// TestLASimulation is the compute exercise: 10^6 days of the fitted chain.
func TestLASimulation(t *testing.T) {
	a, b := Fit(data.Transitions(rain(t)))
	x := Simulate(newRNG(1), TwoState(a, b), 0, 1_000_000)
	f := Fraction(x, 1)
	d := Mean(Spells(x, 0))
	t.Logf("simulated wet fraction %.4f, mean dry spell %.3f", f, d)
	near(t, "simulated wet fraction", f, 0.1998, 0.00005)
	near(t, "simulated mean dry spell", d, 7.996, 0.0005)
}

// TestReflectedWalk checks the stationary law (1/3)(2/3)^k of the reflected walk with p = 0.4, by truncation, by the
// excursion measure from 0 and by the time average.
func TestReflectedWalk(t *testing.T) {
	p := 0.4
	pi, bound := StationaryTruncated(func(int) float64 { return p }, func(int) float64 { return 1 - p }, 60, 2.0/3)
	for k := 0; k <= 10; k++ {
		near(t, "truncated pi(k)", pi[k], math.Pow(2.0/3, float64(k))/3, 1e-10)
	}
	t.Logf("truncation bound at K = 60: %.3g", bound)
	if bound > 1e-10 {
		t.Errorf("bound %g", bound)
	}
	_, b20 := StationaryTruncated(func(int) float64 { return p }, func(int) float64 { return 1 - p }, 20, 2.0/3)
	near(t, "bound at K = 20 is (2/3)^21", b20, math.Pow(2.0/3, 21), 1e-12)

	mu, m0 := ExcursionMeasure(newRNG(2), ReflectedWalk(p), 0, 100_000)
	t.Logf("m_0 %.4f, mu(1) %.4f, mu(2) %.4f", m0, mu[1], mu[2])
	near(t, "m_0", m0, 2.9996, 0.00005)
	near(t, "mu(0)", mu[0], 1, 0)
	for y := 1; y <= 5; y++ {
		near(t, "mu(y)", mu[y], math.Pow(2.0/3, float64(y)), 0.03)
	}
	near(t, "mu(1)", mu[1], 0.6706, 0.00005)
	near(t, "mu(2)", mu[2], 0.4441, 0.00005)

	x := Simulate(newRNG(3), ReflectedWalk(p), 0, 1_000_000)
	m := TimeAverage(x, func(k int) float64 { return float64(k) })
	t.Logf("time average of X over 10^6 steps %.4f", m)
	near(t, "time average of X", m, 1.980, 0.0005)
	near(t, "fraction of time at 0", Fraction(x, 0), 1.0/3, 0.005)
}

// TestWalkZ checks that the simple random walk on the integers spends a fraction below 0.01 of 10^6 steps at 0, and
// that the walk with p = 0.6 drifts away.
func TestWalkZ(t *testing.T) {
	x := Simulate(newRNG(4), WalkZ(0.5), 0, 1_000_000)
	f := Fraction(x, 0)
	t.Logf("fraction of time at 0: %.5f", f)
	near(t, "fraction of time at 0", f, 0.0003, 0.00005)
	if f >= 0.01 {
		t.Errorf("fraction at 0 = %g", f)
	}
	y := Simulate(newRNG(5), WalkZ(0.6), 0, 1_000_000)
	near(t, "X_n / n for p = 0.6", float64(y[len(y)-1])/1e6, 0.2, 0.005)
}

// TestReturnTail checks P_0(tau_0^+ > 2n) = binom(2n, n) 4^{-n} against its bounds and a simulation.
func TestReturnTail(t *testing.T) {
	u := ReturnTail(1000)
	for n := 1; n <= 1000; n++ {
		lo, hi := 1/(2*math.Sqrt(float64(n))), 1/math.Sqrt(float64(2*n+1))
		if u[n] < lo || u[n] > hi {
			t.Fatalf("u[%d] = %g outside [%g, %g]", n, u[n], lo, hi)
		}
	}
	near(t, "u_1", u[1], 0.5, 1e-15)
	near(t, "u_5", u[5], 63.0/256, 1e-15)
	near(t, "sqrt(pi n) u_n at n = 1000", math.Sqrt(math.Pi*1000)*u[1000], 1, 0.0005)
	near(t, "one in 56 is away after 2000 steps", 1/u[1000], 56, 0.5)
	near(t, "upper bound 1/sqrt(201) for n = 100", 1/math.Sqrt(201), 0.0705, 0.00005)
	r := ReturnTimes(newRNG(6), 100_000, 2000)
	for _, n := range []int{1, 5, 50, 500} {
		c := 0
		for _, v := range r {
			if v > 2*n {
				c++
			}
		}
		near(t, "simulated tail", float64(c)/1e5, u[n], 0.005)
	}
}

// TestEhrenfest checks Kac's formula for the urn with 10 balls: the mean return time to the full urn is 2^10.
func TestEhrenfest(t *testing.T) {
	_, m := ExcursionMeasure(newRNG(7), Ehrenfest(10), 10, 3000)
	t.Logf("mean return time to 10: %.1f", m)
	near(t, "m_10", m, 1023.0, 0.05)
	_, m5 := ExcursionMeasure(newRNG(8), Ehrenfest(10), 5, 100_000)
	near(t, "m_5 = 256/63", m5, 1024.0/252, 0.05)
}

// TestBirthDeath checks the example with p_k = 1/(k + 2) and q_k = 1/2, and Kac's formula for the reflected walk.
func TestBirthDeath(t *testing.T) {
	pi0 := 2 / (math.E*math.E - 1)
	near(t, "pi(0) = 2/(e^2 - 1)", pi0, 0.31304, 0.000005)
	pi, bound := StationaryTruncated(func(k int) float64 { return 1 / float64(k+2) },
		func(int) float64 { return 0.5 }, 10, 1.0/6)
	t.Logf("pi_K(0) %.6f, bound %.4g", pi[0], bound)
	near(t, "pi_K(0)", pi[0], 0.31304, 0.000005)
	if bound >= 2e-6 || bound < 1e-6 {
		t.Errorf("bound %g", bound)
	}
	if math.Abs(pi[0]-pi0) > bound {
		t.Errorf("pi_K(0) - pi(0) = %g above the bound", pi[0]-pi0)
	}
	near(t, "m_0 for p = 0.25 is (1 - p)/(1 - 2p)", (1-0.25)/(1-2*0.25), 1.5, 0)
	_, m0 := ExcursionMeasure(newRNG(9), ReflectedWalk(0.25), 0, 100_000)
	near(t, "simulated m_0 for p = 0.25", m0, 1.5, 0.01)
	a := 269.0 / 2148
	t.Logf("(1 - a)^14 = %.4f", math.Pow(1-a, 14))
}

// TestSlowStart checks the descent of the reflected walk with p = 0.4 from 40 to 0: the mean time 40/(1 - 2p) = 200
// and the mean sum 2.5 h^2 + 12.5 h = 4500 of the states before it reaches 0.
func TestSlowStart(t *testing.T) {
	near(t, "40/(1 - 2p)", 40/(1-2*0.4), 200, 1e-9)
	h := 40.0
	near(t, "2.5 h^2 + 12.5 h", 2.5*h*h+12.5*h, 4500, 0)
	rng := newRNG(10)
	step := ReflectedWalk(0.4)
	runs, sumT, sumA := 20000, 0.0, 0.0
	for r := 0; r < runs; r++ {
		x, n, a := 40, 0, 0
		for x != 0 {
			a += x
			x = step(rng, x)
			n++
		}
		sumT += float64(n)
		sumA += float64(a)
	}
	t.Logf("mean descent time %.2f, mean sum %.1f", sumT/float64(runs), sumA/float64(runs))
	near(t, "mean descent time", sumT/float64(runs), 200, 2)
	near(t, "mean sum before 0", sumA/float64(runs), 4500, 60)
	near(t, "the first piece at n = 1000", 4500.0/1000, 4.5, 0)
	near(t, "pi(X >= 3) = (2/3)^3", math.Pow(2.0/3, 3), 8.0/27, 1e-15)
}

// TestConvergence checks the numbers of Section 2.7: the first n with |P^n(dry, wet) - pi_wet| < 10^-3 for the rain
// chain, and the chain with the period 3 of the figure fig:cmc-cyclic.
func TestConvergence(t *testing.T) {
	a, b := 269.0/2148, 0.5
	piWet := a / (a + b)
	first := 0
	for n := 0; n < 100; n++ {
		if math.Abs(TwoStatePower(a, b, n)[0][1]-piWet) < 1e-3 {
			first = n
			break
		}
	}
	if first != 6 {
		t.Errorf("first n = %d", first)
	}
	P := [6][6]float64{}
	P[0][2], P[0][3], P[1][2] = 0.5, 0.5, 1
	P[2][4], P[2][5], P[3][4] = 1.0/3, 2.0/3, 1
	P[4][0], P[4][1], P[5][0] = 0.5, 0.5, 1
	pi := [6]float64{10.0 / 42, 4.0 / 42, 9.0 / 42, 5.0 / 42, 8.0 / 42, 6.0 / 42}
	for j := 0; j < 6; j++ {
		s := 0.0
		for i := 0; i < 6; i++ {
			s += pi[i] * P[i][j]
		}
		near(t, "pi P = pi", s, pi[j], 1e-15)
	}
	// Row 0 of P^n for n up to 3 * 40 + 2.
	row := [6]float64{1}
	pow := map[int][6]float64{0: row}
	for n := 1; n <= 122; n++ {
		var next [6]float64
		for i := 0; i < 6; i++ {
			for j := 0; j < 6; j++ {
				next[j] += row[i] * P[i][j]
			}
		}
		row = next
		pow[n] = row
	}
	near(t, "P^120(0, 0) -> 3 pi(0) = 5/7", pow[120][0], 5.0/7, 1e-9)
	near(t, "P^121(0, 4) = 0", pow[121][4], 0, 0)
	near(t, "P^122(0, 4) -> 3 pi(4) = 4/7", pow[122][4], 4.0/7, 1e-9)
	near(t, "3 pi(0)", 3*pi[0], 5.0/7, 1e-15)
}

// TestExercises checks the numbers that the exercises, the solutions and the answers to the checks quote.
func TestExercises(t *testing.T) {
	a, b := 269.0/2148, 0.5
	piWet := a / (a + b)
	near(t, "wet followed by wet", 265.0/530, 0.5, 0)
	near(t, "(1 - a)^14", math.Pow(1-a, 14), 0.1536, 0.00005)
	near(t, "(1 - a)^43", math.Pow(1-a, 43), 0.0032, 0.00005)
	near(t, "241 (1 - a)^43", 241*math.Pow(1-a, 43), 0.76, 0.005)
	near(t, "mean excursion from dry 1 + 2a", 1+2*a, 1343.0/1074, 1e-12)
	p2 := TwoStatePower(a, b, 2)
	near(t, "P^2(0, 1)", p2[0][1], 0.1722, 0.00005)
	near(t, "P^2(0, 1) = a(2 - a - b)", p2[0][1], a*(2-a-b), 1e-12)
	near(t, "P^2(1, 1)", p2[1][1], 0.3126, 0.00005)
	lam := 1 - a - b
	if math.Pow(lam, 5)*piWet < 1e-3 || math.Pow(lam, 6)*piWet >= 1e-3 {
		t.Errorf("lambda^n pi(1) crosses 1e-3 elsewhere")
	}
	near(t, "stationary mean of the dry counter", piWet*b/(a*a), 6.39, 0.005)
	pi0 := 1 - piWet
	near(t, "pi_2(0, 0)", pi0*(1-a), 0.6996, 0.00005)
	near(t, "dry pairs of the record", 1879.0/2678, 0.7016, 0.00005)

	// The walk on Z with p = 0.6 visits 0 on average 1/|p - q| = 5 times.
	s, u := 0.0, 1.0
	for n := 0; n < 3000; n++ {
		s += u
		u *= float64(2*n+1) * float64(2*n+2) / float64((n+1)*(n+1)) * 0.6 * 0.4
	}
	near(t, "sum of P^2n(0, 0) for p = 0.6", s, 5, 1e-9)

	near(t, "1024/252", 1024.0/252, 4.06, 0.005)
	near(t, "sqrt(pi N / 2) for N = 10", math.Sqrt(5*math.Pi), 3.96, 0.005)
	years := math.Pow(2, 100) / (365.25 * 24 * 3600)
	near(t, "2^100 seconds in units of 10^22 years", years/1e22, 4, 0.05)

	// The compute exercise: 1000 sets of 30 simulated winters with the lengths of the record.
	var lens []int
	for _, w := range Winters(rain(t)) {
		lens = append(lens, len(w))
	}
	rng := newRNG(11)
	const sets = 1000
	means := make([]float64, sets)
	low, wetSum := 0, 0.0
	for k := range means {
		var dry, wet []int
		for _, w := range SimulateWinters(rng, a, b, lens) {
			dry = append(dry, Spells(w, 0)...)
			wet = append(wet, Spells(w, 1)...)
		}
		means[k] = Mean(dry)
		wetSum += Mean(wet)
		if means[k] <= 7.17 {
			low++
		}
	}
	m, v := 0.0, 0.0
	for _, x := range means {
		m += x / sets
	}
	for _, x := range means {
		v += (x - m) * (x - m) / (sets - 1)
	}
	t.Logf("mean %.4f, sd %.4f, fraction %.4f, wet %.4f", m, math.Sqrt(v), float64(low)/sets, wetSum/sets)
	near(t, "mean of the means of the complete dry spells", m, 7.31, 0.005)
	near(t, "their standard deviation", math.Sqrt(v), 0.41, 0.005)
	near(t, "fraction of sets at most 7.17", float64(low)/sets, 0.383, 0.0005)
	near(t, "mean of the complete wet spells", wetSum/sets, 1.98, 0.005)
}
