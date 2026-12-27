// Package singular solves singular integral equations on an interval by
// Chebyshev polynomials: the equation with the finite Hilbert transform, with
// the logarithm, and with a finite part integral. It also has the equation
// a phi + b S phi = f on the unit circle. It has the methods of volume N24,
// Chapter 7.
package singular

import "math"

// First returns the Chebyshev polynomial T_n(x) for |x| <= 1.
func First(n int, x float64) float64 { return math.Cos(float64(n) * math.Acos(x)) }

// Second returns the Chebyshev polynomial of the second kind U_n(x), with
// U_{-1} = 0. The recurrence also works for |x| > 1.
func Second(n int, x float64) float64 {
	before, now := 0.0, 1.0
	if n < 0 {
		return 0
	}
	for k := 0; k < n; k++ {
		before, now = now, 2*x*now-before
	}
	return now
}

// A Density is the function phi(t) = g(t)/sqrt(1-t^2) on (-1, 1), where
// g = D[0] T_0 + D[1] T_1 + ... .
type Density []float64

// Top returns g(x).
func (d Density) Top(x float64) float64 {
	sum := 0.0
	for k, a := range d {
		sum += a * First(k, x)
	}
	return sum
}

// At returns phi(x).
func (d Density) At(x float64) float64 { return d.Top(x) / math.Sqrt(1-x*x) }

// Integral returns the integral of phi over (-1, 1).
func (d Density) Integral() float64 { return math.Pi * d[0] }

// Hilbert returns the finite Hilbert transform of phi at x.
func (d Density) Hilbert(x float64) float64 {
	sum := 0.0
	for k := 1; k < len(d); k++ {
		sum += d[k] * Second(k-1, x)
	}
	return sum
}

// Log returns -1/pi times the integral of log|x-t| phi(t) dt.
func (d Density) Log(x float64) float64 {
	sum := d[0] * math.Ln2
	for k := 1; k < len(d); k++ {
		sum += d[k] * First(k, x) / float64(k)
	}
	return sum
}

// Cosines returns n coefficients c with f = c[0] T_0 + c[1] T_1 + ..., from
// the values of f at the n zeros of T_n.
func Cosines(f func(x float64) float64, n int) []float64 {
	c := make([]float64, n)
	for j := 0; j < n; j++ {
		theta := math.Pi * (float64(j) + 0.5) / float64(n)
		v := f(math.Cos(theta)) / float64(n)
		c[0] += v
		for k := 1; k < n; k++ {
			c[k] += 2 * v * math.Cos(float64(k)*theta)
		}
	}
	return c
}

// Sines returns n coefficients b with f = b[0] U_0 + b[1] U_1 + ..., from the
// values of f at the n zeros of U_n.
func Sines(f func(x float64) float64, n int) []float64 {
	b := make([]float64, n)
	for j := 1; j <= n; j++ {
		theta := math.Pi * float64(j) / float64(n+1)
		v := 2 * f(math.Cos(theta)) * math.Sin(theta) / float64(n+1)
		for k := range b {
			b[k] += v * math.Sin(float64(k+1)*theta)
		}
	}
	return b
}

// Airfoil solves T phi = f with n coefficients of f. The solution is the one
// that is bounded at x = 1.
func Airfoil(f func(x float64) float64, n int) Density {
	// region airfoil
	d := make(Density, n+1)
	for k, b := range Sines(f, n) {
		d[k+1] = b
		d[0] -= b
	}
	return d
	// endregion
}

// Symm solves -1/pi times the integral of log|x-t| phi(t) dt = f(x) on the
// interval from -h to h. With x = h u the density is d.At(u)/h.
func Symm(f func(x float64) float64, h float64, n int) Density {
	// region symm
	d := Density(Cosines(func(u float64) float64 { return f(h * u) }, n))
	for k := 1; k < n; k++ {
		d[k] *= float64(k)
	}
	d[0] /= math.Log(2 / h)
	return d
	// endregion
}

// Crack solves 1/pi times the finite part of the integral of
// phi(t)/(t-x)^2 dt = f(x) and returns the coefficients of
// phi(t) = sqrt(1-t^2) (c[0] U_0 + c[1] U_1 + ...).
func Crack(f func(x float64) float64, n int) []float64 {
	// region crack
	c := Sines(f, n)
	for k := range c {
		c[k] /= -float64(k + 1)
	}
	return c
	// endregion
}

// Opening returns phi(x) for the coefficients of Crack.
func Opening(c []float64, x float64) float64 {
	sum := 0.0
	for k, a := range c {
		sum += a * Second(k, x)
	}
	return sum * math.Sqrt(1-x*x)
}
