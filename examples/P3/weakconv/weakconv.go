// Package weakconv computes the examples of P3 Chapter 5 on weak convergence
// of laws.
//
// It has the law of a standardized binomial count as a list of atoms, the
// means of bounded functions under such a law, the Kolmogorov distance between
// a lattice law and a continuous law computed at the jumps, the Levy distance
// between two distribution functions by bisection on the size of the square,
// the Wasserstein distance of the quantile coupling of Skorokhod, and a
// sampler for the t statistic of normal samples.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package weakconv

import (
	"math"
	"math/rand/v2"
	"sort"
)

// CDF is a distribution function on the real line.
type CDF func(x float64) float64

// Phi is the distribution function of the standard normal law.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// Lattice is a law with finitely many atoms X[i], sorted upwards, with the
// masses P[i].
type Lattice struct {
	X, P []float64
}

// StdBinomial returns the law of (S - n p) / sqrt(n p (1 - p)) for S binomial
// with the parameters n and p. The masses come from the logarithm of the
// binomial coefficient, so n may be large.
func StdBinomial(n int, p float64) Lattice {
	mu, sd := float64(n)*p, math.Sqrt(float64(n)*p*(1-p))
	l := Lattice{make([]float64, n+1), make([]float64, n+1)}
	for k := 0; k <= n; k++ {
		lg := lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1)
		l.P[k] = math.Exp(lg + float64(k)*math.Log(p) + float64(n-k)*math.Log1p(-p))
		l.X[k] = (float64(k) - mu) / sd
	}
	return l
}

func lgamma(n int) float64 {
	v, _ := math.Lgamma(float64(n))
	return v
}

// Mean returns the mean of f under the lattice law.
func (l Lattice) Mean(f func(float64) float64) float64 {
	s := 0.0
	for i, x := range l.X {
		s += l.P[i] * f(x)
	}
	return s
}

// CDF returns the distribution function of the lattice law.
func (l Lattice) CDF() CDF {
	cum := make([]float64, len(l.P))
	c := 0.0
	for i, p := range l.P {
		c += p
		cum[i] = c
	}
	return func(x float64) float64 {
		i := sort.SearchFloat64s(l.X, x) // first atom >= x
		if i < len(l.X) && l.X[i] == x {
			return cum[i]
		}
		if i == 0 {
			return 0
		}
		return cum[i-1]
	}
}

// KolmogorovDistance returns sup_x |G(x) - F(x)| for the lattice law with the
// distribution function G and a continuous F. Between two atoms G is constant
// and F increases, so the supremum is reached at an atom or just before it.
func KolmogorovDistance(l Lattice, F CDF) float64 {
	// region kolmogorov
	d, cum := 0.0, 0.0
	for i, x := range l.X {
		f := F(x)
		d = max(d, math.Abs(f-cum)) // just before the jump: G(x-) = cum
		cum += l.P[i]
		d = max(d, math.Abs(f-cum)) // at the jump: G(x) = cum
	}
	return d
	// endregion
}

// LevyHolds reports whether F(x - e) - e <= G(x) <= F(x + e) + e at all the
// points xs.
func LevyHolds(F, G CDF, xs []float64, e float64) bool {
	for _, x := range xs {
		g := G(x)
		if F(x-e)-e > g || g > F(x+e)+e {
			return false
		}
	}
	return true
}

// LevyDistance returns the Levy distance of F and G, checked at the points xs,
// by bisection on the size e of the square. The distance is at most 1, and
// the condition of LevyHolds only gets weaker as e grows.
func LevyDistance(F, G CDF, xs []float64) float64 {
	// region levy
	lo, hi := 0.0, 1.0 // the condition fails at lo and holds at hi
	for range 60 {
		mid := (lo + hi) / 2
		if LevyHolds(F, G, xs, mid) {
			hi = mid
		} else {
			lo = mid
		}
	}
	return hi
	// endregion
}

// LatticePoints returns the points to check for the Levy distance between a
// lattice law and a continuous law: each atom and a point just before it.
func LatticePoints(l Lattice) []float64 {
	xs := make([]float64, 0, 2*len(l.X))
	for _, x := range l.X {
		xs = append(xs, x-1e-9, x)
	}
	return xs
}

// Grid returns n + 1 equally spaced points from a to b.
func Grid(a, b float64, n int) []float64 {
	xs := make([]float64, n+1)
	for i := range xs {
		xs[i] = a + (b-a)*float64(i)/float64(n)
	}
	return xs
}

// Wasserstein returns the integral of |G - F| over [a, b] by the midpoint rule
// with n cells. For two laws on the line it equals E|G^{-1}(U) - F^{-1}(U)|,
// the mean gap of the quantile coupling.
func Wasserstein(F, G CDF, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := 0.0
	for i := range n {
		x := a + (float64(i)+0.5)*h
		s += math.Abs(G(x) - F(x))
	}
	return s * h
}

// Quantile returns the quantile function inf{x : G(x) >= u} of the lattice law.
func (l Lattice) Quantile(u float64) float64 {
	c := 0.0
	for i, p := range l.P {
		c += p
		if c >= u {
			return l.X[i]
		}
	}
	return l.X[len(l.X)-1]
}

// TStat returns one value of sqrt(n) * mean / s for n standard normal values,
// with the sample standard deviation s.
func TStat(rng *rand.Rand, n int) float64 {
	s, ss := 0.0, 0.0
	for range n {
		x := rng.NormFloat64()
		s += x
		ss += x * x
	}
	m := s / float64(n)
	v := (ss - float64(n)*m*m) / float64(n-1)
	return math.Sqrt(float64(n)) * m / math.Sqrt(v)
}

// TTail returns the fraction of reps values of the t statistic of n normal
// values with |T| > c.
func TTail(rng *rand.Rand, n, reps int, c float64) float64 {
	k := 0
	for range reps {
		if math.Abs(TStat(rng, n)) > c {
			k++
		}
	}
	return float64(k) / float64(reps)
}

// StudentTail returns P(|T| > c) for Student's law with d degrees of freedom,
// by the midpoint rule on the density over [0, c].
func StudentTail(d int, c float64) float64 {
	nu := float64(d)
	l1, _ := math.Lgamma((nu + 1) / 2)
	l2, _ := math.Lgamma(nu / 2)
	k := math.Exp(l1-l2) / math.Sqrt(nu*math.Pi)
	const m = 200000
	h := c / m
	s := 0.0
	for i := range m {
		x := (float64(i) + 0.5) * h
		s += k * math.Pow(1+x*x/nu, -(nu+1)/2)
	}
	return 1 - 2*s*h
}
