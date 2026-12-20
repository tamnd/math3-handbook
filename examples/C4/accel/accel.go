// Package accel has the programs of Chapter 7 of C4: Polyak's heavy ball method, Nesterov's accelerated gradient
// method for convex and for strongly convex functions, adaptive restart by function values, and Nesterov's worst
// function for the lower bounds. Each method keeps a record of f(x_k) and of the norm of the gradient, as the
// methods of Chapter 6 do.
package accel

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C4/convex"
	"github.com/tamnd/math3-handbook/examples/C4/gradient"
)

func record(tr *gradient.Trace, p gradient.Problem, x []float64) {
	tr.F = append(tr.F, p.F(x))
	tr.G = append(tr.G, convex.Norm2(p.Grad(x)))
}

// HeavyBall runs n steps of Polyak's method x_{k+1} = x_k − α ∇f(x_k) + β (x_k − x_{k−1}) from x_{−1} = x_0 = x0.
func HeavyBall(p gradient.Problem, x0 []float64, alpha, beta float64, n int) gradient.Trace {
	x := append([]float64(nil), x0...)
	prev := append([]float64(nil), x0...)
	var tr gradient.Trace
	record(&tr, p, x)
	for k := 0; k < n; k++ {
		g := p.Grad(x)
		// region heavy-ball
		for i := range x {
			next := x[i] - alpha*g[i] + beta*(x[i]-prev[i]) // a gradient step plus the momentum β (x_k − x_{k−1})
			prev[i], x[i] = x[i], next
		}
		// endregion
		record(&tr, p, x)
	}
	tr.X = x
	return tr
}

// HeavyBallParams returns the step α = 4/(√L + √μ)² and the momentum β = ((√L − √μ)/(√L + √μ))² that give the
// heavy ball the rate (√κ − 1)/(√κ + 1) on a quadratic with eigenvalues in [μ, L].
func HeavyBallParams(mu, L float64) (alpha, beta float64) {
	s := math.Sqrt(L) + math.Sqrt(mu)
	return 4 / (s * s), math.Pow((math.Sqrt(L)-math.Sqrt(mu))/s, 2)
}

// NextT returns t_{k+1} = (1 + √(1 + 4 t_k²))/2.
func NextT(t float64) float64 { return (1 + math.Sqrt(1+4*t*t)) / 2 }

// AGD runs n steps of Nesterov's accelerated gradient method for an L-smooth convex function, from x0 = y0 with
// t_0 = 1: x_{k+1} = y_k − ∇f(y_k)/L, then y_{k+1} = x_{k+1} + ((t_k − 1)/t_{k+1}) (x_{k+1} − x_k).
func AGD(p gradient.Problem, x0 []float64, L float64, n int) gradient.Trace {
	x := append([]float64(nil), x0...)
	y := append([]float64(nil), x0...)
	var tr gradient.Trace
	record(&tr, p, x)
	t := 1.0
	for k := 0; k < n; k++ {
		g := p.Grad(y)
		// region agd
		tn := NextT(t)
		m := (t - 1) / tn // the momentum coefficient
		for i := range x {
			next := y[i] - g[i]/L // a gradient step from the extrapolated point
			y[i] = next + m*(next-x[i])
			x[i] = next
		}
		t = tn
		// endregion
		tr.Steps = append(tr.Steps, m)
		record(&tr, p, x)
	}
	tr.X = x
	return tr
}

// AGDStrong runs n steps of Nesterov's method for an L-smooth, μ-strongly convex function with the constant
// momentum β = (√κ − 1)/(√κ + 1), κ = L/μ.
func AGDStrong(p gradient.Problem, x0 []float64, L, mu float64, n int) gradient.Trace {
	x := append([]float64(nil), x0...)
	y := append([]float64(nil), x0...)
	q := math.Sqrt(L / mu)
	beta := (q - 1) / (q + 1)
	var tr gradient.Trace
	record(&tr, p, x)
	for k := 0; k < n; k++ {
		g := p.Grad(y)
		// region agd-strong
		for i := range x {
			next := y[i] - g[i]/L
			y[i] = next + beta*(next-x[i]) // constant momentum
			x[i] = next
		}
		// endregion
		tr.Steps = append(tr.Steps, beta)
		record(&tr, p, x)
	}
	tr.X = x
	return tr
}

// Restart runs n steps of Nesterov's method AGD with adaptive restart by function values: when f(x_{k+1}) > f(x_k),
// the momentum is reset, t = 1 and y = x_{k+1}. It returns the trace and the steps k at which a restart happened.
func Restart(p gradient.Problem, x0 []float64, L float64, n int) (gradient.Trace, []int) {
	x := append([]float64(nil), x0...)
	y := append([]float64(nil), x0...)
	var tr gradient.Trace
	var restarts []int
	record(&tr, p, x)
	t := 1.0
	for k := 0; k < n; k++ {
		g := p.Grad(y)
		next := make([]float64, len(x))
		for i := range x {
			next[i] = y[i] - g[i]/L
		}
		// region restart
		if p.F(next) > tr.F[len(tr.F)-1] { // f went up: forget the momentum
			restarts = append(restarts, k)
			t = 1
			copy(y, next)
		} else {
			tn := NextT(t)
			m := (t - 1) / tn
			for i := range y {
				y[i] = next[i] + m*(next[i]-x[i])
			}
			t = tn
		}
		// endregion
		copy(x, next)
		record(&tr, p, x)
	}
	tr.X = x
	return tr, restarts
}

// Worst returns Nesterov's worst function in R^n: f(x) = (L/4)((1/2) x^T A x − x_1), with A the tridiagonal matrix
// with 2 on the diagonal and −1 beside it. Its gradient at a vector whose entries past coordinate j are zero has
// zeros past coordinate j + 1.
func Worst(n int, L float64) gradient.Quadratic {
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, n)
		A[i][i] = L / 2
		if i > 0 {
			A[i][i-1] = -L / 4
		}
		if i+1 < n {
			A[i][i+1] = -L / 4
		}
	}
	b := make([]float64, n)
	b[0] = L / 4
	return gradient.Quadratic{A: A, B: b}
}

// WorstMin returns the minimizer of Worst(n, L), x*_i = 1 − i/(n + 1) for i = 1, ..., n, and its value
// f* = (L/8)(1/(n + 1) − 1).
func WorstMin(n int, L float64) ([]float64, float64) {
	x := make([]float64, n)
	for i := range x {
		x[i] = 1 - float64(i+1)/float64(n+1)
	}
	return x, L / 8 * (1/float64(n+1) - 1)
}

// LRP is the one-dimensional function of Lessard, Recht and Packard, with μ = 1 and L = 25: its derivative is 25x
// for x < 1, x + 24 for 1 ≤ x < 2, and 25x − 24 for x ≥ 2. The heavy ball with the parameters of HeavyBallParams
// does not converge on it.
func LRP() gradient.Problem {
	return gradient.Problem{
		F: func(x []float64) float64 {
			switch u := x[0]; {
			case u < 1:
				return 12.5 * u * u
			case u < 2:
				return 0.5*u*u + 24*u - 12
			default:
				return 12.5*u*u - 24*u + 36
			}
		},
		Grad: func(x []float64) []float64 {
			switch u := x[0]; {
			case u < 1:
				return []float64{25 * u}
			case u < 2:
				return []float64{u + 24}
			default:
				return []float64{25*u - 24}
			}
		},
	}
}
