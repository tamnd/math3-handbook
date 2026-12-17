// Package integrability computes means, tail means and the modes of
// convergence of sequences of random variables, an example of P3 Chapter 2.
//
// It has a mean computed in two ways (as an integral over the sample space
// and as an integral against the law), the empirical tail mean
// E[|X| 1{|X| > K}] that tests uniform integrability, the norms
// (E|X|^p)^{1/p} of Lyapunov's inequality, the tail formula for a mean, the
// four counterexamples of the diagram of the modes of convergence, the L^1
// distance of two normal densities of Scheffé's lemma, and the reweighting of
// a fair coin into a biased one.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package integrability

import (
	"math"
	"math/rand/v2"
	"sort"
)

// ExpQuantile is the quantile function of the exponential law of rate 1,
// the map that carries the uniform law on (0, 1) to the exponential law.
func ExpQuantile(u float64) float64 { return -math.Log1p(-u) }

// MeanOverOmega is the integral of g(Q(ω)) over ω in (0, 1), by the midpoint
// rule with n cells: the mean of g(X) on the sample space (0, 1) with
// Lebesgue measure, where X = Q is the quantile function of the law.
func MeanOverOmega(g, q func(float64) float64, n int) float64 {
	// region omega
	s := 0.0
	for i := range n {
		w := (float64(i) + 0.5) / float64(n) // the midpoint of the cell i
		s += g(q(w))
	}
	return s / float64(n)
	// endregion
}

// MeanAgainstLaw is the integral of g(x) f(x) over [0, b], by the midpoint
// rule with n cells: the mean of g(X) against the law of X with density f.
func MeanAgainstLaw(g, f func(float64) float64, b float64, n int) float64 {
	// region law
	h := b / float64(n)
	s := 0.0
	for i := range n {
		x := (float64(i) + 0.5) * h
		s += g(x) * f(x) * h
	}
	return s
	// endregion
}

// TailMean is the empirical tail mean of the sample at the level K, the
// average of |x| 1{|x| > K} over the sample. A family is uniformly
// integrable when the supremum over the family of the true tail means tends
// to 0 as K grows.
func TailMean(xs []float64, k float64) float64 {
	// region uitail
	s := 0.0
	for _, x := range xs {
		if a := math.Abs(x); a > k {
			s += a
		}
	}
	return s / float64(len(xs))
	// endregion
}

// TailMeans is TailMean at each level of ks, in one pass over the sorted
// absolute values: the suffix sums of the sorted sample give every level.
func TailMeans(xs []float64, ks []float64) []float64 {
	a := make([]float64, len(xs))
	for i, x := range xs {
		a[i] = math.Abs(x)
	}
	sort.Float64s(a)
	suf := make([]float64, len(a)+1) // suf[i] is the sum of a[i:]
	for i := len(a) - 1; i >= 0; i-- {
		suf[i] = suf[i+1] + a[i]
	}
	out := make([]float64, len(ks))
	for j, k := range ks {
		i := sort.Search(len(a), func(i int) bool { return a[i] > k })
		out[j] = suf[i] / float64(len(a))
	}
	return out
}

// Family is a sequence of random variables on one probability space: for
// the index n it draws X_n from the generator.
type Family func(rng *rand.Rand, n int) float64

// Spike is X_n = n 1{U < 1/n}, with E[X_n] = 1 for each n. The mass 1 escapes
// to the top: the family is not uniformly integrable.
func Spike(rng *rand.Rand, n int) float64 {
	if rng.Float64() < 1/float64(n) {
		return float64(n)
	}
	return 0
}

// SqrtSpike is X_n = sqrt(n) 1{U < 1/n}, with E[X_n] = 1/sqrt(n). It is
// bounded in L^2, so it is uniformly integrable.
func SqrtSpike(rng *rand.Rand, n int) float64 {
	if rng.Float64() < 1/float64(n) {
		return math.Sqrt(float64(n))
	}
	return 0
}

