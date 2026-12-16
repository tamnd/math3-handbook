// Package bvp solves two-point boundary value problems for equations of second
// order: the shooting method with the secant method and the classical
// Runge-Kutta method (N4 Chapter 7, alg:bvp-shooting), and finite differences
// with the Thomas algorithm for tridiagonal systems (alg:bvp-tridiagonal).
// In the comments y" is the second derivative of y.
package bvp

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// Rhs gives the right side f(t, y, y') of the equation y" = f(t, y, y').
type Rhs func(t, y, yp float64) float64

// ErrNoConvergence reports that the secant or Newton iteration did not reach
// the tolerance in the allowed number of steps.
var ErrNoConvergence = errors.New("bvp: no convergence")

// Miss integrates y" = f(t, y, y') from y(a) = alpha, y'(a) = m to b with n
// steps of the classical Runge-Kutta method, and returns y(b) - beta.
func Miss(f Rhs, a, b, alpha, beta, m float64, n int) float64 {
	field := func(t float64, x []float64) []float64 {
		return []float64{x[1], f(t, x[0], x[1])}
	}
	_, xs := rk.Solve(rk.RK4, field, a, b, []float64{alpha, m}, n)
	return xs[n][0] - beta
}

// Shoot solves y" = f(t, y, y') on [a, b] with y(a) = alpha and y(b) = beta.
// It applies the secant method to the slope m, from the two guesses m0 and
// m1, until |Miss| < tol, with at most maxit steps. It returns the slope.
func Shoot(f Rhs, a, b, alpha, beta, m0, m1 float64, n int, tol float64, maxit int) (float64, error) {
	// region shooting
	f0 := Miss(f, a, b, alpha, beta, m0, n)
	f1 := Miss(f, a, b, alpha, beta, m1, n)
	for k := 0; k < maxit; k++ {
		if math.Abs(f1) < tol {
			return m1, nil
		}
		if f1 == f0 {
			break
		}
		m0, m1 = m1, m1-f1*(m1-m0)/(f1-f0)
		f0, f1 = f1, Miss(f, a, b, alpha, beta, m1, n)
	}
	// endregion
	if math.Abs(f1) < tol {
		return m1, nil
	}
	return m1, ErrNoConvergence
}

// Thomas solves the tridiagonal system
//
//	l[i] x[i-1] + d[i] x[i] + u[i] x[i+1] = r[i],  i = 0, ..., n-1,
//
// where l[0] and u[n-1] are not used, by elimination without pivoting. The
// slices are not changed. It needs nonzero pivots, which holds when the
// matrix is diagonally dominant with d[i] > |l[i]| + |u[i]| in one row at least.
func Thomas(l, d, u, r []float64) []float64 {
	n := len(d)
	c := make([]float64, n)
	x := make([]float64, n)
	// region thomas
	m := d[0]
	x[0] = r[0] / m
	for i := 1; i < n; i++ {
		c[i-1] = u[i-1] / m
		m = d[i] - l[i]*c[i-1]
		x[i] = (r[i] - l[i]*x[i-1]) / m
	}
	for i := n - 2; i >= 0; i-- {
		x[i] -= c[i] * x[i+1]
	}
	// endregion
	return x
}

// FiniteDifference solves -y" + q(t) y = g(t) on [a, b] with y(a) = alpha
// and y(b) = beta on the grid t_i = a + i h, h = (b - a)/n, with the central
// difference for y". It returns the grid and the values y_0, ..., y_n.
func FiniteDifference(q, g func(float64) float64, a, b, alpha, beta float64, n int) ([]float64, []float64) {
	h := (b - a) / float64(n)
	ts := make([]float64, n+1)
	for i := range ts {
		ts[i] = a + float64(i)*h
	}
	k := n - 1
	l, d, u, r := make([]float64, k), make([]float64, k), make([]float64, k), make([]float64, k)
	// region fd
	for i := 0; i < k; i++ {
		t := ts[i+1]
		l[i], d[i], u[i] = -1, 2+h*h*q(t), -1
		r[i] = h * h * g(t)
	}
	r[0] += alpha
	r[k-1] += beta
	// endregion
	ys := append([]float64{alpha}, Thomas(l, d, u, r)...)
	return ts, append(ys, beta)
}

// Bratu solves y" + lambda e^y = 0 on [0, 1] with y(0) = y(1) = 0 by finite
// differences with n intervals and Newton's method, from the initial guess
// y = c sin(pi t). Each Newton step solves a tridiagonal system.
func Bratu(lambda, c float64, n int, tol float64, maxit int) ([]float64, error) {
	h := 1 / float64(n)
	y := make([]float64, n+1)
	for i := range y {
		y[i] = c * math.Sin(math.Pi*float64(i)*h)
	}
	k := n - 1
	l, d, u, r := make([]float64, k), make([]float64, k), make([]float64, k), make([]float64, k)
	for it := 0; it < maxit; it++ {
		res := 0.0
		for i := 0; i < k; i++ {
			j := i + 1
			e := lambda * math.Exp(y[j])
			r[i] = -((y[j-1]-2*y[j]+y[j+1])/(h*h) + e)
			l[i], d[i], u[i] = 1/(h*h), -2/(h*h)+e, 1/(h*h)
			res = math.Max(res, math.Abs(r[i]))
		}
		if res < tol {
			return y, nil
		}
		dy := Thomas(l, d, u, r)
		for i := 0; i < k; i++ {
			y[i+1] += dy[i]
		}
	}
	return y, ErrNoConvergence
}
