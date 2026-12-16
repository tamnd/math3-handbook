// Package floquet computes monodromy matrices of linear systems with periodic
// coefficients and the stability chart of the Mathieu equation (N4 Chapter 5,
// alg:lvar-monodromy and alg:lvar-mathieu-chart).
package floquet

import "math"

// Coeff gives the matrix A(t) of x' = A(t) x as a slice of n rows.
type Coeff func(t float64) [][]float64

// mul returns the product A X of two n by n matrices.
func mul(a, x [][]float64) [][]float64 {
	n := len(a)
	p := make([][]float64, n)
	for i := range p {
		p[i] = make([]float64, n)
		for k := 0; k < n; k++ {
			for j := 0; j < n; j++ {
				p[i][j] += a[i][k] * x[k][j]
			}
		}
	}
	return p
}

// add returns X + h K.
func add(x [][]float64, h float64, k [][]float64) [][]float64 {
	s := make([][]float64, len(x))
	for i := range x {
		s[i] = make([]float64, len(x[i]))
		for j := range x[i] {
			s[i][j] = x[i][j] + h*k[i][j]
		}
	}
	return s
}

// Monodromy integrates X' = A(t) X, X(0) = I, over [0, T] with the classical
// Runge-Kutta method in the given number of steps, and returns X(T).
func Monodromy(a Coeff, n int, period float64, steps int) [][]float64 {
	// region monodromy
	x := make([][]float64, n)
	for i := range x {
		x[i] = make([]float64, n)
		x[i][i] = 1
	}
	h := period / float64(steps)
	for k := 0; k < steps; k++ {
		t := float64(k) * h
		k1 := mul(a(t), x)
		k2 := mul(a(t+h/2), add(x, h/2, k1))
		k3 := mul(a(t+h/2), add(x, h/2, k2))
		k4 := mul(a(t+h), add(x, h, k3))
		for i := range x {
			for j := range x[i] {
				x[i][j] += h / 6 * (k1[i][j] + 2*k2[i][j] + 2*k3[i][j] + k4[i][j])
			}
		}
	}
	return x
	// endregion
}

// HillTrace returns the trace y1(T) + y2'(T) of the monodromy matrix of
// Hill's equation with the coefficient q of period T, written as the system
// y' = v, v' = -q(t) y.
func HillTrace(q func(t float64) float64, period float64, steps int) float64 {
	a := func(t float64) [][]float64 { return [][]float64{{0, 1}, {-q(t), 0}} }
	m := Monodromy(a, 2, period, steps)
	return m[0][0] + m[1][1]
}

// MathieuChart decides the stability of the Mathieu equation, Hill's
// equation with q(t) = a - 2q cos 2t and the period pi, on the grid
// a = a0 + i da, q = j dq, for i < na and j < nq. Entry [j][i] is true when
// |tr M| < 2, where all solutions are bounded.
func MathieuChart(a0, da float64, na int, dq float64, nq int, steps int) [][]bool {
	// region chart
	chart := make([][]bool, nq)
	for j := range chart {
		chart[j] = make([]bool, na)
		q := float64(j) * dq
		for i := range chart[j] {
			a := a0 + float64(i)*da
			tr := HillTrace(func(t float64) float64 { return a - 2*q*math.Cos(2*t) }, math.Pi, steps)
			chart[j][i] = math.Abs(tr) < 2
		}
	}
	return chart
	// endregion
}
