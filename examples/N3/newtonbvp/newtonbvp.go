// Package newtonbvp solves the boundary value problem -u2 = lambda e^u on
// (0, 1) with u(0) = u(1) = 0, where u2 is the second derivative of u, by
// Newton's method on a grid, as in N3 Chapter 11 (alg:bder-newton). The
// grid has n interior points x_i = i h with h = 1/(n + 1). The second
// difference replaces u2, so the problem becomes a system F(u) = 0 of n
// equations. The derivative of F is a
// tridiagonal matrix, and each Newton step solves one tridiagonal system.
package newtonbvp

import (
	"errors"
	"math"
)

// ErrPivot reports a zero pivot in the tridiagonal solver.
var ErrPivot = errors.New("newtonbvp: zero pivot")

// ErrNoConvergence reports that Newton's method did not reach the tolerance.
var ErrNoConvergence = errors.New("newtonbvp: no convergence")

// Grid returns the n interior points x_i = i/(n + 1) for i = 1, ..., n.
func Grid(n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = float64(i+1) / float64(n+1)
	}
	return x
}

// Residual returns F(u) with
// F_i(u) = (-u_{i-1} + 2 u_i - u_{i+1})/h^2 - lambda e^{u_i},
// where u_0 = u_{n+1} = 0 are the boundary values.
func Residual(lambda float64, u []float64) []float64 {
	n := len(u)
	h := 1 / float64(n+1)
	r := make([]float64, n)
	for i := range u {
		left, right := 0.0, 0.0
		if i > 0 {
			left = u[i-1]
		}
		if i < n-1 {
			right = u[i+1]
		}
		r[i] = (-left+2*u[i]-right)/(h*h) - lambda*math.Exp(u[i])
	}
	return r
}

// SolveTridiag solves the system with the subdiagonal a, the diagonal b and
// the superdiagonal c by elimination without pivoting (the Thomas
// algorithm). The entries a[0] and c[n-1] are not used. The inputs are not
// changed.
func SolveTridiag(a, b, c, d []float64) ([]float64, error) {
	n := len(b)
	cp := make([]float64, n)
	dp := make([]float64, n)
	// region thomas
	for i := 0; i < n; i++ {
		m := b[i]
		if i > 0 {
			m -= a[i] * cp[i-1]
		}
		if m == 0 {
			return nil, ErrPivot
		}
		if i < n-1 {
			cp[i] = c[i] / m
		}
		dp[i] = d[i]
		if i > 0 {
			dp[i] -= a[i] * dp[i-1]
		}
		dp[i] /= m
	}
	x := make([]float64, n)
	x[n-1] = dp[n-1]
	for i := n - 2; i >= 0; i-- {
		x[i] = dp[i] - cp[i]*x[i+1]
	}
	// endregion
	return x, nil
}

// MaxNorm returns the largest absolute value of the entries of v.
func MaxNorm(v []float64) float64 {
	m := 0.0
	for _, t := range v {
		m = math.Max(m, math.Abs(t))
	}
	return m
}

// Result holds the solution and the history of Newton's method.
type Result struct {
	U     []float64 // the values at the interior points
	Steps []float64 // the max norms of the Newton steps
	Res   []float64 // the max norms of F at the iterates, before each step
}

// Newton runs Newton's method for F(u) = 0 from the start u0 until a step
// has max norm at most tol, or until maxIter steps have been made.
func Newton(lambda float64, u0 []float64, tol float64, maxIter int) (Result, error) {
	n := len(u0)
	h := 1 / float64(n+1)
	u := append([]float64(nil), u0...)
	res := Result{}
	a := make([]float64, n)
	b := make([]float64, n)
	c := make([]float64, n)
	for k := 0; k < maxIter; k++ {
		// region step
		f := Residual(lambda, u)
		for i := 0; i < n; i++ {
			a[i] = -1 / (h * h)
			b[i] = 2/(h*h) - lambda*math.Exp(u[i])
			c[i] = -1 / (h * h)
			f[i] = -f[i]
		}
		s, err := SolveTridiag(a, b, c, f)
		if err != nil {
			return res, err
		}
		for i := range u {
			u[i] += s[i]
		}
		// endregion
		res.Res = append(res.Res, MaxNorm(f))
		res.Steps = append(res.Steps, MaxNorm(s))
		if MaxNorm(s) <= tol {
			res.U = u
			return res, nil
		}
	}
	res.U = u
	return res, ErrNoConvergence
}

// Exact returns the solution of the continuous problem,
// u(x) = -2 log(cosh((x - 1/2) theta/2) / cosh(theta/4)),
// where theta > 0 solves theta = sqrt(2 lambda) cosh(theta/4).
func Exact(theta, x float64) float64 {
	return -2 * math.Log(math.Cosh((x-0.5)*theta/2)/math.Cosh(theta/4))
}

// Theta solves theta = sqrt(2 lambda) cosh(theta/4) by bisection on
// [lo, hi], where the function theta - sqrt(2 lambda) cosh(theta/4) must
// change sign.
func Theta(lambda, lo, hi float64) float64 {
	g := func(t float64) float64 { return t - math.Sqrt(2*lambda)*math.Cosh(t/4) }
	glo := g(lo)
	for i := 0; i < 200; i++ {
		mid := (lo + hi) / 2
		gm := g(mid)
		if (gm > 0) == (glo > 0) {
			lo, glo = mid, gm
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}
