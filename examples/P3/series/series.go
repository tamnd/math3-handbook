// Package series computes the examples of P3 Chapter 4 on random series and
// the strong law of large numbers.
//
// It has the partial sums of random series with fair signs, the exact law of
// the largest partial sum of a few signs against Kolmogorov's bound, the
// three series of Kolmogorov for a law given by a formula, the sup distance
// of Glivenko and Cantelli between an empirical and a true distribution
// function, and samplers for running means of Cauchy and Pareto variables,
// renewal counts, the entropy of a source and the law of the iterated
// logarithm. Exact counts over all sign patterns check the maximal
// inequalities of Kolmogorov and of Levy.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package series

import (
	"math"
	"math/rand/v2"
	"sort"
)

// Sign returns +1 or -1 with probability 1/2 each.
func Sign(rng *rand.Rand) float64 {
	if rng.Uint64()&1 == 1 {
		return 1
	}
	return -1
}

// PartialSums returns the partial sums S_n = sum_{k<=n} eps_k a(k) of one path
// with fair signs eps_k, at the places ns, which must increase.
func PartialSums(rng *rand.Rand, a func(k int) float64, ns []int) []float64 {
	// region paths
	out := make([]float64, 0, len(ns))
	s, k := 0.0, 0
	for _, n := range ns {
		for k < n {
			k++
			s += Sign(rng) * a(k) // the next term eps_k a_k
		}
		out = append(out, s)
	}
	return out
	// endregion
}

// TailExceed estimates P(max_{m<k<=n} |S_k - S_m| >= lambda) over many paths,
// and returns it with Kolmogorov's bound sum_{m<k<=n} a(k)^2 / lambda^2.
func TailExceed(rng *rand.Rand, a func(k int) float64, m, n int, lambda float64, paths int) (frac, bound float64) {
	// region tail
	hits := 0
	for range paths {
		s := 0.0
		for k := m + 1; k <= n; k++ {
			s += Sign(rng) * a(k)
			if math.Abs(s) >= lambda { // the path leaves the band
				hits++
				break
			}
		}
	}
	v := 0.0
	for k := m + 1; k <= n; k++ {
		v += a(k) * a(k)
	}
	return float64(hits) / float64(paths), v / (lambda * lambda)
	// endregion
}

// MaximalExact returns P(max_{k<=n} |S_k| >= lambda) for n fair signs, by a
// count over the 2^n paths, and the bound n / lambda^2.
func MaximalExact(n int, lambda float64) (p, bound float64) {
	hits := 0
	for x := 0; x < 1<<n; x++ {
		s := 0
		for k := range n {
			s += 2*(x>>k&1) - 1
			if math.Abs(float64(s)) >= lambda {
				hits++
				break
			}
		}
	}
	return float64(hits) / float64(int(1)<<n), float64(n) / (lambda * lambda)
}

// Law is a discrete law of X_n: the values and their probabilities.
type Law func(n int) (vals, probs []float64)

// ThreeSeries returns the partial sums up to N of the three series of
// Kolmogorov at the level c: sum P(|X_n| > c), sum E[Y_n] and sum Var(Y_n),
// with Y_n = X_n 1{|X_n| <= c}.
func ThreeSeries(law Law, c float64, N int) (p, m, v float64) {
	// region three
	for n := 1; n <= N; n++ {
		vals, probs := law(n)
		e1, e2 := 0.0, 0.0
		for i, x := range vals {
			if math.Abs(x) > c {
				p += probs[i] // the first series: a value beyond the level
				continue
			}
			e1 += probs[i] * x // the truncated mean and second moment
			e2 += probs[i] * x * x
		}
		m += e1
		v += e2 - e1*e1
	}
	return p, m, v
	// endregion
}

// PowerSigns is the law of X_n = +-n^{-a}, each sign with probability 1/2.
func PowerSigns(a float64) Law {
	return func(n int) ([]float64, []float64) {
		t := math.Pow(float64(n), -a)
		return []float64{t, -t}, []float64{0.5, 0.5}
	}
}

// KolmogorovDistance returns sup_x |F_n(x) - F(x)| for the empirical
// distribution function F_n of the sample xs and a continuous F. The sup is
// reached at an order statistic, on one side or the other of its jump.
func KolmogorovDistance(xs []float64, F func(float64) float64) float64 {
	// region glivenko
	ys := append([]float64(nil), xs...)
	sort.Float64s(ys)
	n := float64(len(ys))
	d := 0.0
	for i, y := range ys {
		f := F(y)
		d = max(d, float64(i+1)/n-f, f-float64(i)/n) // after and before the jump
	}
	return d
	// endregion
}

// RunningMeans returns S_n / n at the places ns for i.i.d. draws of sample.
func RunningMeans(rng *rand.Rand, sample func(*rand.Rand) float64, ns []int) []float64 {
	out := make([]float64, 0, len(ns))
	s, k := 0.0, 0
	for _, n := range ns {
		for k < n {
			k++
			s += sample(rng)
		}
		out = append(out, s/float64(n))
	}
	return out
}

// Cauchy draws a standard Cauchy variable tan(pi (U - 1/2)).
func Cauchy(rng *rand.Rand) float64 { return math.Tan(math.Pi * (rng.Float64() - 0.5)) }

// Normal draws a standard normal variable.
func Normal(rng *rand.Rand) float64 { return rng.NormFloat64() }

