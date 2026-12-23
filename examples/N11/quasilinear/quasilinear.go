// Package quasilinear solves the minimal surface equation over a disc or an
// annulus with linear finite elements, by frozen coefficients and by Newton's
// method, for N11 Elliptic Equations.
package quasilinear

import "math"

// Mesh is a triangulation: the vertices, the triangles as triples of vertices,
// and the marks of the vertices with a given height.
type Mesh struct {
	P     [][2]float64
	T     [][3]int
	Fixed []bool
}

// Polar returns a mesh between the circles with the radii inner and outer,
// with m steps along the radius and k steps around the center. If inner is 0,
// it is a mesh of the disc, and the center is one free vertex.
func Polar(inner, outer float64, m, k int) Mesh {
	var mesh Mesh
	add := func(r, a float64, fixed bool) {
		mesh.P = append(mesh.P, [2]float64{r * math.Cos(a), r * math.Sin(a)})
		mesh.Fixed = append(mesh.Fixed, fixed)
	}
	first := 0 // the first ring that has k vertices
	if inner == 0 {
		add(0, 0, false)
		first = 1
		for i := 0; i < k; i++ {
			mesh.T = append(mesh.T, [3]int{0, 1 + i, 1 + (i+1)%k})
		}
	}
	for j := first; j <= m; j++ {
		for i := 0; i < k; i++ {
			a := 2 * math.Pi * float64(i) / float64(k)
			r := inner + (outer-inner)*float64(j)/float64(m)
			add(r, a, j == m || j == 0)
			if j < m {
				row := first + (j-first)*k
				p, q := row+i, row+(i+1)%k
				mesh.T = append(mesh.T, [3]int{p, p + k, q + k}, [3]int{p, q + k, q})
			}
		}
	}
	return mesh
}

