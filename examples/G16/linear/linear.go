// Package linear computes with symplectic matrices: symplectic bases,
// polar forms, the numbers of Williamson, shadows of balls and the index
// of a loop. The coordinates of R^{2n} are q_1, ..., q_n, p_1, ..., p_n.
package linear

import (
	"errors"
	"math"
	"math/cmplx"
	"sort"
)

// Mat is a matrix, stored by rows.
type Mat [][]float64

// New returns the zero matrix with r rows and c columns.
func New(r, c int) Mat {
	m := make(Mat, r)
	for i := range m {
		m[i] = make([]float64, c)
	}
	return m
}

// Diag returns a diagonal matrix.
func Diag(d ...float64) Mat {
	m := New(len(d), len(d))
	for i, x := range d {
		m[i][i] = x
	}
	return m
}

// J0 returns the matrix of the multiplication by i on R^{2n}.
func J0(n int) Mat {
	m := New(2*n, 2*n)
	for i := 0; i < n; i++ {
		m[i][n+i] = -1
		m[n+i][i] = 1
	}
	return m
}

// Mul returns the product of the matrices.
func Mul(a Mat, more ...Mat) Mat {
	for _, b := range more {
		c := New(len(a), len(b[0]))
		for i := range a {
			for k, x := range a[i] {
				for j, y := range b[k] {
					c[i][j] += x * y
				}
			}
		}
		a = c
	}
	return a
}

// T returns the transposed matrix.
func T(a Mat) Mat {
	c := New(len(a[0]), len(a))
	for i := range a {
		for j, x := range a[i] {
			c[j][i] = x
		}
	}
	return c
}

// region form

// Omega returns the value of the standard form on v and w.
func Omega(v, w []float64) float64 {
	n, s := len(v)/2, 0.0
	for i := 0; i < n; i++ {
		s += v[i]*w[n+i] - v[n+i]*w[i]
	}
	return s
}

// endregion

// Dot returns the inner product of v and w.
func Dot(v, w []float64) float64 {
	s := 0.0
	for i, x := range v {
		s += x * w[i]
	}
	return s
}

// IsSymplectic tests if the columns of p form a symplectic basis.
func IsSymplectic(p Mat, tol float64) bool {
	c, j := T(p), J0(len(p)/2)
	for a := range c {
		for b := range c {
			// J0[b][a] is the value of the form on the basis vectors a and b.
			if math.Abs(Omega(c[a], c[b])-j[b][a]) > tol {
				return false
			}
		}
	}
	return true
}

// Eigen returns the eigenvalues of a symmetric matrix and an orthogonal
// matrix whose columns are eigenvectors, by the rotations of Jacobi.
func Eigen(s Mat) ([]float64, Mat) {
	n := len(s)
	a, v := New(n, n), New(n, n)
	for i := range s {
		copy(a[i], s[i])
		v[i][i] = 1
	}
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for i := range a {
			for j := 0; j < i; j++ {
				off += a[i][j] * a[i][j]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if a[p][q] == 0 {
					continue
				}
				h := math.Atan2(2*a[p][q], a[q][q]-a[p][p]) / 2
				c, d := math.Cos(h), math.Sin(h)
				for k := 0; k < n; k++ {
					x, y := a[k][p], a[k][q]
					a[k][p], a[k][q] = c*x-d*y, d*x+c*y
				}
				for k := 0; k < n; k++ {
					x, y := a[p][k], a[q][k]
					a[p][k], a[q][k] = c*x-d*y, d*x+c*y
				}
				for k := 0; k < n; k++ {
					x, y := v[k][p], v[k][q]
					v[k][p], v[k][q] = c*x-d*y, d*x+c*y
				}
			}
		}
	}
	w := make([]float64, n)
	for i := range w {
		w[i] = a[i][i]
	}
	return w, v
}