// ParetoFamily is X_n with the Pareto law P(X_n > x) = x^{-a} for x >= 1,
// a = 1 + 1/n. Its mean a/(a-1) = n + 1 grows, so it is not uniformly
// integrable.
func ParetoFamily(rng *rand.Rand, n int) float64 {
	a := 1 + 1/float64(n)
	return math.Pow(1-rng.Float64(), -1/a)
}

// SupTailMean estimates sup over n in ns of E[|X_n| 1{|X_n| > K}] with m
// draws for each n, at each level of ks.
func SupTailMean(rng *rand.Rand, fam Family, ns []int, ks []float64, m int) []float64 {
	sup := make([]float64, len(ks))
	xs := make([]float64, m)
	for _, n := range ns {
		for i := range xs {
			xs[i] = fam(rng, n)
		}
		for j, t := range TailMeans(xs, ks) {
			sup[j] = math.Max(sup[j], t)
		}
	}
	return sup
}

// LpNorm is the empirical (E|X|^p)^{1/p} of the sample.
func LpNorm(xs []float64, p float64) float64 {
	s := 0.0
	for _, x := range xs {
		s += math.Pow(math.Abs(x), p)
	}
	return math.Pow(s/float64(len(xs)), 1/p)
}

// LpUniform, LpExp and LpNormal are the exact (E|X|^p)^{1/p} for the uniform
// law on [0, 1], the exponential law of rate 1 and the standard normal law.
func LpUniform(p float64) float64 { return math.Pow(1/(p+1), 1/p) }

// LpExp is the exact (E|X|^p)^{1/p} = Γ(p+1)^{1/p} for the exponential law.
func LpExp(p float64) float64 { return math.Exp(lgamma(p+1) / p) }

// LpNormal is the exact (E|X|^p)^{1/p} for the standard normal law, from
// E|X|^p = 2^{p/2} Γ((p+1)/2) / sqrt(π).
func LpNormal(p float64) float64 {
	return math.Exp((p/2*math.Ln2 + lgamma((p+1)/2) - 0.5*math.Log(math.Pi)) / p)
}

func lgamma(x float64) float64 {
	v, _ := math.Lgamma(x)
	return v
}

// TailIntegral is the integral over t >= 0 of the empirical survival
// function, the fraction of the sample above t. For a sample of nonnegative
// numbers it equals the sample mean: the tail formula E[X] = ∫ P(X > t) dt
// for the empirical law.
func TailIntegral(xs []float64) float64 {
	// region tail
	a := append([]float64(nil), xs...)
	sort.Float64s(a)
	n := float64(len(a))
	s, prev := 0.0, 0.0
	for i, x := range a {
		s += (x - prev) * (n - float64(i)) / n // n - i points lie above t in (prev, x)
		prev = x
	}
	return s
	// endregion
}

// Typewriter is the n-th indicator of the typewriter sequence at ω: n = 2^k + j
// with 0 <= j < 2^k is the indicator of [j 2^{-k}, (j+1) 2^{-k}). It tends to 0
// in probability and in L^1, and at no point of [0, 1).
func Typewriter(w float64, n int) float64 {
	k := 0
	for 1<<(k+1) <= n {
		k++
	}
	j := n - 1<<k
	lo := float64(j) / float64(int(1)<<k)
	hi := float64(j+1) / float64(int(1)<<k)
	if lo <= w && w < hi {
		return 1
	}
	return 0
}

// Mode is one counterexample of the diagram of the modes: Path draws one
// sample point and returns the sequence n -> X_n(ω) at that point.
type Mode struct {
	Name string
	Path func(rng *rand.Rand) func(n int) float64
}

