package bessel

import "math"

// McMahon returns the first two terms of McMahon's expansion of the zero
// number k of J_nu.
func McMahon(nu float64, k int) float64 {
	b := (float64(k) + nu/2 - 0.25) * math.Pi
	return b - (4*nu*nu-1)/(8*b)
}

// Newton improves a zero of J_nu by Newton's method with
// J_nu' = (nu/x) J_nu - J_{nu+1}. It returns the number of steps too.
func Newton(nu, x float64) (float64, int) {
	// region newton
	for step := 1; ; step++ {
		f := j(nu, x)
		d := f / (nu/x*f - j(nu+1, x))
		x -= d
		if math.Abs(d) < 1e-9*x || step == 30 {
			return x, step
		}
	}
	// endregion
}

// between returns the only zero of J_nu in (lo, hi), where J_nu has different
// signs at the ends. It is Newton's method, with a bisection if a step leaves
// the interval.
func between(nu, lo, hi float64) float64 {
	left := j(nu, lo) > 0
	x := (lo + hi) / 2
	for range 200 {
		f := j(nu, x)
		if (f > 0) == left {
			lo = x
		} else {
			hi = x
		}
		d := f / (nu/x*f - j(nu+1, x))
		if math.Abs(d) < 1e-15*x {
			break
		}
		if x -= d; x <= lo || x >= hi {
			x = (lo + hi) / 2
		}
		if hi-lo < 1e-15*x {
			break
		}
	}
	return x
}

// Zero returns the positive zero number k >= 1 of J_nu, nu > -1. Up to the
// order 15 it uses Newton's method with McMahon's value as start. For larger
// orders it goes up in steps of 1: the zero number k of J_nu is between the
// zeros number k and k + 1 of J_{nu-1}.
func Zero(nu float64, k int) float64 {
	if nu <= 15 {
		x, _ := Newton(nu, McMahon(nu, k))
		return x
	}
	m := int(math.Ceil(nu - 15))
	mu := nu - float64(m)
	z := make([]float64, m+1)
	for i := range z {
		z[i] = Zero(mu, k+i)
	}
	for ; m > 0; m-- {
		mu++
		for i := 0; i < m; i++ {
			z[i] = between(mu, z[i], z[i+1])
		}
	}
	return z[0]
}

// Coefficients returns the first n coefficients of the Fourier-Bessel series
// of f with the functions J_nu(j_{nu,k} r). The integrals use the substitution
// r = 1/(1 + exp(-pi sinh t)) and the trapezoidal rule, which allows a
// singularity of f at the ends.
func Coefficients(f func(float64) float64, nu float64, n int) []float64 {
	const h = 1.0 / 32
	c := make([]float64, n)
	for k := range c {
		z := Zero(nu, k+1)
		for i := -120; i <= 120; i++ {
			t := h * float64(i)
			e := math.Exp(-math.Pi * math.Sinh(t))
			r := 1 / (1 + e)
			w := h * math.Pi * math.Cosh(t) * e * r * r
			if r > 0 && w > 1e-40 {
				c[k] += w * r * f(r) * j(nu, z*r)
			}
		}
		d := j(nu+1, z)
		c[k] *= 2 / (d * d)
	}
	return c
}