// Power returns the real power t of a positive definite symmetric matrix.
func Power(s Mat, t float64) Mat {
	w, v := Eigen(s)
	d := make([]float64, len(w))
	for i, x := range w {
		d[i] = math.Pow(x, t)
	}
	return Mul(v, Diag(d...), T(v))
}

// Polar returns the orthogonal and the positive factor of p = u s.
func Polar(p Mat) (u, s Mat) {
	m := Mul(T(p), p)
	return Mul(p, Power(m, -0.5)), Power(m, 0.5)
}

// region williamson

// Williamson returns the numbers r_1^2 <= ... <= r_n^2 of the form
// Q(z) = <Sz, z>. The areas of the normal form are pi r_j^2.
func Williamson(s Mat) []float64 {
	root := Power(s, 0.5)
	b := Mul(root, J0(len(s)/2), root)
	m, _ := Eigen(Mul(T(b), b))
	sort.Sort(sort.Reverse(sort.Float64Slice(m)))
	var r2 []float64
	for j := 0; j < len(m); j += 2 {
		r2 = append(r2, 1/math.Sqrt(m[j]))
	}
	return r2
}

// endregion

// region shadow

// Shadow returns the area of the projection of P(B) to the plane of the
// coordinates i and j, where B is the ball of radius r.
func Shadow(p Mat, i, j int, r float64) float64 {
	u, v := p[i], p[j]
	d := Dot(u, u)*Dot(v, v) - Dot(u, v)*Dot(u, v)
	return math.Pi * r * r * math.Sqrt(d)
}

// endregion

// SymplecticBasis extends the independent vectors z, on which the form w is
// zero, to a symplectic basis e_1, ..., e_n, f_1, ..., f_n with e_j = z_j.
// The form is given by its skew matrix, and it must not be degenerate.
func SymplecticBasis(w Mat, z ...[]float64) (Mat, error) {
	dim := len(w)
	form := func(a, b []float64) float64 {
		return Dot(a, T(Mul(w, T(Mat{b})))[0])
	}
	unit := func(k int) []float64 {
		e := make([]float64, dim)
		e[k] = 1
		return e
	}
	var es, fs [][]float64
	// clean removes the part of x in the span of the pairs found so far.
	clean := func(x []float64) []float64 {
		y := append([]float64(nil), x...)
		for i := range fs {
			a, b := form(x, fs[i]), form(es[i], x)
			for k := range y {
				y[k] -= a*es[i][k] + b*fs[i][k]
			}
		}
		return y
	}
	for len(es) < dim/2 {
		k := len(es)
		var e []float64
		if k < len(z) {
			e = clean(z[k])
		} else {
			best := 0.0
			for j := 0; j < dim; j++ {
				if x := clean(unit(j)); Dot(x, x) > best {
					e, best = x, Dot(x, x)
				}
			}
		}
		// f must have the value 1 on e and 0 on the vectors of z to come.
		rows, rhs := Mat{}, []float64{1}
		rows = append(rows, T(Mul(T(w), T(Mat{e})))[0])
		for _, y := range tail(z, k+1) {
			rows = append(rows, T(Mul(T(w), T(Mat{y})))[0])
			rhs = append(rhs, 0)
		}
		f, err := leastNorm(rows, rhs)
		if err != nil {
			return nil, err
		}
		f = clean(f)
		es, fs = append(es, e), append(fs, f)
	}
	return T(append(append(Mat{}, es...), fs...)), nil
}

func tail(z [][]float64, k int) [][]float64 {
	if k >= len(z) {
		return nil
	}
	return z[k:]
}

