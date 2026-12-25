// Package zeta has the programs of Chapter 2 of T3: the Riemann zeta function by the summation formula of Euler and
// Maclaurin with a proved bound for the error, the gamma function by Stirling's formula, the factor of the functional
// equation, Riemann's xi function, and the zeros on the critical line as changes of sign of the function Z(t).
//
// The bounds are those of the theorems. They do not count the rounding of the floating point numbers, which is about
// 1e-15 for each operation, so a result with a long sum has about 12 correct digits.
package zeta

import (
	"math"
	"math/big"
	"math/cmplx"
	"sync"
)

// MaxBernoulli is the largest index that Bernoulli accepts.
const MaxBernoulli = 128

var bernoulli [MaxBernoulli + 1]float64
var once sync.Once

// Bernoulli returns the number B_n for 0 <= n <= MaxBernoulli, with B_1 = -1/2. The numbers come from the exact
// recursion sum_{k=0}^{n} C(n+1, k) B_k = 0.
func Bernoulli(n int) float64 {
	once.Do(func() {
		b := make([]*big.Rat, MaxBernoulli+1)
		for m := range b {
			sum := new(big.Rat)
			if m == 0 {
				sum.SetInt64(-1)
			}
			for k := 0; k < m; k++ {
				c := new(big.Rat).SetInt(new(big.Int).Binomial(int64(m+1), int64(k)))
				sum.Add(sum, c.Mul(c, b[k]))
			}
			b[m] = sum.Quo(sum, big.NewRat(-int64(m+1), 1))
			bernoulli[m], _ = b[m].Float64()
		}
	})
	return bernoulli[n]
}

// PeriodicBernoulli returns B_k({x}), the value of the Bernoulli polynomial B_k at the fractional part of x.
func PeriodicBernoulli(k int, x float64) float64 {
	x -= math.Floor(x)
	sum, c := 0.0, 1.0
	for j := 0; j <= k; j++ {
		sum = sum*x + c*Bernoulli(j)
		c = c * float64(k-j) / float64(j+1)
	}
	return sum
}

// Power returns n^{-s} for a real number n > 0.
func Power(n float64, s complex128) complex128 {
	l := math.Log(n)
	sin, cos := math.Sincos(-imag(s) * l)
	r := math.Exp(-real(s) * l)
	return complex(r*cos, r*sin)
}

// EulerMaclaurin returns the finite sum of thm:anzf-zeta-em for ζ(s) with the parameters N >= 1 and K >= 0, and the
// bound of the theorem for its error. It needs s != 1 and Re s > -2K - 1.
func EulerMaclaurin(s complex128, N, K int) (value complex128, bound float64) {
	// region em
	x := float64(N)
	for n := 1; n < N; n++ {
		value += Power(float64(n), s)
	}
	p := Power(x, s)
	value += p*complex(x, 0)/(s-1) + p/2
	c := p * s / complex(2*x, 0) // the term of index k without its Bernoulli number, here for k = 1
	for k := 1; k <= K; k++ {
		value += complex(Bernoulli(2*k), 0) * c
		a := s + complex(float64(2*k-1), 0)
		c *= a * (a + 1) / complex(x*x*float64((2*k+1)*(2*k+2)), 0)
	}
	m := float64(2*K + 1)
	next := math.Abs(Bernoulli(2*K+2)) * cmplx.Abs(c)
	bound = next * cmplx.Abs(s+complex(m, 0)) / (real(s) + m)
	return value, bound
	// endregion
}

// LeastN returns the least N for which the bound of EulerMaclaurin with the parameter K is at most eps.
func LeastN(s complex128, K int, eps float64) int {
	ok := func(N int) bool {
		x := float64(N)
		c := cmplx.Abs(s) / 2 * math.Exp(-(real(s)+1)*math.Log(x))
		for k := 1; k <= K; k++ {
			a := s + complex(float64(2*k-1), 0)
			c *= cmplx.Abs(a) * cmplx.Abs(a+1) / (x * x * float64((2*k+1)*(2*k+2)))
		}
		m := float64(2*K + 1)
		return math.Abs(Bernoulli(2*K+2))*c*cmplx.Abs(s+complex(m, 0))/(real(s)+m) <= eps
	}
	hi := 1
	for !ok(hi) {
		hi *= 2
	}
	lo := hi / 2 // the bound at lo is too large, or lo = 0
	for hi-lo > 1 {
		if m := (lo + hi) / 2; ok(m) {
			hi = m
		} else {
			lo = m
		}
	}
	return hi
}

// Zeta returns ζ(s) for s != 1. It uses EulerMaclaurin with K = 20 and N near |s|/2 for Re s >= 0, and the functional
// equation for Re s < 0.
func Zeta(s complex128) complex128 {
	if real(s) < 0 {
		return Factor(s) * Zeta(1-s)
	}
	v, _ := EulerMaclaurin(s, int(cmplx.Abs(s)/2)+12, 20)
	return v
}

// Approximation returns the sum of n^{-s} for n <= x plus x^{1-s}/(s-1), as in lem:anzf-approximation.
func Approximation(s complex128, x float64) complex128 {
	var sum complex128
	for n := 1.0; n <= x; n++ {
		sum += Power(n, s)
	}
	return sum + Power(x, s-1)/(s-1)
}

// MeanSquare returns the mean of |ζ(sigma + it)|² for 1 <= t <= T by Simpson's rule with steps of length at most h.
func MeanSquare(sigma, T, h float64) float64 {
	n := 2 * int(math.Ceil((T-1)/(2*h)))
	h = (T - 1) / float64(n)
	sum := 0.0
	for i := 0; i <= n; i++ {
		w := 2.0
		if i == 0 || i == n {
			w = 1
		} else if i%2 == 1 {
			w = 4
		}
		a := cmplx.Abs(Zeta(complex(sigma, 1+float64(i)*h)))
		sum += w * a * a
	}
	return sum * h / 3 / (T - 1)
}
