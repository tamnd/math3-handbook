// Package clt computes the examples of P3 Chapter 7 on the Lindeberg-Feller
// central limit theorem.
//
// It counts the cycles and the records of seeded random permutations, computes
// the exact law of the number of cycles as a sum of independent Bernoulli(1/k)
// variables, evaluates Lindeberg's sum L_n(eps) for an array of discrete laws,
// computes the exact Kolmogorov distance between a lattice law and the normal
// law, simulates Pearson's statistic for a die, samples symmetric stable laws
// by the method of Chambers, Mallows and Stuck, and samples Pareto sums.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package clt

import (
	"math"
	"math/rand/v2"
)

// Phi is the standard normal distribution function.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// CycleCount returns the number of cycles of a uniform random permutation of
// {0, ..., n-1}.
func CycleCount(rng *rand.Rand, n int) int {
	perm := rng.Perm(n)
	seen := make([]bool, n)
	cycles := 0
	for i := 0; i < n; i++ {
		if seen[i] {
			continue
		}
		cycles++
		for j := i; !seen[j]; j = perm[j] {
			seen[j] = true
		}
	}
	return cycles
}

// RecordCount returns the number of records of a uniform random permutation
// of {0, ..., n-1}: the positions whose value is larger than all values before.
func RecordCount(rng *rand.Rand, n int) int {
	perm := rng.Perm(n)
	best, records := -1, 0
	for _, v := range perm {
		if v > best {
			best, records = v, records+1
		}
	}
	return records
}

// CycleLaw returns the exact law of the number of cycles of a uniform random
// permutation of n elements: p[k] = P(K_n = k) for k = 0, ..., n. It
// convolves the laws of independent Bernoulli(1/k) variables, k = 1, ..., n.
func CycleLaw(n int) []float64 {
	// region cycles
	p := make([]float64, n+1)
	p[0] = 1
	for k := 1; k <= n; k++ {
		q := 1 / float64(k)
		for j := k; j >= 1; j-- {
			p[j] = (1-q)*p[j] + q*p[j-1]
		}
		p[0] *= 1 - q
	}
	return p
	// endregion
}

// Stirling1 returns the unsigned Stirling numbers of the first kind c(n, k)
// for k = 0, ..., n, by the recurrence c(m+1, k) = m c(m, k) + c(m, k-1).
func Stirling1(n int) []float64 {
	c := []float64{1}
	for m := 0; m < n; m++ {
		d := make([]float64, m+2)
		for k := 0; k <= m+1; k++ {
			if k <= m {
				d[k] += float64(m) * c[k]
			}
			if k >= 1 {
				d[k] += c[k-1]
			}
		}
		c = d
	}
	return c
}

// Harmonic returns H_n = sum 1/k and H2_n = sum 1/k^2 for k = 1, ..., n.
func Harmonic(n int) (h, h2 float64) {
	for k := 1; k <= n; k++ {
		h += 1 / float64(k)
		h2 += 1 / float64(k*k)
	}
	return h, h2
}

// KolmogorovLattice returns sup_x |F(x) - Phi((x - m) / s)| for the law with
// the masses p[k] at the integers k = 0, ..., len(p)-1. The supremum is taken
// at the atoms, from both sides.
func KolmogorovLattice(p []float64, m, s float64) float64 {
	worst, cum := 0.0, 0.0
	for k, pk := range p {
		g := Phi((float64(k) - m) / s)
		worst = math.Max(worst, math.Abs(cum-g)) // F just below k
		cum += pk
		worst = math.Max(worst, math.Abs(cum-g)) // F at k
	}
	return worst
}

// Discrete is a law with finitely many values.
type Discrete struct {
	Values, Probs []float64
}

// Lindeberg returns Lindeberg's sum L_n(eps) for independent variables with
// the given laws: the part of the variance s_n^2 that comes from the values
// with |X_k - E X_k| > eps s_n.
func Lindeberg(laws []Discrete, eps float64) float64 {
	// region lindeberg
	means := make([]float64, len(laws))
	s2 := 0.0
	for i, law := range laws {
		for j, x := range law.Values {
			means[i] += law.Probs[j] * x
		}
		for j, x := range law.Values {
			d := x - means[i]
			s2 += law.Probs[j] * d * d
		}
	}
	cut, tail := eps*math.Sqrt(s2), 0.0
	for i, law := range laws {
		for j, x := range law.Values {
			if d := x - means[i]; math.Abs(d) > cut {
				tail += law.Probs[j] * d * d
			}
		}
	}
	return tail / s2
	// endregion
}

// CycleArray returns the laws of the Bernoulli(1/k) terms, k = 1, ..., n, of
// the number of cycles.
func CycleArray(n int) []Discrete {
	laws := make([]Discrete, n)
	for k := 1; k <= n; k++ {
		q := 1 / float64(k)
		laws[k-1] = Discrete{[]float64{0, 1}, []float64{1 - q, q}}
	}
	return laws
}

// SignArray returns the laws of the terms a_k e_k, k = 1, ..., n, with fair
// signs e_k and the weights a_k = k^b.
func SignArray(n int, b float64) []Discrete {
	laws := make([]Discrete, n)
	for k := 1; k <= n; k++ {
		a := math.Pow(float64(k), b)
		laws[k-1] = Discrete{[]float64{-a, a}, []float64{0.5, 0.5}}
	}
	return laws
}