// element returns the area of a triangle and the gradients of the three linear
// functions that are 1 at one vertex and 0 at the other two.
func (m Mesh) element(t [3]int) (float64, [3][2]float64) {
	var g [3][2]float64
	p, q, r := m.P[t[0]], m.P[t[1]], m.P[t[2]]
	det := (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
	for i := range g {
		q, r := m.P[t[(i+1)%3]], m.P[t[(i+2)%3]]
		g[i] = [2]float64{(q[1] - r[1]) / det, (r[0] - q[0]) / det}
	}
	return math.Abs(det) / 2, g
}

// slope returns the gradient of u on a triangle.
func slope(u []float64, t [3]int, g [3][2]float64) (s [2]float64) {
	for i := range t {
		s[0] += u[t[i]] * g[i][0]
		s[1] += u[t[i]] * g[i][1]
	}
	return s
}

// Area returns the area of the graph of u.
func (m Mesh) Area(u []float64) float64 {
	sum := 0.0
	for _, t := range m.T {
		area, g := m.element(t)
		s := slope(u, t, g)
		sum += area * math.Sqrt(1+s[0]*s[0]+s[1]*s[1])
	}
	return sum
}

// region linearize

// A Method gives the matrix of the linear problem for the slope s. The three
// numbers are the entries 11, 12 and 22.
type Method func(s [2]float64) [3]float64

// Frozen keeps the factor 1/W of the last step.
func Frozen(s [2]float64) [3]float64 {
	w := math.Sqrt(1 + s[0]*s[0] + s[1]*s[1])
	return [3]float64{1 / w, 0, 1 / w}
}

// Newton is the second derivative of the area.
func Newton(s [2]float64) [3]float64 {
	w := math.Sqrt(1 + s[0]*s[0] + s[1]*s[1])
	c := w * w * w
	return [3]float64{(1 + s[1]*s[1]) / c, -s[0] * s[1] / c, (1 + s[0]*s[0]) / c}
}

// Step replaces u by u - d, where d solves the linear problem with the matrix
// of the method at u, and the right side is the derivative of the area. If the
// area does not fall, it halves d. It returns the largest change.
func (m Mesh) Step(u []float64, method Method) float64 {
	k := newMatrix(m)
	b := m.Derivative(u)
	for n, t := range m.T {
		area, g := m.element(t)
		a := method(slope(u, t, g))
		for i := range t {
			for j := range t {
				k.e[n][i][j] = area * (a[0]*g[i][0]*g[j][0] + a[2]*g[i][1]*g[j][1] +
					a[1]*(g[i][0]*g[j][1]+g[i][1]*g[j][0]))
			}
		}
	}
	d := k.solve(b)
	old, v := m.Area(u), make([]float64, len(u))
	for part := 1.0; ; part /= 2 {
		most := 0.0
		for i := range u {
			v[i] = u[i] - part*d[i]
			most = max(most, math.Abs(part*d[i]))
		}
		if m.Area(v) <= old*(1+1e-13) || part < 1e-6 {
			copy(u, v)
			return most
		}
	}
}

// endregion

// Derivative returns the integrals of grad u . grad v / W, where v runs through
// the basis functions of the free vertices.
func (m Mesh) Derivative(u []float64) []float64 {
	b := m.flux(u)
	for i := range b {
		if m.Fixed[i] {
			b[i] = 0
		}
	}
	return b
}

// flux returns the same integrals for all basis functions.
func (m Mesh) flux(u []float64) []float64 {
	b := make([]float64, len(u))
	for _, t := range m.T {
		area, g := m.element(t)
		s := slope(u, t, g)
		w := math.Sqrt(1 + s[0]*s[0] + s[1]*s[1])
		for i := range t {
			b[t[i]] += area * (s[0]*g[i][0] + s[1]*g[i][1]) / w
		}
	}
	return b
}

// Pull returns the vertical force of the film on the first ring of k vertices,
// divided by 2 pi. For a radial film it is the number c of the text.
func (m Mesh) Pull(u []float64, k int) float64 {
	sum := 0.0
	for _, f := range m.flux(u)[:k] {
		sum += f
	}
	return sum / (2 * math.Pi)
}

// Start returns the discrete harmonic function with the values g at the fixed
// vertices.
func (m Mesh) Start(g func(x, y float64) float64) []float64 {
	k := newMatrix(m)
	u, b := make([]float64, len(m.P)), make([]float64, len(m.P))
	for i, p := range m.P {
		if m.Fixed[i] {
			u[i] = g(p[0], p[1])
		}
	}
	for n, t := range m.T {
		area, g := m.element(t)
		s := slope(u, t, g)
		for i := range t {
			b[t[i]] += area * (s[0]*g[i][0] + s[1]*g[i][1])
			for j := range t {
				k.e[n][i][j] = area * (g[i][0]*g[j][0] + g[i][1]*g[j][1])
			}
		}
	}
	for i := range b {
		if m.Fixed[i] {
			b[i] = 0
		}
	}
	for i, d := range k.solve(b) {
		u[i] -= d
	}
	return u
}

// Solve starts with the harmonic function and repeats Step until the largest
// change is below tol, at most limit times. It returns u and all changes.
func (m Mesh) Solve(g func(x, y float64) float64, method Method, tol float64, limit int) ([]float64, []float64) {
	u := m.Start(g)
	var change []float64
	for len(change) < limit {
		change = append(change, m.Step(u, method))
		if change[len(change)-1] < tol {
			break
		}
	}
	return u, change
}

// Catenoid returns the number c <= 1 of the film of height h between the rings
// with the radii 1 and big, or false if there is none.
func Catenoid(h, big float64) (float64, bool) {
	height := func(c float64) float64 { return c * (math.Acosh(big/c) - math.Acosh(1/c)) }
	if h > height(1) {
		return 0, false
	}
	low, high := 1e-9, 1.0
	for i := 0; i < 100; i++ {
		c := (low + high) / 2
		if height(c) < h {
			low = c
		} else {
			high = c
		}
	}
	return low, true
}

// matrix holds one 3 x 3 matrix for each triangle.
type matrix struct {
	m Mesh
	e [][3][3]float64
}

func newMatrix(m Mesh) matrix { return matrix{m, make([][3][3]float64, len(m.T))} }

func (k matrix) apply(d, w []float64) {
	for i := range w {
		w[i] = 0
	}
	for n, t := range k.m.T {
		for i := range t {
			for j := range t {
				w[t[i]] += k.e[n][i][j] * d[t[j]]
			}
		}
	}
	for i := range w {
		if k.m.Fixed[i] {
			w[i] = 0
		}
	}
}

// solve is the method of conjugate gradients, with the diagonal as the
// preconditioner. The solution is 0 at the fixed vertices.
func (k matrix) solve(b []float64) []float64 {
	n := len(b)
	x, r, z, d, w := make([]float64, n), append([]float64{}, b...), make([]float64, n), make([]float64, n), make([]float64, n)
	diag := make([]float64, n)
	for e, t := range k.m.T {
		for i := range t {
			diag[t[i]] += k.e[e][i][i]
		}
	}
	rz := 0.0
	for i := range r {
		z[i] = r[i] / diag[i]
		d[i] = z[i]
		rz += r[i] * z[i]
	}
	for stop, step := 1e-26*rz, 0; rz > stop && step < 20*n; step++ {
		k.apply(d, w)
		dw := 0.0
		for i := range d {
			dw += d[i] * w[i]
		}
		alpha, old := rz/dw, rz
		rz = 0
		for i := range x {
			x[i] += alpha * d[i]
			r[i] -= alpha * w[i]
			z[i] = r[i] / diag[i]
			rz += r[i] * z[i]
		}
		for i := range d {
			d[i] = z[i] + rz/old*d[i]
		}
	}
	return x
}
