// Package schmidt computes singular values and singular functions of integral
// operators, and it solves integral equations of the first kind. It belongs to
// volume N24, Chapter 3.
//
// Singular is Algorithm alg:hske-singular: a quadrature rule turns the kernel
// into a matrix, and SVD finds the singular values of the matrix by rotations
// of its columns. Truncate and Tikhonov solve Kf = g for data with errors.
// Positive is Algorithm alg:hske-iteration: it encloses the largest eigenvalue
// of a positive kernel. The bounds do not include quadrature or rounding.
package schmidt

import (
	"math"
	"sort"
)

// A Rule is a quadrature rule with the nodes X and the positive weights W.
type Rule struct{ X, W []float64 }

// Gauss returns the Gauss rule with n nodes on [a, b]. It finds the zeros of
// the Legendre polynomial of degree n by Newton's method.
func Gauss(n int, a, b float64) Rule {
	r := Rule{make([]float64, n), make([]float64, n)}
	for i := range n {
		t := -math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
		var d float64
		for range 100 {
			p, q := 1.0, 0.0
			for j := 1; j <= n; j++ {
				p, q = (float64(2*j-1)*t*p-float64(j-1)*q)/float64(j), p
			}
			d = float64(n) * (t*p - q) / (t*t - 1)
			step := p / d
			t -= step
			if math.Abs(step) < 1e-15 {
				break
			}
		}
		r.X[i] = (a+b)/2 + (b-a)/2*t
		r.W[i] = (b - a) / ((1 - t*t) * d * d)
	}
	return r
}

// Midpoint returns the midpoint rule with n nodes on [a, b].
func Midpoint(n int, a, b float64) Rule {
	r := Rule{make([]float64, n), make([]float64, n)}
	h := (b - a) / float64(n)
	for i := range n {
		r.X[i] = a + (float64(i)+0.5)*h
		r.W[i] = h
	}
	return r
}

// A System holds the singular values S of a discretized kernel in falling
// order. Left[n] has the values of the function \tilde e_{n+1} at the nodes of
// Out, and Right[n] has the values of e_{n+1} at the nodes of In.
type System struct {
	S           []float64
	Left, Right [][]float64
	Out, In     Rule
}

// Singular returns the singular system of the integral operator with the
// kernel k(x, y). The rule out has the nodes for x, and in those for y.
func Singular(k func(x, y float64) float64, out, in Rule) System {
	// region: singular
	a := make([][]float64, len(in.X)) // a[j] is column j
	for j, y := range in.X {
		a[j] = make([]float64, len(out.X))
		for i, x := range out.X {
			a[j][i] = math.Sqrt(out.W[i]) * k(x, y) * math.Sqrt(in.W[j])
		}
	}
	left, s, right := SVD(a)
	for n := range s {
		for i := range left[n] {
			left[n][i] /= math.Sqrt(out.W[i])
		}
		for j := range right[n] {
			right[n][j] /= math.Sqrt(in.W[j])
		}
	}
	// endregion
	return System{s, left, right, out, in}
}

// SVD returns the singular values s of the matrix with the columns a[j], in
// falling order, with the vectors left[n] and right[n] for s[n]. It rotates
// pairs of columns until all columns are orthogonal to each other. The matrix
// must have at least as many rows as columns. It does not change a.
func SVD(a [][]float64) (left [][]float64, s []float64, right [][]float64) {
	n := len(a)
	b, v := make([][]float64, n), make([][]float64, n)
	for j := range n {
		b[j] = append([]float64(nil), a[j]...)
		v[j] = make([]float64, n)
		v[j][j] = 1
	}
	for range 60 {
		rotated := false
		for p := range n {
			for q := p + 1; q < n; q++ {
				x, y, z := dot(b[p], b[p]), dot(b[q], b[q]), dot(b[p], b[q])
				if z == 0 || math.Abs(z) <= 1e-15*math.Sqrt(x*y) {
					continue
				}
				rotated = true
				theta := (y - x) / (2 * z)
				t := 1 / (math.Abs(theta) + math.Hypot(1, theta))
				if theta < 0 {
					t = -t
				}
				c := 1 / math.Hypot(1, t)
				rotate(b[p], b[q], c, c*t)
				rotate(v[p], v[q], c, c*t)
			}
		}
		if !rotated {
			break
		}
	}
	size := make([]float64, n)
	order := make([]int, n)
	for j := range n {
		size[j] = math.Sqrt(dot(b[j], b[j]))
		order[j] = j
	}
	sort.SliceStable(order, func(i, j int) bool { return size[order[i]] > size[order[j]] })
	for _, j := range order {
		if size[j] > 0 {
			for i := range b[j] {
				b[j][i] /= size[j]
			}
		}
		left, s, right = append(left, b[j]), append(s, size[j]), append(right, v[j])
	}
	return left, s, right
}

func dot(x, y []float64) float64 {
	sum := 0.0
	for i := range x {
		sum += x[i] * y[i]
	}
	return sum
}

func rotate(x, y []float64, c, s float64) {
	for i := range x {
		x[i], y[i] = c*x[i]-s*y[i], s*x[i]+c*y[i]
	}
}

// Norm returns the norm in L^2 of a function with the values f at the nodes.
func (r Rule) Norm(f []float64) float64 {
	sum := 0.0
	for i, w := range r.W {
		sum += w * f[i] * f[i]
	}
	return math.Sqrt(sum)
}

// Coefficients returns the numbers <\tilde e_n, g> for the values g at the
// nodes of Out.
func (s System) Coefficients(g []float64) []float64 {
	c := make([]float64, len(s.S))
	for n, e := range s.Left {
		for i, w := range s.Out.W {
			c[n] += w * e[i] * g[i]
		}
	}
	return c
}

// sum returns the values at the nodes of In of the sum of c[n] e_n.
func (s System) sum(c []float64) []float64 {
	f := make([]float64, len(s.In.X))
	for n, e := range s.Right {
		for j := range f {
			f[j] += c[n] * e[j]
		}
	}
	return f
}

// Truncate returns the sum of the first m terms of Picard's series for the
// solution of Kf = g.
func (s System) Truncate(g []float64, m int) []float64 {
	c := s.Coefficients(g)
	for n := range c {
		if n < m {
			c[n] /= s.S[n]
		} else {
			c[n] = 0
		}
	}
	return s.sum(c)
}

// Tikhonov returns f_alpha = (alpha I + K*K)^{-1} K* g.
func (s System) Tikhonov(g []float64, alpha float64) []float64 {
	// region: tikhonov
	c := s.Coefficients(g)
	for n, sn := range s.S {
		c[n] *= sn / (sn*sn + alpha)
	}
	f := s.sum(c)
	// endregion
	return f
}

// Positive iterates u -> Ku/max(Ku) from u = 1 for a positive kernel k. It
// returns the last u and the least and the greatest value of Ku/u.
func Positive(k func(x, y float64) float64, r Rule, steps int) (lo, hi float64, u []float64) {
	u = make([]float64, len(r.X))
	for i := range u {
		u[i] = 1
	}
	// region: positive
	for range steps {
		v := make([]float64, len(u))
		lo, hi = math.Inf(1), 0
		top := 0.0
		for i, x := range r.X {
			for j, y := range r.X {
				v[i] += r.W[j] * k(x, y) * u[j]
			}
			lo, hi = min(lo, v[i]/u[i]), max(hi, v[i]/u[i])
			top = max(top, v[i])
		}
		for i := range v {
			u[i] = v[i] / top
		}
	}
	// endregion
	return lo, hi, u
}
