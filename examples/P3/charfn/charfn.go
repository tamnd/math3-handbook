// Package charfn computes the examples of P3 Chapter 6 on characteristic
// functions.
//
// It has seeded samplers for seven laws, the exact characteristic functions of
// these laws, the empirical characteristic function of a sample, the numerical
// inversion of an integrable characteristic function to a density by the
// trapezoid rule, the Irwin-Hall densities of sums of uniform variables, the
// powers phi(t / sqrt(n))^n of the central limit theorem, the two Taylor bounds
// for e^{ix}, and the tail bound of Levy's continuity theorem.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package charfn

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
)

// CF is a characteristic function t -> E[exp(i t X)].
type CF func(t float64) complex128

// Law is a law with a sampler and its exact characteristic function.
type Law struct {
	Name   string
	Sample func(rng *rand.Rand) float64
	Phi    CF
}

// Laws returns the seven laws of the table of the chapter: Bernoulli(0.3),
// binomial(10, 0.3), Poisson(2), uniform on [-1, 1], exponential with mean 1,
// standard normal and standard Cauchy.
func Laws() []Law {
	return []Law{
		{"Bernoulli(0.3)", func(r *rand.Rand) float64 { return bern(r, 0.3) },
			func(t float64) complex128 { return complex(0.7, 0) + 0.3*cmplx.Exp(complex(0, t)) }},
		{"binomial(10, 0.3)", func(r *rand.Rand) float64 {
			s := 0.0
			for i := 0; i < 10; i++ {
				s += bern(r, 0.3)
			}
			return s
		}, func(t float64) complex128 {
			return cmplx.Pow(complex(0.7, 0)+0.3*cmplx.Exp(complex(0, t)), 10)
		}},
		{"Poisson(2)", func(r *rand.Rand) float64 { return poisson(r, 2) },
			func(t float64) complex128 { return cmplx.Exp(2 * (cmplx.Exp(complex(0, t)) - 1)) }},
		{"uniform[-1, 1]", func(r *rand.Rand) float64 { return 2*r.Float64() - 1 },
			func(t float64) complex128 { return complex(sinc(t), 0) }},
		{"exponential(1)", func(r *rand.Rand) float64 { return r.ExpFloat64() },
			func(t float64) complex128 { return 1 / complex(1, -t) }},
		{"normal(0, 1)", func(r *rand.Rand) float64 { return r.NormFloat64() },
			func(t float64) complex128 { return complex(math.Exp(-t*t/2), 0) }},
		{"Cauchy", Cauchy, func(t float64) complex128 { return complex(math.Exp(-math.Abs(t)), 0) }},
	}
}

func bern(r *rand.Rand, p float64) float64 {
	if r.Float64() < p {
		return 1
	}
	return 0
}

func poisson(r *rand.Rand, m float64) float64 {
	k, p, l := 0.0, 1.0, math.Exp(-m)
	for {
		p *= r.Float64()
		if p <= l {
			return k
		}
		k++
	}
}

// Cauchy returns one standard Cauchy value tan(pi (U - 1/2)).
func Cauchy(r *rand.Rand) float64 { return math.Tan(math.Pi * (r.Float64() - 0.5)) }

// sinc returns sin(t) / t, with the value 1 at 0.
func sinc(t float64) float64 {
	if math.Abs(t) < 1e-8 {
		return 1
	}
	return math.Sin(t) / t
}

// Empirical returns the empirical characteristic function of the sample at t,
// the mean of exp(i t x) over the sample.
func Empirical(xs []float64, t float64) complex128 {
	// region empirical
	var c, s float64
	for _, x := range xs {
		c += math.Cos(t * x)
		s += math.Sin(t * x)
	}
	n := float64(len(xs))
	return complex(c/n, s/n)
	// endregion
}

// Draw returns n values of the law.
func Draw(rng *rand.Rand, l Law, n int) []float64 {
	xs := make([]float64, n)
	for i := range xs {
		xs[i] = l.Sample(rng)
	}
	return xs
}

// MaxError returns the largest of |Empirical(xs, t) - phi(t)| over the grid of
// m + 1 points on [-T, T].
func MaxError(xs []float64, phi CF, T float64, m int) float64 {
	e := 0.0
	for j := 0; j <= m; j++ {
		t := -T + 2*T*float64(j)/float64(m)
		e = math.Max(e, cmplx.Abs(Empirical(xs, t)-phi(t)))
	}
	return e
}

