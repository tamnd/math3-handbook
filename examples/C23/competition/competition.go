// Package competition computes the examples of C23 Chapter 2 on competition and predation.
//
// It finds the equilibria and eigenvalues of two competing species, integrates systems of
// equations with the Runge-Kutta method of order 4, follows a chemostat with two species,
// computes time averages, the Dulac function and the cycle of the predator model of
// Rosenzweig and MacArthur, and the cyclic system of May and Leonard with its times near
// the three saddles.
package competition

import "math/cmplx"

// Field is the right side of an autonomous system x' = f(x). It writes f(x) into dx.
type Field func(x, dx []float64)

// region rk4
// Step makes one Runge-Kutta step of order 4 of size h for x' = f(x), in place.
func Step(f Field, x []float64, h float64) {
	n := len(x)
	k := make([][]float64, 4)
	for i := range k {
		k[i] = make([]float64, n)
	}
	y := make([]float64, n)
	f(x, k[0])
	for s, c := range []float64{0.5, 0.5, 1} {
		for i := range n {
			y[i] = x[i] + c*h*k[s][i]
		}
		f(y, k[s+1])
	}
	for i := range n {
		x[i] += h / 6 * (k[0][i] + 2*k[1][i] + 2*k[2][i] + k[3][i])
	}
}

// endregion

// Flow returns the state at the time t = n h from the start x0.
func Flow(f Field, x0 []float64, h float64, n int) []float64 {
	x := append([]float64(nil), x0...)
	for range n {
		Step(f, x, h)
	}
	return x
}

// Eig2 returns the two eigenvalues of the real 2 x 2 matrix m.
func Eig2(m [2][2]float64) (complex128, complex128) {
	tr := m[0][0] + m[1][1]
	det := m[0][0]*m[1][1] - m[0][1]*m[1][0]
	s := cmplx.Sqrt(complex(tr*tr/4-det, 0))
	return complex(tr/2, 0) - s, complex(tr/2, 0) + s
}

// Average returns the time average over [0, n h] of each coordinate of the solution
// from x0, with the trapezoid rule on the Runge-Kutta values.
func Average(f Field, x0 []float64, h float64, n int) []float64 {
	x := append([]float64(nil), x0...)
	sum := make([]float64, len(x))
	for range n {
		for i := range x {
			sum[i] += x[i] / 2
		}
		Step(f, x, h)
		for i := range x {
			sum[i] += x[i] / 2
		}
	}
	for i := range sum {
		sum[i] /= float64(n)
	}
	return sum
}

func sq(x float64) float64 { return x * x }