// leastNorm returns the shortest x with a x = b, for independent rows.
func leastNorm(a Mat, b []float64) ([]float64, error) {
	g := Mul(a, T(a))
	n := len(g)
	y := append([]float64(nil), b...)
	for i := 0; i < n; i++ {
		p := i
		for k := i; k < n; k++ {
			if math.Abs(g[k][i]) > math.Abs(g[p][i]) {
				p = k
			}
		}
		if math.Abs(g[p][i]) < 1e-12 {
			return nil, errors.New("linear: the form is degenerate or the vectors are dependent")
		}
		g[i], g[p], y[i], y[p] = g[p], g[i], y[p], y[i]
		for k := i + 1; k < n; k++ {
			c := g[k][i] / g[i][i]
			for j := i; j < n; j++ {
				g[k][j] -= c * g[i][j]
			}
			y[k] -= c * y[i]
		}
	}
	for i := n - 1; i >= 0; i-- {
		for j := i + 1; j < n; j++ {
			y[i] -= g[i][j] * y[j]
		}
		y[i] /= g[i][i]
	}
	return T(Mul(T(a), T(Mat{y})))[0], nil
}

// det returns the determinant of a complex matrix.
func det(m [][]complex128) complex128 {
	d := complex(1, 0)
	for i := range m {
		p := i
		for k := i; k < len(m); k++ {
			if cmplx.Abs(m[k][i]) > cmplx.Abs(m[p][i]) {
				p = k
			}
		}
		if m[p][i] == 0 {
			return 0
		}
		if p != i {
			m[i], m[p] = m[p], m[i]
			d = -d
		}
		d *= m[i][i]
		for k := i + 1; k < len(m); k++ {
			c := m[k][i] / m[i][i]
			for j := i; j < len(m); j++ {
				m[k][j] -= c * m[i][j]
			}
		}
	}
	return d
}

// Rho returns the squared determinant of a Lagrangian subspace. The columns
// of the frame are a basis, with the part in q above the part in p.
func Rho(frame Mat) complex128 {
	n := len(frame) / 2
	z := make([][]complex128, n)
	for i := range z {
		for j := 0; j < n; j++ {
			z[i] = append(z[i], complex(frame[i][j], frame[n+i][j]))
		}
	}
	d := det(z)
	a := cmplx.Abs(d)
	return d * d / complex(a*a, 0)
}

// Turns returns the degree of a loop in the unit circle. The loop must turn
// by less than a half turn in each of the steps.
func Turns(loop func(t float64) complex128, steps int) int {
	sum := 0.0
	for k := 0; k < steps; k++ {
		a := loop(float64(k) / float64(steps))
		b := loop(float64(k+1) / float64(steps))
		sum += cmplx.Phase(b / a)
	}
	return int(math.Round(sum / (2 * math.Pi)))
}

// LagrangianIndex returns the Maslov index of a loop of frames.
func LagrangianIndex(loop func(t float64) Mat, steps int) int {
	return Turns(func(t float64) complex128 { return Rho(loop(t)) }, steps)
}

// GroupIndex returns the Maslov index of a loop of symplectic matrices.
func GroupIndex(loop func(t float64) Mat, steps int) int {
	return Turns(func(t float64) complex128 {
		u, _ := Polar(loop(t))
		n := len(u) / 2
		z := make([][]complex128, n)
		for i := range z {
			for j := 0; j < n; j++ {
				z[i] = append(z[i], complex(u[i][j], u[n+i][j]))
			}
		}
		return det(z)
	}, steps)
}

// TripleIndex returns the number of positive minus the number of negative
// squares of the form w(v1, v2) + w(v2, v3) + w(v3, v1) on the sum of three
// Lagrangian subspaces, which are given by frames.
func TripleIndex(l1, l2, l3 Mat) int {
	n := len(l1) / 2
	f := []Mat{T(l1), T(l2), T(l3)}
	q := New(3*n, 3*n)
	for a := 0; a < 3; a++ {
		b := (a + 1) % 3
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				x := Omega(f[a][i], f[b][j]) / 2
				q[a*n+i][b*n+j] += x
				q[b*n+j][a*n+i] += x
			}
		}
	}
	w, _ := Eigen(q)
	s := 0
	for _, x := range w {
		if x > 1e-9 {
			s++
		} else if x < -1e-9 {
			s--
		}
	}
	return s
}
