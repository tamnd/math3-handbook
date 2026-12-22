// Package eigen computes eigenvalues of the Laplacian with zero boundary
// values, for N9, Chapter 7. Zeros is alg:psv-bessel-zeros, and Grid with its
// methods is alg:psv-inverse-iteration for the five-point matrix.
package eigen

import "math"

// region zeros

// Zeros returns the zeros of the Bessel function J_m in (0, max].
func Zeros(m int, max float64) []float64 {
	var zeros []float64
	for a := 0.0; a < max; a++ {
		l, r := a, math.Min(a+1, max)
		positive := math.Jn(m, l) > 0 || l == 0
		if (math.Jn(m, r) >= 0) == positive {
			continue
		}
		for r-l > 1e-13*r {
			c := (l + r) / 2
			if (math.Jn(m, c) >= 0) == positive {
				l = c
			} else {
				r = c
			}
		}
		zeros = append(zeros, (l+r)/2)
	}
	return zeros
}

// endregion

// CountDisc returns the number of eigenvalues of the unit disc that are at
// most lambda, with multiplicity: each zero of J_m counts twice for m > 0.
func CountDisc(lambda float64) int {
	count, max := 0, math.Sqrt(lambda)
	for m := 0; ; m++ {
		k := len(Zeros(m, max))
		if k == 0 {
			return count
		}
		if m > 0 {
			k *= 2
		}
		count += k
	}
}

// CountSquare returns the number of eigenvalues m^2 + k^2 at most lambda of
// the square with the side pi.
func CountSquare(lambda int) int {
	count := 0
	for m := 1; m*m < lambda; m++ {
		for k := 1; m*m+k*k <= lambda; k++ {
			count++
		}
	}
	return count
}

// region grid

// Grid is the set of the grid points inside a plane set. Near[i] holds the
// indices of the four neighbors of the point i, or -1 for a value 0.
type Grid struct {
	H    float64
	Near [][4]int
}

// NewGrid takes the points (ih, jh), 0 < i, j < n, for which inside is true.
func NewGrid(n int, h float64, inside func(i, j int) bool) *Grid {
	index := map[[2]int]int{}
	for i := 1; i < n; i++ {
		for j := 1; j < n; j++ {
			if inside(i, j) {
				index[[2]int{i, j}] = len(index)
			}
		}
	}
	g := &Grid{H: h, Near: make([][4]int, len(index))}
	for p, k := range index {
		for d, q := range [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}} {
			l, ok := index[[2]int{p[0] + q[0], p[1] + q[1]}]
			if !ok {
				l = -1
			}
			g.Near[k][d] = l
		}
	}
	return g
}

// Apply returns A u for the five-point matrix A.
func (g *Grid) Apply(u []float64) []float64 {
	v := make([]float64, len(u))
	for i, near := range g.Near {
		s := 4 * u[i]
		for _, j := range near {
			if j >= 0 {
				s -= u[j]
			}
		}
		v[i] = s / (g.H * g.H)
	}
	return v
}

// endregion

func dot(u, v []float64) float64 {
	s := 0.0
	for i := range u {
		s += u[i] * v[i]
	}
	return s
}

// region solve

// Solve returns the solution x of A x = b by the method of conjugate
// gradients, up to the relative residual tol.
func (g *Grid) Solve(b []float64, tol float64) []float64 {
	x := make([]float64, len(b))
	r := append([]float64(nil), b...)
	p := append([]float64(nil), b...)
	rr := dot(r, r)
	for stop := tol * tol * rr; rr > stop; {
		ap := g.Apply(p)
		a := rr / dot(p, ap)
		for i := range x {
			x[i] += a * p[i]
			r[i] -= a * ap[i]
		}
		old := rr
		rr = dot(r, r)
		for i := range p {
			p[i] = r[i] + rr/old*p[i]
		}
	}
	return x
}

// endregion

// region inverse

// First returns the smallest eigenvalue of the five-point matrix and its
// eigenvector of length 1, by the given number of steps of inverse iteration.
func (g *Grid) First(steps int) (float64, []float64) {
	u := make([]float64, len(g.Near))
	for i := range u {
		u[i] = 1 / math.Sqrt(float64(len(u)))
	}
	lambda := 0.0
	for ; steps > 0; steps-- {
		v := g.Solve(u, 1e-10)
		size := math.Sqrt(dot(v, v))
		for i := range u {
			u[i] = v[i] / size
		}
		lambda = dot(u, g.Apply(u))
	}
	return lambda, u
}

// endregion

// Square, LShape and Disc give the grids for the unit square, for the square
// of side 2 without its upper right quarter, and for the unit disc. The step
// is 1/n.
func Square(n int) *Grid {
	return NewGrid(n, 1/float64(n), func(i, j int) bool { return true })
}

func LShape(n int) *Grid {
	return NewGrid(2*n, 1/float64(n), func(i, j int) bool { return i < n || j < n })
}

func Disc(n int) *Grid {
	return NewGrid(2*n, 1/float64(n), func(i, j int) bool {
		return (i-n)*(i-n)+(j-n)*(j-n) < n*n
	})
}