// Invert returns the density (1 / 2 pi) int_{-T}^{T} exp(-i t x) phi(t) dt at x,
// by the trapezoid rule with m steps. phi must be integrable.
func Invert(phi CF, x, T float64, m int) float64 {
	// region inversion
	h := 2 * T / float64(m)
	s := 0.0
	for j := 0; j <= m; j++ {
		t := -T + h*float64(j)
		w := 1.0
		if j == 0 || j == m {
			w = 0.5
		}
		s += w * real(cmplx.Exp(complex(0, -t*x))*phi(t))
	}
	return s * h / (2 * math.Pi)
	// endregion
}

// UniformSumCF returns the characteristic function of the sum of k independent
// uniform variables on [0, 1].
func UniformSumCF(k int) CF {
	return func(t float64) complex128 {
		var u complex128
		if math.Abs(t) < 1e-8 {
			u = 1
		} else {
			u = (cmplx.Exp(complex(0, t)) - 1) / complex(0, t)
		}
		return cmplx.Pow(u, complex(float64(k), 0))
	}
}

// IrwinHall returns the density of the sum of k independent uniform variables
// on [0, 1] at x: sum_j (-1)^j C(k, j) (x - j)_+^{k-1} / (k - 1)!.
func IrwinHall(k int, x float64) float64 {
	if x <= 0 || x >= float64(k) {
		return 0
	}
	s, c := 0.0, 1.0
	for j := 0; j <= k && float64(j) < x; j++ {
		s += sign(j) * c * math.Pow(x-float64(j), float64(k-1))
		c = c * float64(k-j) / float64(j+1)
	}
	f := 1.0
	for i := 2; i < k; i++ {
		f *= float64(i)
	}
	return s / f
}

func sign(j int) float64 {
	if j%2 == 1 {
		return -1
	}
	return 1
}

// CLTPower returns phi(t / sqrt(n))^n for the uniform law on [-sqrt 3, sqrt 3],
// which has the mean 0 and the variance 1.
func CLTPower(n int, t float64) float64 {
	s := t / math.Sqrt(float64(n)) * math.Sqrt(3)
	return math.Pow(sinc(s), float64(n))
}

// TaylorError returns |exp(ix) - sum_{k <= n} (ix)^k / k!|.
func TaylorError(n int, x float64) float64 {
	var s complex128
	term := complex(1, 0)
	for k := 0; k <= n; k++ {
		s += term
		term *= complex(0, x) / complex(float64(k+1), 0)
	}
	return cmplx.Abs(cmplx.Exp(complex(0, x)) - s)
}

// TaylorBound returns min(|x|^{n+1} / (n + 1)!, 2 |x|^n / n!).
func TaylorBound(n int, x float64) float64 {
	a := math.Abs(x)
	f := 1.0
	for i := 2; i <= n; i++ {
		f *= float64(i)
	}
	return math.Min(math.Pow(a, float64(n+1))/(f*float64(n+1)), 2*math.Pow(a, float64(n))/f)
}

// TailBound returns (1 / u) int_{-u}^{u} (1 - Re phi(t)) dt by Simpson's rule
// with m (even) steps. Levy's bound says that it is at least P(|X| > 2 / u).
func TailBound(phi CF, u float64, m int) float64 {
	h := 2 * u / float64(m)
	s := 0.0
	for j := 0; j <= m; j++ {
		t := -u + h*float64(j)
		w := 2.0
		if j == 0 || j == m {
			w = 1
		} else if j%2 == 1 {
			w = 4
		}
		s += w * (1 - real(phi(t)))
	}
	return s * h / 3 / u
}

// LognormalMoment returns E[X^k] = exp(k^2 / 2) for the standard lognormal law.
func LognormalMoment(k int) float64 { return math.Exp(float64(k*k) / 2) }

// PerturbedMoment returns the k-th moment of the density
// f(x) (1 + a sin(2 pi log x)) of the twin of the lognormal law, by the
// midpoint rule in y = log x on [-L, L] with m steps.
func PerturbedMoment(k int, a, L float64, m int) float64 {
	h := 2 * L / float64(m)
	s := 0.0
	for j := 0; j < m; j++ {
		y := -L + h*(float64(j)+0.5)
		s += math.Exp(float64(k)*y-y*y/2) / math.Sqrt(2*math.Pi) * (1 + a*math.Sin(2*math.Pi*y))
	}
	return s * h
}
