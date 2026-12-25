// Package maximum computes with maximum principles on a grid for N11 Elliptic
// Equations: difference schemes whose matrix has the right signs, and monotone
// iteration for -u_xx = f(u).
package maximum

import "math"

// region scheme

// Tri is a tridiagonal matrix. Row i holds the coefficients of W[i-1], W[i]
// and W[i+1] for the grid points i = 1, ..., n-1. W[0] and W[n] are boundary
// values.
type Tri struct{ Lo, Di, Up []float64 }

// Scheme discretizes -u_xx + b u' + c u on (0, 1) with the step h = 1/n. The
// difference for u' is centered where |b|h <= 2 or upwind is false. Elsewhere
// it is one-sided, against the drift.
func Scheme(n int, b, c func(x float64) float64, upwind bool) Tri {
	h := 1 / float64(n)
	m := Tri{make([]float64, n), make([]float64, n), make([]float64, n)}
	for i := 1; i < n; i++ {
		x := float64(i) * h
		p := b(x) * h
		lo, up := 1+p/2, 1-p/2
		if upwind && math.Abs(p) > 2 {
			lo, up = 1+math.Max(p, 0), 1+math.Max(-p, 0)
		}
		m.Lo[i], m.Up[i] = -lo/(h*h), -up/(h*h)
		m.Di[i] = (lo+up)/(h*h) + c(x)
	}
	return m
}

// endregion

// SignsOK reports if no coefficient beside the diagonal is positive and no
// row has a negative sum.
func (m Tri) SignsOK() bool {
	for i := 1; i < len(m.Di); i++ {
		if m.Lo[i] > 0 || m.Up[i] > 0 || m.Lo[i]+m.Di[i]+m.Up[i] < -1e-9*m.Di[i] {
			return false
		}
	}
	return true
}

// Solve finds W with the matrix applied to W equal to f at the points
// 1, ..., n-1 and with the boundary values W[0] = left, W[n] = right.
func (m Tri) Solve(f []float64, left, right float64) []float64 {
	n := len(m.Di)
	w := make([]float64, n+1)
	g := make([]float64, n)
	w[0], w[n] = left, right
	// W[i] = d[i] - g[i] W[i+1] after the elimination.
	d := w
	for i := 1; i < n; i++ {
		q := m.Di[i] - m.Lo[i]*g[i-1]
		g[i] = m.Up[i] / q
		d[i] = (f[i] - m.Lo[i]*d[i-1]) / q
	}
	for i := n - 1; i > 0; i-- {
		w[i] = d[i] - g[i]*w[i+1]
	}
	return w
}

// region monotone

// Monotone returns the iterates of -u_xx + K u = f(u_old) + K u_old on the grid
// i/n in (0, 1) with the boundary values 0. It starts from u and does the
// given number of steps.
func Monotone(f func(s float64) float64, K float64, u []float64, steps int) [][]float64 {
	n := len(u) - 1
	zero := func(float64) float64 { return 0 }
	m := Scheme(n, zero, func(float64) float64 { return K }, true)
	out := [][]float64{u}
	for range steps {
		g := make([]float64, n)
		for i := 1; i < n; i++ {
			g[i] = f(u[i]) + K*u[i]
		}
		u = m.Solve(g, 0, 0)
		out = append(out, u)
	}
	return out
}

// endregion

// Grid returns the values of f at the points i/n.
func Grid(n int, f func(x float64) float64) []float64 {
	u := make([]float64, n+1)
	for i := range u {
		u[i] = f(float64(i) / float64(n))
	}
	return u
}

// Threshold finds by bisection the largest mu for which the scheme for
// -u_xx - mu u on (0, 1) with the step 1/n turns the right side 1 into a
// positive grid function.
func Threshold(n int) float64 {
	one := Grid(n, func(float64) float64 { return 1 })
	lo, hi := 0.0, 20.0
	for range 50 {
		mu := (lo + hi) / 2
		m := Scheme(n, func(float64) float64 { return 0 }, func(float64) float64 { return -mu }, true)
		positive := true
		for _, v := range m.Solve(one[:n], 0, 0)[1:n] {
			positive = positive && v > 0
		}
		if positive {
			lo = mu
		} else {
			hi = mu
		}
	}
	return lo
}

// A solver returns the solution of -Laplace u + K u = g with the value 0 on
// the boundary, for the values g at the interior points.
type solver func(K float64, g []float64) []float64

// Interval returns the solver on (0, 1) with n-1 interior points.
func Interval(n int) (solver, int) {
	zero := func(float64) float64 { return 0 }
	return func(K float64, g []float64) []float64 {
		m := Scheme(n, zero, func(float64) float64 { return K }, true)
		return m.Solve(append([]float64{0}, g...), 0, 0)[1:n]
	}, n - 1
}

// Square returns the solver on the unit square with (n-1)^2 interior points.
// It uses the eigenvectors sin(pi i k/n) of the second difference.
func Square(n int) (solver, int) {
	N := n - 1
	s := make([]float64, N*N)
	ev := make([]float64, N)
	for i := range N {
		z := math.Sin(math.Pi * float64(i+1) / float64(2*n))
		ev[i] = 4 * float64(n*n) * z * z
		for k := range N {
			s[i*N+k] = math.Sqrt(2/float64(n)) * math.Sin(math.Pi*float64((i+1)*(k+1))/float64(n))
		}
	}
	mul := func(a, b []float64) []float64 {
		c := make([]float64, N*N)
		for i := range N {
			for k := range N {
				for j := range N {
					c[i*N+j] += a[i*N+k] * b[k*N+j]
				}
			}
		}
		return c
	}
	return func(K float64, g []float64) []float64 {
		t := mul(mul(s, g), s)
		for i := range N {
			for k := range N {
				t[i*N+k] /= ev[i] + ev[k] + K
			}
		}
		return mul(mul(s, t), s)
	}, N * N
}

// Survives runs the monotone iteration for the logistic equation
// -Laplace u = mu u (1 - u) from the supersolution 1 with K = mu. It reports
// if the iterates stop above the level 0.001.
func Survives(solve solver, points int, mu float64) bool {
	u := make([]float64, points)
	for i := range u {
		u[i] = 1
	}
	for {
		g := make([]float64, points)
		for i, v := range u {
			g[i] = mu*v*(1-v) + mu*v
		}
		next := solve(mu, g)
		top, change := 0.0, 0.0
		for i := range u {
			top = math.Max(top, next[i])
			change = math.Max(change, u[i]-next[i])
		}
		u = next
		if top < 1e-3 {
			return false
		}
		if change < 1e-6*top {
			return true
		}
	}
}

// FirstMu finds by bisection on (lo, hi) the first mu for which Survives is
// true, to the accuracy 0.01.
func FirstMu(solve solver, points int, lo, hi float64) float64 {
	for hi-lo > 0.01 {
		mu := (lo + hi) / 2
		if Survives(solve, points, mu) {
			hi = mu
		} else {
			lo = mu
		}
	}
	return hi
}
