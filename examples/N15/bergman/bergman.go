// Package bergman computes Bergman kernels of Reinhardt domains in C² from
// the norms of the monomials, and the kernel of an annulus.
package bergman

import "math"

// region kernel

// LogNorm gives the logarithm of ‖z^a w^b‖² on a domain.
type LogNorm func(a, b int) float64

func lgamma(x float64) float64 {
	v, _ := math.Lgamma(x)
	return v
}

// Ball is for |z|² + |w|² < 1, Bidisc for |z|, |w| < 1.
func Ball(a, b int) float64 {
	return 2*math.Log(math.Pi) + lgamma(float64(a+1)) + lgamma(float64(b+1)) - lgamma(float64(a+b+3))
}

func Bidisc(a, b int) float64 {
	return 2*math.Log(math.Pi) - math.Log(float64(a+1)*float64(b+1))
}

// Ellipsoid is for |z|² + |w|⁴ < 1.
func Ellipsoid(a, b int) float64 {
	c := float64(b+3) / 2
	return 2*math.Log(math.Pi) + lgamma(float64(a+1)) + lgamma(c) -
		math.Log(float64(b+1)) - lgamma(float64(a+1)+c)
}

// Diagonal sums |z^a w^b|² / ‖z^a w^b‖² for a, b < n, with x = |z|² > 0
// and y = |w|² > 0.
func Diagonal(norm LogNorm, x, y float64, n int) float64 {
	lx, ly := math.Log(x), math.Log(y)
	s := 0.0
	for a := range n {
		for b := range n {
			s += math.Exp(float64(a)*lx + float64(b)*ly - norm(a, b))
		}
	}
	return s
}

// Limit multiplies the kernel at p - dν by d³. The point p and the normal ν
// have real coordinates.
func Limit(norm LogNorm, p, nu [2]float64, d float64, n int) float64 {
	z, w := p[0]-d*nu[0], p[1]-d*nu[1]
	return d * d * d * Diagonal(norm, z*z, w*w, n)
}

// endregion

// EllipsoidClosed is the closed form of the kernel of |z|² + |w|⁴ < 1 on the
// diagonal, with x = |z|² and y = |w|².
func EllipsoidClosed(x, y float64) float64 {
	s := math.Sqrt(1 - x)
	return (3*s - y) / (2 * math.Pi * math.Pi * math.Pow(s*(s-y), 3))
}

// Annulus gives π t K(z, w) for r < |z| < 1, where t is z times the conjugate
// of w and r² < |t| < 1.
func Annulus(r, t float64) float64 {
	s := 1 / (2 * math.Log(1/r))
	for k := 1; k < 100000; k++ {
		f := float64(k)
		d := f / (1 - math.Pow(r, 2*f)) * (math.Pow(t, f) + math.Pow(r*r/t, f))
		s += d
		if math.Abs(d) < 1e-17 && k > 10 {
			break
		}
	}
	return s
}

// Zero finds |z| with K(z, -z) = 0 on the annulus, between √r and 0.99.
func Zero(r float64) float64 {
	lo, hi := math.Sqrt(r), 0.99
	for range 60 {
		x := (lo + hi) / 2
		if Annulus(r, -x*x) > 0 {
			lo = x
		} else {
			hi = x
		}
	}
	return lo
}