// Modes are the four counterexamples: the spike n 1{U < 1/n} (almost surely
// but not in L^1), the typewriter (in L^1 but not almost surely), independent
// indicators with P(X_n = 1) = 1/n (in probability but not almost surely),
// and X_n = 1 - X for a fair coin X (in law to X but not in probability).
var Modes = []Mode{
	{"spike", func(rng *rand.Rand) func(int) float64 {
		u := rng.Float64()
		return func(n int) float64 {
			if u < 1/float64(n) {
				return float64(n)
			}
			return 0
		}
	}},
	{"typewriter", func(rng *rand.Rand) func(int) float64 {
		w := rng.Float64()
		return func(n int) float64 { return Typewriter(w, n) }
	}},
	{"independent", func(rng *rand.Rand) func(int) float64 {
		// one generator for the path, so that X_n is a fresh uniform for each n
		path := rand.New(rand.NewPCG(rng.Uint64(), rng.Uint64()))
		var memo []float64
		return func(n int) float64 {
			for len(memo) < n {
				memo = append(memo, path.Float64())
			}
			if memo[n-1] < 1/float64(n) {
				return 1
			}
			return 0
		}
	}},
	{"flip", func(rng *rand.Rand) func(int) float64 {
		x := float64(rng.Uint64() >> 63)
		return func(int) float64 { return 1 - x } // the limit X is x, and |X_n - X| = 1
	}},
}

// ModeStats are the frequencies of one counterexample over m paths at the
// index n: Far is the fraction of paths with |X_n - X| > eps, Mean is the
// average of |X_n - X|, and Settled is the fraction of paths with
// |X_k - X| <= eps for each k in [n, 4n].
type ModeStats struct{ Far, Mean, Settled float64 }

// RunMode simulates the counterexample md on m paths at the index n. The
// limit X is 0 for the first three and the coin x for the flip.
func RunMode(rng *rand.Rand, md Mode, n, m int, eps float64) ModeStats {
	// region modes
	var st ModeStats
	for range m {
		x := md.Path(rng)
		lim := 0.0
		if md.Name == "flip" {
			lim = 1 - x(1) // the coin x itself
		}
		d := math.Abs(x(n) - lim)
		st.Mean += d
		if d > eps {
			st.Far++
		}
		settled := true
		for k := n; k <= 4*n && settled; k++ {
			settled = math.Abs(x(k)-lim) <= eps
		}
		if settled {
			st.Settled++
		}
	}
	fm := float64(m)
	return ModeStats{st.Far / fm, st.Mean / fm, st.Settled / fm}
	// endregion
}

// NormalL1 is the L^1 distance of the normal densities N(μ, 1) and N(0, 1),
// 2 (2 Φ(|μ|/2) - 1), the quantity that tends to 0 in Scheffé's lemma.
func NormalL1(mu float64) float64 {
	return 2 * math.Erf(math.Abs(mu)/(2*math.Sqrt2))
}

// NormalL1Numeric is the same distance by the midpoint rule on [-12, 12].
func NormalL1Numeric(mu float64, n int) float64 {
	phi := func(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }
	h := 24 / float64(n)
	s := 0.0
	for i := range n {
		x := -12 + (float64(i)+0.5)*h
		s += math.Abs(phi(x-mu)-phi(x)) * h
	}
	return s
}

// TiltMean estimates the mean of f(heads) under the biased coin Q with
// P(head) = p, from m runs of n fair tosses each weighted by the density
// Z = dQ/dP = (2p)^{heads} (2(1-p))^{tails}. It returns the estimate and the
// average weight, which should be near 1.
func TiltMean(rng *rand.Rand, n int, p float64, m int, f func(int) float64) (mean, avgZ float64) {
	// region tilt
	for range m {
		h := 0
		for range n {
			h += int(rng.Uint64() >> 63)
		}
		z := math.Pow(2*p, float64(h)) * math.Pow(2*(1-p), float64(n-h))
		mean += f(h) * z
		avgZ += z
	}
	return mean / float64(m), avgZ / float64(m)
	// endregion
}

// RandomSumMean estimates E[X_1 + ... + X_N] for N Poisson with mean lam and
// X_i exponential of rate 1, independent of N, from m runs.
func RandomSumMean(rng *rand.Rand, lam float64, m int) float64 {
	s := 0.0
	for range m {
		// N by counting exponential gaps of rate lam before time 1
		n, t := 0, rng.ExpFloat64()/lam
		for t < 1 {
			n++
			t += rng.ExpFloat64() / lam
		}
		for range n {
			s += rng.ExpFloat64()
		}
	}
	return s / float64(m)
}
