// Package sobolev computes energies of functions in the disc and in the ball,
// for the first chapter of N11 Elliptic Equations.
package sobolev

import (
	"math"
	"math/cmplx"
)

// region series

// SeriesEnergy returns pi times the sum of k(a_k^2 + b_k^2). The slices hold
// the coefficients from k = 1 on, and they have the same length.
func SeriesEnergy(a, b []float64) float64 {
	sum := 0.0
	for i := range a {
		sum += float64(i+1) * (a[i]*a[i] + b[i]*b[i])
	}
	return math.Pi * sum
}

// endregion

// Extension returns the harmonic extension at (r, theta) without the constant
// term. It uses that r^k cos(k theta) and r^k sin(k theta) are the parts of z^k.
func Extension(a, b []float64, r, theta float64) float64 {
	z := cmplx.Rect(r, theta)
	sum, p := 0.0, complex(1, 0)
	for i := range a {
		p *= z
		sum += a[i]*real(p) + b[i]*imag(p)
	}
	return sum
}

// JumpExtension returns the harmonic function in the disc with the boundary
// values 1 on the upper and -1 on the lower half of the circle.
func JumpExtension(r, theta float64) float64 {
	y := 2 * r * math.Sin(theta)
	if math.Abs(y) < 1e-12 {
		return 0 // the center line, and the mean value at the two jumps
	}
	return 2 / math.Pi * math.Atan2(y, 1-r*r)
}

// region grid

// GridEnergy adds the squares of the quotients of differences of u over the
// cells of a polar grid with n steps in r and m steps in theta.
func GridEnergy(u func(r, theta float64) float64, n, m int) float64 {
	h, k := 1/float64(n), 2*math.Pi/float64(m)
	sum := 0.0
	old := make([]float64, m+1) // the row for the radius r - h
	for j := range old {
		old[j] = u(0, float64(j)*k)
	}
	for i := 1; i <= n; i++ {
		r := float64(i) * h
		weight := 1.0
		if i == n {
			weight = 0.5 // the trapezoidal rule at r = 1
		}
		now := make([]float64, m+1)
		for j := range now {
			now[j] = u(r, float64(j)*k)
		}
		for j := 0; j < m; j++ {
			ur := (now[j] - old[j]) / h
			ut := (now[j+1] - now[j]) / k
			sum += (ur*ur*(r-h/2) + weight*ut*ut/r) * h * k
		}
		old = now
	}
	return sum
}

// endregion

// region power

// PowerEnergy returns the energy of |x|^(-a) in the unit ball of space outside
// the ball of radius eps, by Simpson's rule with n steps in s = log(1/r).
func PowerEnergy(a, eps float64, n int) float64 {
	h := math.Log(1/eps) / float64(n)
	sum := 0.0
	for i := 0; i <= n; i++ {
		weight := 2.0
		if i == 0 || i == n {
			weight = 1
		} else if i%2 == 1 {
			weight = 4
		}
		sum += weight * math.Exp((2*a-1)*float64(i)*h)
	}
	return 4 * math.Pi * a * a * sum * h / 3
}

// endregion

// Ratio returns the quotient of two increments of the energy when eps is
// halved twice. The energy is finite exactly if this number is below 1.
func Ratio(a, eps float64, n int) float64 {
	e0, e1, e2 := PowerEnergy(a, eps, n), PowerEnergy(a, eps/2, n), PowerEnergy(a, eps/4, n)
	return (e2 - e1) / (e1 - e0)
}
