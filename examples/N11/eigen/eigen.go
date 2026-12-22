// Package eigen has the two algorithms of Chapter 8 of N11: inverse iteration
// for the principal eigenvalue of an operator that need not be symmetric, and
// the count of the nodal domains of a function on a grid.
package eigen

import "math"

// Tridiagonal is a matrix with the entries Lo[i], Di[i], Up[i] in the columns
// i-1, i, i+1 of the row i. Lo[0] and Up[n-1] are not used.
type Tridiagonal struct {
	Lo, Di, Up []float64
}

// region principal

// Principal computes the principal eigenvalue of l by inverse iteration. The
// inverse of l must have positive entries. The eigenvalue lies between low and
// high in each step, and the loop ends when high - low <= tol, or after 1000
// steps.
func Principal(l Tridiagonal, tol float64) (low, high float64, v []float64, steps int) {
	v = make([]float64, len(l.Di))
	for i := range v {
		v[i] = 1
	}
	for {
		w := l.Solve(v)
		low, high = math.Inf(1), 0
		top := 0.0
		for i := range v {
			q := v[i] / w[i] // the quotient Lw / w at the point i
			low, high = math.Min(low, q), math.Max(high, q)
			top = math.Max(top, w[i])
		}
		for i := range v {
			v[i] = w[i] / top
		}
		steps++
		if high-low <= tol || steps == 1000 {
			return low, high, v, steps
		}
	}
}

// endregion

// Solve solves l w = v by elimination.
func (l Tridiagonal) Solve(v []float64) []float64 {
	n := len(v)
	c, w := make([]float64, n), make([]float64, n)
	for i := range v {
		d, r := l.Di[i], v[i]
		if i > 0 {
			d -= l.Lo[i] * c[i-1]
			r -= l.Lo[i] * w[i-1]
		}
		c[i], w[i] = l.Up[i]/d, r/d
	}
	for i := n - 2; i >= 0; i-- {
		w[i] -= c[i] * w[i+1]
	}
	return w
}

// Drift returns the matrix of -u'' + b u' on (0, 1) with zero boundary values
// and n steps. It needs |b| < 2n.
func Drift(b float64, n int) Tridiagonal {
	h := 1 / float64(n)
	l := newTridiagonal(n - 1)
	for i := range l.Di {
		l.Lo[i] = -1/(h*h) - b/(2*h)
		l.Di[i] = 2 / (h * h)
		l.Up[i] = -1/(h*h) + b/(2*h)
	}
	return l
}

// Disc returns the matrix of -(r u')' / r on 0 < r < R with u(R) = 0, for the
// radial functions in a disc. The points are (i + 1/2) h with n points below R.
func Disc(R float64, n int) Tridiagonal {
	h := R / (float64(n) + 0.5)
	l := newTridiagonal(n)
	for i := range l.Di {
		r := float64(i) + 0.5
		l.Lo[i] = -float64(i) / (r * h * h)
		l.Di[i] = 2 / (h * h)
		l.Up[i] = -float64(i+1) / (r * h * h)
	}
	return l
}

func newTridiagonal(n int) Tridiagonal {
	return Tridiagonal{make([]float64, n), make([]float64, n), make([]float64, n)}
}

// region nodal

// NodalDomains counts the nodal domains of a function on a grid. Two neighbors
// in a row or a column belong together if their values have the same sign.
// Values of size at most eps count as zero.
func NodalDomains(u [][]float64, eps float64) int {
	m := len(u[0])
	parent := make([]int, len(u)*m)
	var root func(i int) int
	root = func(i int) int {
		if parent[i] != i {
			parent[i] = root(parent[i])
		}
		return parent[i]
	}
	count := 0
	for i, row := range u {
		for j, v := range row {
			k := i*m + j
			parent[k] = k
			if math.Abs(v) <= eps {
				continue
			}
			count++ // a new domain, until it meets an old one
			if i > 0 && v*u[i-1][j] > 0 && math.Abs(u[i-1][j]) > eps {
				if a, b := root(k), root(k-m); a != b {
					parent[a] = b
					count--
				}
			}
			if j > 0 && v*row[j-1] > 0 && math.Abs(row[j-1]) > eps {
				if a, b := root(k), root(k-1); a != b {
					parent[a] = b
					count--
				}
			}
		}
	}
	return count
}

// endregion

// Grid returns the values of f at the inner points of a grid with n steps in
// each direction on the rectangle (0, a) x (0, b).
func Grid(f func(x, y float64) float64, a, b float64, n int) [][]float64 {
	u := make([][]float64, n-1)
	for i := range u {
		u[i] = make([]float64, n-1)
		for j := range u[i] {
			u[i][j] = f(a*float64(i+1)/float64(n), b*float64(j+1)/float64(n))
		}
	}
	return u
}
