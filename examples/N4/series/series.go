// Package series computes power series solutions of linear equations of
// second order and the Bessel functions J_n (N4 Chapter 6, alg:frob-recurrence
// and alg:frob-bessel).
package series

import (
	"math"
	"math/big"
)

// Recurrence returns the coefficients a_0, ..., a_{n-1} of the power series
// solution of y” + p(t) y' + q(t) y = 0 at t = 0 with y(0) = a0 and
// y'(0) = a1. The slices p and q hold the power series coefficients of p and
// q; missing coefficients are zero.
func Recurrence(p, q []float64, a0, a1 float64, n int) []float64 {
	coef := func(s []float64, k int) float64 {
		if k < len(s) {
			return s[k]
		}
		return 0
	}
	a := make([]float64, n)
	a[0], a[1] = a0, a1
	// region recurrence
	for k := 0; k+2 < n; k++ {
		s := 0.0
		for j := 0; j <= k; j++ {
			s += float64(j+1)*a[j+1]*coef(p, k-j) + a[j]*coef(q, k-j)
		}
		a[k+2] = -s / float64((k+2)*(k+1))
	}
	// endregion
	return a
}

// Eval evaluates the polynomial with the coefficients a at t.
func Eval(a []float64, t float64) float64 {
	s := 0.0
	for k := len(a) - 1; k >= 0; k-- {
		s = s*t + a[k]
	}
	return s
}

// Legendre returns the exact coefficients of the Legendre polynomial P_n,
// from the recurrence a_{k+2} = (k-n)(k+n+1)/((k+2)(k+1)) a_k of Legendre's
// equation, normalized by P_n(1) = 1.
func Legendre(n int) []*big.Rat {
	a := make([]*big.Rat, n+1)
	for k := range a {
		a[k] = new(big.Rat)
	}
	// region legendre
	a[n%2].SetInt64(1)
	for k := n % 2; k+2 <= n; k += 2 {
		r := big.NewRat(int64((k-n)*(k+n+1)), int64((k+2)*(k+1)))
		a[k+2].Mul(a[k], r)
	}
	sum := new(big.Rat)
	for _, c := range a {
		sum.Add(sum, c)
	}
	for _, c := range a {
		c.Quo(c, sum)
	}
	// endregion
	return a
}

// besselSeries sums the series of J_n(x) until the terms are negligible.
func besselSeries(n int, x float64) float64 {
	h := x / 2
	t := 1.0
	for k := 1; k <= n; k++ {
		t *= h / float64(k)
	}
	s := t
	for m := 1; m < 200; m++ {
		t *= -h * h / float64(m*(m+n))
		s += t
		if math.Abs(t) < 1e-17*math.Abs(s) {
			break
		}
	}
	return s
}

// BesselJ returns J_n(x) for an integer n >= 0 and x >= 0. For small x it sums
// the series; otherwise it uses the backward recurrence
// J_{k-1} = (2k/x) J_k - J_{k+1}, normalized by J_0 + 2 J_2 + 2 J_4 + ... = 1.
func BesselJ(n int, x float64) float64 {
	if x == 0 {
		if n == 0 {
			return 1
		}
		return 0
	}
	if x*x < 4*float64(n+1) {
		return besselSeries(n, x)
	}
	// region bessel
	m := int(math.Max(float64(n), x)) + 20 + int(math.Sqrt(40*math.Max(float64(n), x)))
	m += m % 2
	next, cur := 0.0, 1e-300
	norm, jn := 0.0, 0.0
	for k := m; k > 0; k-- {
		prev := 2*float64(k)/x*cur - next
		next, cur = cur, prev
		if k-1 == n {
			jn = cur
		}
		if (k-1)%2 == 0 && k-1 > 0 {
			norm += 2 * cur
		}
		if math.Abs(cur) > 1e250 {
			next, cur, norm, jn = next*1e-250, cur*1e-250, norm*1e-250, jn*1e-250
		}
	}
	norm += cur
	return jn / norm
	// endregion
}