// RenewalRate returns N_t / t at the times ts, for a renewal process whose
// gaps are gamma with the integer shape k and the mean k (sums of k standard
// exponentials). N_t counts the renewals in [0, t].
func RenewalRate(rng *rand.Rand, k int, ts []float64) []float64 {
	out := make([]float64, 0, len(ts))
	t, cnt := 0.0, 0
	gap := func() float64 {
		g := 0.0
		for range k {
			g += rng.ExpFloat64()
		}
		return g
	}
	next := gap()
	for _, T := range ts {
		for next <= T {
			cnt++
			next += gap()
		}
		t = T
		out = append(out, float64(cnt)/t)
	}
	return out
}

// LILRatios returns S_n / sqrt(2 n log log n) at the places ns for fair signs.
func LILRatios(rng *rand.Rand, ns []int) []float64 {
	out := make([]float64, 0, len(ns))
	s, k := 0.0, 0
	for _, n := range ns {
		for k < n {
			k++
			s += Sign(rng)
		}
		x := float64(n)
		out = append(out, s/math.Sqrt(2*x*math.Log(math.Log(x))))
	}
	return out
}

// HarmonicSample returns m samples of the partial sum sum_{k<=K} eps_k / k.
func HarmonicSample(rng *rand.Rand, K, m int) []float64 {
	out := make([]float64, m)
	for i := range out {
		s := 0.0
		for k := 1; k <= K; k++ {
			s += Sign(rng) / float64(k)
		}
		out[i] = s
	}
	return out
}

// LevyExact returns P(max_{k<=n} S_k >= lambda) and P(S_n >= lambda) for n
// fair signs, by a count over the 2^n paths.
func LevyExact(n, lambda int) (pmax, pend float64) {
	hm, he := 0, 0
	for x := 0; x < 1<<n; x++ {
		s, m := 0, math.MinInt
		for k := range n {
			s += 2*(x>>k&1) - 1
			m = max(m, s)
		}
		if m >= lambda {
			hm++
		}
		if s >= lambda {
			he++
		}
	}
	d := float64(int(1) << n)
	return float64(hm) / d, float64(he) / d
}

// StayExact returns P(max_{k<=n} |S_k| <= lambda) for n fair signs, by a
// recursion over the law of S_k on the paths that stay in [-lambda, lambda],
// and the bound (lambda + 1)^2 / n of the lower maximal inequality.
func StayExact(n, lambda int) (p, bound float64) {
	w := 2*lambda + 1
	q := make([]float64, w) // q[j]: P(S_k = j - lambda and the path stayed in)
	q[lambda] = 1
	for range n {
		r := make([]float64, w)
		for j, v := range q {
			if j > 0 {
				r[j-1] += v / 2
			}
			if j < w-1 {
				r[j+1] += v / 2
			}
		}
		q = r
	}
	for _, v := range q {
		p += v
	}
	l := float64(lambda + 1)
	return p, l * l / float64(n)
}

// RandomExponentVar returns sum_{n<=N} Var(X_n) for X_n = eps_n n^{-1/2-U_n}
// with a fair sign eps_n and U_n uniform on [0, 1]. The variance is
// E[n^{-1-2U}] = (1 - n^{-2}) / (2 n log n) for n >= 2, and 1 for n = 1.
func RandomExponentVar(N int) float64 {
	v := 1.0
	for n := 2; n <= N; n++ {
		x := float64(n)
		v += (1 - 1/(x*x)) / (2 * x * math.Log(x))
	}
	return v
}

// TableLaw is the law of the compute exercise. X_n is n with probability
// q_n = 1/(2n^2), and otherwise n^{-0.6} or -n^{-0.6}, with the conditional
// probabilities 1/2 + n^{-b}/4 and 1/2 - n^{-b}/4.
func TableLaw(b float64) Law {
	return func(n int) ([]float64, []float64) {
		x := float64(n)
		q := 1 / (2 * x * x)
		t := math.Pow(x, -0.6)
		h := math.Pow(x, -b) / 4
		return []float64{x, t, -t}, []float64{q, (1 - q) * (0.5 + h), (1 - q) * (0.5 - h)}
	}
}

// SeriesPath returns the partial sums of sum X_n at the places ns, for
// independent X_n with the discrete laws law(n).
func SeriesPath(rng *rand.Rand, law Law, ns []int) []float64 {
	out := make([]float64, 0, len(ns))
	s, k := 0.0, 0
	for _, n := range ns {
		for k < n {
			k++
			vals, probs := law(k)
			u, i := rng.Float64(), 0
			for i < len(vals)-1 && u >= probs[i] { // walk down the table
				u -= probs[i]
				i++
			}
			s += vals[i]
		}
		out = append(out, s)
	}
	return out
}

// Pareto draws X = U^{-1/alpha}, with P(X > x) = x^{-alpha} for x >= 1. Its
// mean is alpha / (alpha - 1) for alpha > 1, and infinite for alpha <= 1.
func Pareto(alpha float64) func(*rand.Rand) float64 {
	return func(rng *rand.Rand) float64 { return math.Pow(1-rng.Float64(), -1/alpha) }
}

// EntropyRate returns -(1/n) log2 p(X_1, ..., X_n) at the places ns, for
// independent bits that are 1 with probability p.
func EntropyRate(rng *rand.Rand, p float64, ns []int) []float64 {
	out := make([]float64, 0, len(ns))
	l1, l0 := -math.Log2(p), -math.Log2(1-p)
	s, k := 0.0, 0
	for _, n := range ns {
		for k < n {
			k++
			if rng.Float64() < p {
				s += l1
			} else {
				s += l0
			}
		}
		out = append(out, s/float64(n))
	}
	return out
}
