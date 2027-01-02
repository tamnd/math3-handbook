package stochastic

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

// near reports whether got is within tol of want, relative to the size of want when it is above 1.
func near(got, want, tol float64) bool {
	return math.Abs(got-want) <= tol*math.Max(1, math.Abs(want))
}

func check(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !near(got, want, tol) {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

func rat(x *big.Rat) float64 { f, _ := x.Float64(); return f }

func expLaw(n, m int, lambda int64) []*big.Rat {
	return ExactLaw(n, m, ExpW(n, big.NewRat(lambda, 1), big.NewRat(1, 1)))
}

// The household of Section 5.3: two susceptible persons, one infected, lambda = 2, mean 1.
func TestHousehold(t *testing.T) {
	p := expLaw(2, 1, 2)
	want := []*big.Rat{big.NewRat(1, 3), big.NewRat(1, 6), big.NewRat(1, 2)}
	for k := range p {
		if p[k].Cmp(want[k]) != 0 {
			t.Errorf("P_%d = %s, want %s", k, p[k], want[k])
		}
	}
	f := ExactLawFloat(2, 1, 2, Constant(1))
	e := math.Exp(-1)
	check(t, "P_0 constant", f[0], e*e, 1e-12)
	check(t, "P_1 constant", f[1], 2*(e*e-e*e*e), 1e-12)
	check(t, "P_2 constant", f[2], 1-e*e-2*(e*e-e*e*e), 1e-12)
	t.Logf("constant: P = %.4f %.4f %.4f", f[0], f[1], f[2])
	// The border case n = m = 1: P_0 = phi(lambda).
	for _, law := range []Law{Exponential(1), Constant(1), Gamma2(1)} {
		g := ExactLawFloat(1, 1, 1.7, law)
		check(t, "P_0 for n = m = 1", g[0], law.Laplace(1.7), 1e-12)
		check(t, "P_1 for n = m = 1", g[1], 1-law.Laplace(1.7), 1e-12)
	}
}

// The law for n = 60 and three values of R0 has the sum 1 and no negative number.
func TestSixty(t *testing.T) {
	for _, l := range []*big.Rat{big.NewRat(4, 5), big.NewRat(3, 2), big.NewRat(3, 1)} {
		p := ExactLaw(60, 1, ExpW(60, l, big.NewRat(1, 1)))
		sum := new(big.Rat)
		mean, small := 0.0, 0.0
		for k, x := range p {
			if x.Sign() < 0 {
				t.Errorf("P_%d < 0", k)
			}
			sum.Add(sum, x)
			mean += float64(k) * rat(x)
			if k <= 5 {
				small += rat(x)
			}
		}
		if sum.Cmp(big.NewRat(1, 1)) != 0 {
			t.Errorf("sum = %s", sum.FloatString(20))
		}
		t.Logf("R0 = %s: E T = %.3f, P(T <= 5) = %.4f, P_0 = %.4f, P_60 = %.3g", l.FloatString(2), mean, small,
			rat(p[0]), rat(p[60]))
	}
}

// The exact law against 10^5 runs of Sellke's construction and of the definition.
func TestRuns(t *testing.T) {
	r := rand.New(rand.NewPCG(2027, 5))
	const n, runs = 10, 100000
	exact := expLaw(n, 1, 3)
	lambda := 1.5 // with mean 2, R0 = 3; ExpW with lambda 3 and mean 1 has the same w
	cases := []struct {
		name string
		want []float64
		run  func() int
	}{
		{"Sellke, exponential", nil, func() int { return FinalSize(n, 1, lambda, Exponential(2), r) }},
		{"definition, exponential", nil, func() int { return Direct(n, 1, lambda, Exponential(2), nil, r) }},
		{"definition, gamma, latent", ExactLawFloat(n, 1, lambda, Gamma2(2)),
			func() int { lat := Exponential(5); return Direct(n, 1, lambda, Gamma2(2), &lat, r) }},
		{"definition, constant", ReedFrost(n, 1, math.Exp(-lambda*2/n)),
			func() int { return Direct(n, 1, lambda, Constant(2), nil, r) }},
	}
	for _, c := range cases {
		want := c.want
		if want == nil {
			want = make([]float64, n+1)
			for k := range want {
				want[k] = rat(exact[k])
			}
		}
		count := make([]float64, n+1)
		for range runs {
			count[c.run()]++
		}
		for k := range count {
			sd := math.Sqrt(want[k] * (1 - want[k]) / runs)
			if math.Abs(count[k]/runs-want[k]) > 5*sd+1e-9 {
				t.Errorf("%s: frequency of %d = %.5f, want %.5f", c.name, k, count[k]/runs, want[k])
			}
		}
	}
	// Reed-Frost and the exact system agree for a constant time.
	rf, ex := ReedFrost(n, 2, math.Exp(-1.3/n)), ExactLawFloat(n, 2, 1.3, Constant(1))
	for k := range rf {
		check(t, "Reed-Frost", rf[k], ex[k], 1e-9)
	}
}

// The town of 1 000: R0 = 2, exponential times, 10 000 runs.
func TestTown(t *testing.T) {
	r := rand.New(rand.NewPCG(1000, 2))
	const runs = 10000
	bins := make([]int, 50) // widths of 20
	small, big, sumSmall, sumBig, maxSmall, minBig, maxBig := 0, 0, 0.0, 0.0, 0, 1000, 0
	for range runs {
		k := FinalSize(1000, 1, 2, Exponential(1), r)
		bins[min(k/20, 49)]++
		if k < 300 {
			small++
			sumSmall += float64(k)
			maxSmall = max(maxSmall, k)
		} else {
			big++
			sumBig += float64(k)
			minBig, maxBig = min(minBig, k), max(maxBig, k)
		}
	}
	t.Logf("town: %d below 300, the largest %d; %d above, from %d to %d, mean %.1f", small, maxSmall, big, minBig,
		maxBig, sumBig/float64(big))
	t.Logf("bins %v", bins)
	t.Logf("mean of the small ones %.3f, mean of all runs %.1f", sumSmall/float64(small),
		(sumSmall+sumBig)/runs)
	check(t, "share of small outbreaks", float64(small)/runs, 0.5, 0.03)
	check(t, "mean of big outbreaks", sumBig/float64(big), 1000*Fraction(2, 0), 0.01)
}

func TestExtinction(t *testing.T) {
	check(t, "q exponential R0 = 2", Extinction(2, Exponential(1)), 0.5, 1e-12)
	check(t, "q exponential R0 = 3", Extinction(3, Exponential(1)), 1.0/3, 1e-12)
	qc := Extinction(2, Constant(1))
	check(t, "q constant R0 = 2", qc, math.Exp(-2*(1-qc)), 1e-12)
	check(t, "q constant R0 = 2, four digits", qc, 0.2032, 5e-5)
	check(t, "q gamma R0 = 2", Extinction(2, Gamma2(1)), (3-math.Sqrt(5))/2, 1e-12)
	check(t, "q for R0 = 0.8", Extinction(0.8, Constant(1)), 1, 1e-9)
	check(t, "five travellers", math.Pow(Extinction(1.5, Exponential(1)), 5), math.Pow(2.0/3, 5), 1e-12)
	t.Logf("q constant = %.6f, gamma = %.6f, five travellers %.6f %.6f", qc, Extinction(2, Gamma2(1)),
		math.Pow(2.0/3, 5), math.Pow(Extinction(1.5, Constant(1)), 5))
	check(t, "z for R0 = 2", Fraction(2, 0), 0.796812, 1e-6)
}

// The standard deviations of the final size for n = 10 000, R0 = 2 and mu = 0.01.
func TestCLT(t *testing.T) {
	const n, m = 10000, 100
	for _, law := range []Law{Constant(1), Exponential(1)} {
		sd := math.Sqrt(n * Variance(2, law, 0.01))
		r := rand.New(rand.NewPCG(10000, uint64(law.Var)))
		const runs = 2000
		s1, s2 := 0.0, 0.0
		for range runs {
			x := float64(FinalSize(n, m, 2, law, r))
			s1 += x
			s2 += x * x
		}
		mean := s1 / runs
		got := math.Sqrt(s2/runs - mean*mean)
		t.Logf("Var I = %g: z n = %.1f, sd = %.2f; %d runs: mean %.1f, sd %.2f", law.Var, n*Fraction(2, 0.01), sd,
			runs, mean, got)
		check(t, "simulated sd", got, sd, 0.08)
		check(t, "simulated mean", mean, n*Fraction(2, 0.01), 0.002)
	}
	// With mu = 0 the formula is that of Britton and Pardoux.
	for _, law := range []Law{Constant(1), Exponential(1), Gamma2(1)} {
		z := Fraction(1.7, 0)
		r2 := law.Var / law.Mean / law.Mean
		bp := z * (1 - z) / math.Pow(1-(1-z)*1.7, 2) * (1 + r2*(1-z)*1.7*1.7)
		check(t, "mu = 0", Variance(1.7, law, 0), bp, 1e-9)
	}
	// 1 - R0 rho > 0, and the blow-up as R0 decreases to 1 with mu = 0.
	for _, r0 := range []float64{1.001, 1.5, 4} {
		if 1-r0*(1-Fraction(r0, 0)) <= 0 {
			t.Errorf("1 - R0 rho <= 0 at %g", r0)
		}
	}
	check(t, "(R0 - 1) Var, exponential", 0.001*Variance(1.001, Exponential(1), 0), 4, 0.01)
	check(t, "(R0 - 1) Var, constant", 0.001*Variance(1.001, Constant(1), 0), 2, 0.01)
}

// The Markov SIR chain and Sellke's construction give the same law of the final size.
func TestChainLaw(t *testing.T) {
	r := rand.New(rand.NewPCG(50, 1))
	const n, runs = 50, 20000
	p := expLaw(n, 1, 2)
	mean := 0.0
	for k, x := range p {
		mean += float64(k) * rat(x)
	}
	s := 0.0
	for range runs {
		path := SIRChain(n, 1, 2, math.Inf(1), r)
		s += float64(n - path[len(path)-1].S)
	}
	check(t, "mean final size of the chain", s/runs, mean, 0.03)
	t.Logf("n = 50: exact mean %.3f, chain %.3f", mean, s/runs)
}

// Kurtz's theorem: the chain with n = 100, 1 000 and 10 000 next to the solution.
func TestKurtz(t *testing.T) {
	sol := SIR(2, 1, 0.01, 0.001, 15)
	for _, n := range []int{100, 1000, 10000} {
		r := rand.New(rand.NewPCG(uint64(n), 3))
		const runs = 200
		mean := 0.0
		for range runs {
			path := SIRChain(n, n/100, 2, 15, r)
			sup, j := 0.0, 0
			for k, v := range sol {
				tk := float64(k) * 0.001
				for j+1 < len(path) && path[j+1].T <= tk {
					j++
				}
				sup = math.Max(sup, math.Abs(float64(path[j].I)/float64(n)-v))
			}
			mean += sup / runs
		}
		t.Logf("n = %d: mean of sup |I/n - i| over %d runs = %.4f", n, runs, mean)
		if n == 10000 && mean > 0.03 {
			t.Errorf("n = 10000: mean sup = %.4f", mean)
		}
	}
	top := 0.0
	for _, v := range sol {
		top = math.Max(top, v)
	}
	t.Logf("peak of the solution %.4f", top)
}

// The SIS chain: the sum against the linear system, and the limits of the theorem.
func TestSIS(t *testing.T) {
	for _, n := range []int{10, 50, 100} {
		a, b := SISMean(n, 1.5), SISMeanLinear(n, 1.5)[1]
		check(t, "mean time, sum and system", a, b, 1e-9)
		t.Logf("lambda = 1.5, n = %d: E tau = %.6g, ln/n = %.4f", n, a, math.Log(a)/float64(n))
	}
	check(t, "(1/n) ln E for n = 5000", math.Log(SISMean(5000, 1.5))/5000, SISLimit(1.5), 0.002)
	check(t, "limit for lambda = 0.5", SISMean(2000, 0.5), SISLimit(0.5), 1e-3)
	check(t, "n = 1", SISMean(1, 1.5), 1, 1e-15)
	for _, n := range []int{100, 1000, 10000} {
		tn := SISMeanLinear(n, 0.5)[n]
		t.Logf("lambda = 0.5, from n = %d: E tau = %.4f, ratio to ln n = %.4f, minus 2 ln n = %.4f", n, tn,
			tn/math.Log(float64(n)), tn-2*math.Log(float64(n)))
	}
	t.Logf("limit 1.5: %.6f, limit 0.5: %.6f", SISLimit(1.5), SISLimit(0.5))
	t.Logf("lambda = 1.5, n = 100: E tau from 33 = %.2f", SISMeanLinear(100, 1.5)[33])
}

// The floating point system fails: the first n with a negative number or a sum away from 1.
func TestFloatFails(t *testing.T) {
	first := 0
	for n := 5; n <= 200 && first == 0; n++ {
		p := ExactLawFloat(n, 1, 2, Exponential(1))
		sum := 0.0
		for _, x := range p {
			sum += x
			if x < -1e-9 {
				first = n
			}
		}
		if math.Abs(sum-1) > 1e-6 {
			first = n
		}
	}
	t.Logf("the float system fails first at n = %d", first)
	for _, n := range []int{40, 60, 100, 200} {
		p := ExactLawFloat(n, 1, 2, Exponential(1))
		sum, low, high := 0.0, 0.0, 0.0
		for _, x := range p {
			sum, low, high = sum+x, min(low, x), max(high, x)
		}
		t.Logf("n = %d: sum %.6g, smallest %.3g, largest %.3g", n, sum, low, high)
	}
	if first == 0 {
		t.Errorf("no failure up to 200")
	}
}

// The law of T is stochastically increasing in lambda, and the case R0 = 1.
func TestMonotoneCritical(t *testing.T) {
	a, b := expLaw(20, 1, 1), expLaw(20, 1, 2)
	fa, fb := 0.0, 0.0
	for k := 0; k < 20; k++ {
		fa += rat(a[k])
		fb += rat(b[k])
		if fb > fa+1e-15 {
			t.Errorf("P(T <= %d) grows with lambda", k)
		}
	}
	// R0 = 1: P(T <= 10) is near the law of the total progeny minus 1, and E T grows.
	limit := 0.0
	for j := 1; j <= 11; j++ {
		limit += fbinom(2*j-2, j-1) / (float64(j) * math.Pow(2, float64(2*j-1)))
	}
	last := 0.0
	for _, n := range []int{25, 50, 100} {
		p := expLaw(n, 1, 1)
		mean, low := 0.0, 0.0
		for k, x := range p {
			mean += float64(k) * rat(x)
			if k <= 10 {
				low += rat(x)
			}
		}
		t.Logf("R0 = 1, n = %d: E T = %.4f, P(T <= 10) = %.4f (limit %.4f)", n, mean, low, limit)
		if mean <= last {
			t.Errorf("E T does not grow at n = %d", n)
		}
		last = mean
		if n == 100 {
			check(t, "P(T <= 10) at n = 100", low, limit, 0.02)
		}
	}
}
