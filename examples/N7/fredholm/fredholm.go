// Package fredholm computes the examples of N7 Chapter 9: the Nyström method
// for an integral equation of the second kind, the exact solution for a
// kernel of finite rank, and the eigenvalues of a discretized integral
// operator with a symmetric kernel (alg:fred-nystrom, alg:fred-degenerate and
// alg:fred-eigen).
//
// The equation is f(x) - lambda int_0^1 k(x, y) f(y) dy = g(x) on [0, 1].
//
// Nystrom replaces the integral by a quadrature rule with nodes x_j and
// weights w_j, solves the linear system for the values f_i at the nodes, and
// returns the Nyström interpolant f(x) = g(x) + lambda sum_j w_j k(x, x_j) f_j.
//
// Degenerate solves the equation for k(x, y) = sum_i a_i(x) b_i(y): the
// solution is f = g + lambda sum_i c_i a_i, where (I - lambda A) c = r with
// A_ij = int b_i a_j and r_i = int b_i g. The integrals use Gauss nodes.
//
// Eigen returns the eigenvalues of the symmetric matrix
// sqrt(w_i) k(x_i, x_j) sqrt(w_j), in decreasing order, by Jacobi's method.
package fredholm

import (
	"errors"
	"math"
	"slices"
)

// Rule is a quadrature rule on [0, 1].
type Rule struct {
	X, W []float64
}

// Trapezoid returns the trapezoid rule with n >= 2 equally spaced nodes.
func Trapezoid(n int) Rule {
	h := 1 / float64(n-1)
	r := Rule{make([]float64, n), make([]float64, n)}
	for i := range n {
		r.X[i] = float64(i) * h
		r.W[i] = h
	}
	r.W[0], r.W[n-1] = h/2, h/2
	return r
}

// Gauss returns the Gauss-Legendre rule with n nodes on [0, 1].
func Gauss(n int) Rule {
	r := Rule{make([]float64, n), make([]float64, n)}
	for i := range n {
		t := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
		var dp float64
		for range 100 {
			p0, p1 := 1.0, t
			for k := 2; k <= n; k++ {
				p0, p1 = p1, ((2*float64(k)-1)*t*p1-(float64(k)-1)*p0)/float64(k)
			}
			if n == 1 {
				p1 = t
			}
			dp = float64(n) * (t*p1 - p0) / (t*t - 1)
			dt := p1 / dp
			t -= dt
			if math.Abs(dt) < 1e-15 {
				break
			}
		}
		r.X[n-1-i] = (1 + t) / 2
		r.W[n-1-i] = 1 / ((1 - t*t) * dp * dp)
	}
	return r
}

// ErrSingular reports a linear system with no unique solution.
var ErrSingular = errors.New("fredholm: singular system")

// solve solves a x = b by Gaussian elimination with partial pivoting.
func solve(a [][]float64, b []float64) ([]float64, error) {
	n := len(b)
	for c := range n {
		p := c
		for i := c + 1; i < n; i++ {
			if math.Abs(a[i][c]) > math.Abs(a[p][c]) {
				p = i
			}
		}
		if math.Abs(a[p][c]) < 1e-14 {
			return nil, ErrSingular
		}
		a[c], a[p] = a[p], a[c]
		b[c], b[p] = b[p], b[c]
		for i := c + 1; i < n; i++ {
			m := a[i][c] / a[c][c]
			for j := c; j < n; j++ {
				a[i][j] -= m * a[c][j]
			}
			b[i] -= m * b[c]
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := b[i]
		for j := i + 1; j < n; j++ {
			s -= a[i][j] * x[j]
		}
		x[i] = s / a[i][i]
	}
	return x, nil
}

// Nystrom solves f - lambda K f = g with the rule r, and returns the
// Nyström interpolant.
func Nystrom(k func(x, y float64) float64, g func(float64) float64, lambda float64, r Rule) (func(float64) float64, error) {
	// region nystrom
	n := len(r.X)
	a := make([][]float64, n)
	b := make([]float64, n)
	for i := range n {
		a[i] = make([]float64, n)
		for j := range n {
			a[i][j] = -lambda * r.W[j] * k(r.X[i], r.X[j])
		}
		a[i][i] += 1
		b[i] = g(r.X[i])
	}
	f, err := solve(a, b)
	if err != nil {
		return nil, err
	}
	interp := func(x float64) float64 {
		s := g(x)
		for j := range n {
			s += lambda * r.W[j] * k(x, r.X[j]) * f[j]
		}
		return s
	}
	// endregion
	return interp, nil
}

// Degenerate solves f - lambda K f = g for the kernel sum_i a_i(x) b_i(y),
// with the integrals computed on the Gauss rule with q nodes.
func Degenerate(a, b []func(float64) float64, g func(float64) float64, lambda float64, q int) (func(float64) float64, error) {
	// region degenerate
	m := len(a)
	r := Gauss(q)
	mat := make([][]float64, m)
	rhs := make([]float64, m)
	for i := range m {
		mat[i] = make([]float64, m)
		for j := range m {
			s := 0.0
			for t, x := range r.X {
				s += r.W[t] * b[i](x) * a[j](x)
			}
			mat[i][j] = -lambda * s
		}
		mat[i][i] += 1
		for t, x := range r.X {
			rhs[i] += r.W[t] * b[i](x) * g(x)
		}
	}
	c, err := solve(mat, rhs)
	if err != nil {
		return nil, err
	}
	f := func(x float64) float64 {
		s := g(x)
		for i := range m {
			s += lambda * c[i] * a[i](x)
		}
		return s
	}
	// endregion
	return f, nil
}

// Eigen returns the eigenvalues of the discretized operator with the
// symmetric kernel k on the rule r, in decreasing order.
func Eigen(k func(x, y float64) float64, r Rule) []float64 {
	// region eigen
	n := len(r.X)
	a := make([][]float64, n)
	for i := range n {
		a[i] = make([]float64, n)
		for j := range n {
			a[i][j] = math.Sqrt(r.W[i]) * k(r.X[i], r.X[j]) * math.Sqrt(r.W[j])
		}
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for p := range n {
			for q := p + 1; q < n; q++ {
				off += a[p][q] * a[p][q]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := range n {
			for q := p + 1; q < n; q++ {
				if a[p][q] == 0 {
					continue
				}
				theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
				t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				if theta < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for i := range n {
					aip, aiq := a[i][p], a[i][q]
					a[i][p], a[i][q] = c*aip-s*aiq, s*aip+c*aiq
				}
				for j := range n {
					apj, aqj := a[p][j], a[q][j]
					a[p][j], a[q][j] = c*apj-s*aqj, s*apj+c*aqj
				}
			}
		}
	}
	ev := make([]float64, n)
	for i := range n {
		ev[i] = a[i][i]
	}
	slices.Sort(ev)
	slices.Reverse(ev)
	// endregion
	return ev
}
