// Package rough has the two algorithms of Chapter 9 of N11: a finite volume
// solver for div(a grad u) = 0 with a conductivity a that jumps from cell to
// cell, with the measured Hölder exponent of the solution, and the cell problem
// of periodic homogenization.
package rough

import (
	"math"
	"math/rand"
)

// Plate is the unit square with n times n cells. The cell in the column i and
// the row j has the conductivity A[j*N+i] and the center (i+1/2, j+1/2)/N.
type Plate struct {
	N int
	A []float64
}

// NewPlate fills a plate with the values of a at the centers of the cells.
func NewPlate(n int, a func(x, y float64) float64) Plate {
	p := Plate{n, make([]float64, n*n)}
	for k := range p.A {
		p.A[k] = a((float64(k%n)+0.5)/float64(n), (float64(k/n)+0.5)/float64(n))
	}
	return p
}

// Checkerboard has m times m squares with the conductivities a and b in turn.
func Checkerboard(n, m int, a, b float64) Plate {
	return NewPlate(n, func(x, y float64) float64 {
		if (int(x*float64(m))+int(y*float64(m)))%2 == 0 {
			return a
		}
		return b
	})
}

// Random has m times m grains. Each one gets a or b by the toss of a coin.
func Random(n, m int, a, b float64, r *rand.Rand) Plate {
	grain := make([]float64, m*m)
	for k := range grain {
		grain[k] = a
		if r.Intn(2) == 1 {
			grain[k] = b
		}
	}
	return NewPlate(n, func(x, y float64) float64 {
		return grain[int(y*float64(m))*m+int(x*float64(m))]
	})
}

// system is a symmetric system of equations. The conductances E[k] and U[k]
// join the cell k to its neighbors on the right and above. The last column and
// the first are neighbors too, and so are the last row and the first.
type system struct {
	n          int
	e, u, d, b []float64
}

func newSystem(n int) *system {
	v := func() []float64 { return make([]float64, n*n) }
	return &system{n, v(), v(), v(), v()}
}

// near gives the neighbors of the cell k on the right and above.
func (s *system) near(k int) (right, up int) {
	right = k + 1
	if right%s.n == 0 {
		right -= s.n
	}
	return right, (k + s.n) % (s.n * s.n)
}

func (s *system) mul(v []float64) []float64 {
	w := make([]float64, len(v))
	for k := range v {
		r, t := s.near(k)
		w[k] += s.d[k]*v[k] - s.e[k]*v[r] - s.u[k]*v[t]
		w[r] -= s.e[k] * v[k]
		w[t] -= s.u[k] * v[k]
	}
	return w
}

func dot(v, w []float64) float64 {
	s := 0.0
	for k := range v {
		s += v[k] * w[k]
	}
	return s
}

// solve uses conjugate gradients, with the diagonal as a preconditioner.
func (s *system) solve() []float64 {
	v, r := make([]float64, len(s.b)), append([]float64(nil), s.b...)
	z, q := make([]float64, len(r)), make([]float64, len(r))
	rho, first := 0.0, 0.0
	for step := 0; step < 20*s.n+1000; step++ {
		for k := range r {
			z[k] = r[k] / s.d[k]
		}
		old := rho
		rho = dot(r, z)
		if step == 0 {
			first = rho
		}
		if rho <= 1e-22*first {
			break
		}
		beta := 0.0
		if old > 0 {
			beta = rho / old
		}
		for k := range q {
			q[k] = z[k] + beta*q[k]
		}
		w := s.mul(q)
		alpha := rho / dot(q, w)
		for k := range v {
			v[k] += alpha * q[k]
			r[k] -= alpha * w[k]
		}
	}
	return v
}

// region solve

// Edge gives the temperature at a boundary point, or false if no heat flows
// there.
type Edge func(x, y float64) (float64, bool)

// Solve computes the temperature in the cells. The flux through the face
// between two cells is the difference of their temperatures times the harmonic
// mean of their conductivities.
func (p Plate) Solve(g Edge) []float64 {
	n, s := p.N, newSystem(p.N)
	h := 1 / float64(n)
	wall := func(k int, x, y float64) { // half a cell lies before the wall
		if t, ok := g(x, y); ok {
			s.d[k] += 2 * p.A[k]
			s.b[k] += 2 * p.A[k] * t
		}
	}
	for k := range p.A {
		i, j := k%n, k/n
		x, y := (float64(i)+0.5)*h, (float64(j)+0.5)*h
		r, t := s.near(k)
		if i < n-1 {
			s.join(k, r, &s.e[k], harmonic(p.A[k], p.A[r]))
		} else {
			wall(k, 1, y)
		}
		if j < n-1 {
			s.join(k, t, &s.u[k], harmonic(p.A[k], p.A[t]))
		} else {
			wall(k, x, 1)
		}
		if i == 0 {
			wall(k, 0, y)
		}
		if j == 0 {
			wall(k, x, 0)
		}
	}
	return s.solve()
}

// endregion

func harmonic(a, b float64) float64 { return 2 * a * b / (a + b) }

// join writes the conductance c between the cells k and l.
func (s *system) join(k, l int, at *float64, c float64) {
	*at = c
	s.d[k] += c
	s.d[l] += c
}

// region cell

// Cell solves the periodic cell problem for the direction (1, 0). The result is
// the mean flux in this direction, which is the first entry of the homogenized
// matrix.
func (p Plate) Cell() float64 {
	s := newSystem(p.N)
	for k := range p.A {
		r, t := s.near(k)
		c := harmonic(p.A[k], p.A[r])
		s.join(k, r, &s.e[k], c)
		s.join(k, t, &s.u[k], harmonic(p.A[k], p.A[t]))
		s.b[k] += c // the flux of the function x through the face
		s.b[r] -= c
	}
	v, flux := s.solve(), 0.0
	for k := range p.A {
		r, _ := s.near(k)
		flux += s.e[k] * (1 + v[r] - v[k])
	}
	return flux / float64(len(p.A))
}

// endregion

// region oscillation

// Exponent measures the oscillation of u in the balls with the center (x, y)
// and the radii r, r/2, ..., r/2^m. It returns the slope of the best line
// through the points (log r, log osc).
func (p Plate) Exponent(u []float64, x, y, r float64, m int) float64 {
	var sx, sy, sxx, sxy float64
	for l := 0; l <= m; l++ {
		rho := math.Ldexp(r, -l)
		low, high := math.Inf(1), math.Inf(-1)
		for k, v := range u {
			dx := (float64(k%p.N)+0.5)/float64(p.N) - x
			dy := (float64(k/p.N)+0.5)/float64(p.N) - y
			if math.Hypot(dx, dy) <= rho {
				low, high = math.Min(low, v), math.Max(high, v)
			}
		}
		a, b := math.Log(rho), math.Log(high-low)
		sx, sy, sxx, sxy = sx+a, sy+b, sxx+a*a, sxy+a*b
	}
	c := float64(m + 1)
	return (c*sxy - sx*sy) / (c*sxx - sx*sx)
}

// endregion