// RareArray returns the laws of X_k = k or -k with the probabilities
// 1/(2k^2) each and 0 otherwise, k = 1, ..., n. Each has the variance 1.
func RareArray(n int) []Discrete {
	laws := make([]Discrete, n)
	for k := 1; k <= n; k++ {
		x, q := float64(k), 1/(2*float64(k)*float64(k))
		laws[k-1] = Discrete{[]float64{-x, 0, x}, []float64{q, 1 - 2*q, q}}
	}
	return laws
}

// Binomial returns the masses of the binomial law with the parameters n and p.
func Binomial(n int, p float64) []float64 {
	b := make([]float64, n+1)
	lg, _ := math.Lgamma(float64(n + 1))
	for k := 0; k <= n; k++ {
		l1, _ := math.Lgamma(float64(k + 1))
		l2, _ := math.Lgamma(float64(n - k + 1))
		b[k] = math.Exp(lg - l1 - l2 + float64(k)*math.Log(p) + float64(n-k)*math.Log1p(-p))
	}
	return b
}

// BerryEsseenBinomial returns the exact distance sup_x |P(Z_n <= x) - Phi(x)|
// for the standardized binomial(n, p) law.
func BerryEsseenBinomial(n int, p float64) float64 {
	// region berryesseen
	m, s := float64(n)*p, math.Sqrt(float64(n)*p*(1-p))
	return KolmogorovLattice(Binomial(n, p), m, s)
	// endregion
}

// Pearson returns Pearson's statistic sum (O_i - n p_i)^2 / (n p_i) for n
// rolls of a fair die.
func Pearson(rng *rand.Rand, n int) float64 {
	var o [6]float64
	for i := 0; i < n; i++ {
		o[rng.IntN(6)]++
	}
	e, x := float64(n)/6, 0.0
	for _, c := range o {
		x += (c - e) * (c - e) / e
	}
	return x
}

// Stable returns one value of the symmetric stable law with the
// characteristic function exp(-|t|^alpha), 0 < alpha <= 2, by the method of
// Chambers, Mallows and Stuck.
func Stable(rng *rand.Rand, alpha float64) float64 {
	v := math.Pi * (rng.Float64() - 0.5)
	w := rng.ExpFloat64()
	if alpha == 1 {
		return math.Tan(v)
	}
	return math.Sin(alpha*v) / math.Pow(math.Cos(v), 1/alpha) *
		math.Pow(math.Cos(v-alpha*v)/w, (1-alpha)/alpha)
}

// Pareto returns one value with the density alpha x^(-alpha-1) on [1, inf).
func Pareto(rng *rand.Rand, alpha float64) float64 {
	return math.Pow(1-rng.Float64(), -1/alpha)
}

// ParetoSum returns (S_n - n mu) / n^(1/alpha) for n independent Pareto
// values with 1 < alpha < 2, where mu = alpha / (alpha - 1) is their mean.
func ParetoSum(rng *rand.Rand, n int, alpha float64) float64 {
	s := 0.0
	for i := 0; i < n; i++ {
		s += Pareto(rng, alpha)
	}
	mu := alpha / (alpha - 1)
	return (s - float64(n)*mu) / math.Pow(float64(n), 1/alpha)
}

// SymParetoSum returns S_n / n^(1/alpha) for n independent symmetric Pareto
// values: a fair sign times a Pareto value with the index alpha, 0 < alpha < 2.
func SymParetoSum(rng *rand.Rand, n int, alpha float64) float64 {
	s := 0.0
	for i := 0; i < n; i++ {
		x := Pareto(rng, alpha)
		if rng.IntN(2) == 0 {
			x = -x
		}
		s += x
	}
	return s / math.Pow(float64(n), 1/alpha)
}

// StableConstant returns c_alpha = alpha * int_0^inf (1 - cos u) u^(-alpha-1) du.
// On [0, 1] it sums the series of 1 - cos u term by term; on [1, U] with
// U = 2000 pi it uses Simpson's rule; the tail beyond U is about U^(-alpha) / alpha.
func StableConstant(alpha float64) float64 {
	head, term := 0.0, 1.0
	for k := 1; k <= 20; k++ {
		term /= float64((2*k - 1) * (2 * k)) // term = 1 / (2k)!
		sign := 1.0
		if k%2 == 0 {
			sign = -1
		}
		head += sign * term / (float64(2*k) - alpha)
	}
	u0, u1 := 1.0, 2000*math.Pi
	m := 4000000
	h := (u1 - u0) / float64(m)
	f := func(u float64) float64 { return (1 - math.Cos(u)) * math.Pow(u, -alpha-1) }
	s := f(u0) + f(u1)
	for i := 1; i < m; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * f(u0+float64(i)*h)
	}
	return alpha * (head + s*h/3 + math.Pow(u1, -alpha)/alpha)
}

// HeavyCDF returns P(S_n <= x) for the array with n fair signs of the size
// 1/(2 sqrt n) and one more fair sign of the size sqrt(3)/2. The signs carry
// the variance 1/4 together, and the heavy term carries 3/4.
func HeavyCDF(n int, x float64) float64 {
	b := Binomial(n, 0.5)
	a := math.Sqrt(3) / 2
	p := 0.0
	for j, bj := range b {
		y := float64(2*j-n) / (2 * math.Sqrt(float64(n)))
		for _, h := range []float64{-a, a} {
			if y+h <= x {
				p += bj / 2
			}
		}
	}
	return p
}

// HeavyLimit returns the limit of HeavyCDF: the mixture of the normal laws
// with the means -sqrt(3)/2 and sqrt(3)/2 and the variance 1/4.
func HeavyLimit(x float64) float64 {
	a := math.Sqrt(3) / 2
	return 0.5*Phi(2*(x-a)) + 0.5*Phi(2*(x+a))
}
