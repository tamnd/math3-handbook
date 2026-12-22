// Package fem solves the equation of a layered wall and, with linear finite
// elements, Poisson's equation in a polygon, for N11 Elliptic Equations.
package fem

import "math"

// region layers

// Layers returns the flux through a wall of layers with the given widths and
// conductivities, and the temperatures at the ends of the layers.
func Layers(width, cond []float64, left, right float64) (float64, []float64) {
	resistance := 0.0
	for i := range width {
		resistance += width[i] / cond[i]
	}
	flux := (left - right) / resistance
	temp := []float64{left}
	for i := range width {
		temp = append(temp, temp[i]-flux*width[i]/cond[i])
	}
	return flux, temp
}

// endregion

// Mesh is a triangulation: the vertices, the triangles as triples of vertices,
// and the marks of the vertices on the boundary, where the solution is 0.
type Mesh struct {
	P     [][2]float64
	T     [][3]int
	Fixed []bool
}

// Square returns the mesh of the unit square with n steps in each direction.
// Each small square is cut by the diagonal through its lower left corner.
func Square(n int) Mesh {
	var m Mesh
	h := 1 / float64(n)
	for j := 0; j <= n; j++ {
		for i := 0; i <= n; i++ {
			m.P = append(m.P, [2]float64{float64(i) * h, float64(j) * h})
			m.Fixed = append(m.Fixed, i == 0 || j == 0 || i == n || j == n)
		}
	}
	for j := 0; j < n; j++ {
		for i := 0; i < n; i++ {
			a := j*(n+1) + i
			b, c, d := a+1, a+n+1, a+n+2
			m.T = append(m.T, [3]int{a, b, d}, [3]int{a, d, c})
		}
	}
	return m
}

// region element

// Element returns the area of a triangle and the gradients of the three linear
// functions that are 1 at one vertex and 0 at the other two.
func (m Mesh) Element(t [3]int) (float64, [3][2]float64) {
	var g [3][2]float64
	p, q, r := m.P[t[0]], m.P[t[1]], m.P[t[2]]
	det := (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
	for i := range g {
		q, r := m.P[t[(i+1)%3]], m.P[t[(i+2)%3]]
		g[i] = [2]float64{(q[1] - r[1]) / det, (r[0] - q[0]) / det}
	}
	return math.Abs(det) / 2, g
}

// Apply returns the vector of the numbers D(u, v), where v runs through the
// basis functions. At the fixed vertices it returns 0.
func (m Mesh) Apply(u []float64) []float64 {
	w := make([]float64, len(u))
	for _, t := range m.T {
		area, g := m.Element(t)
		var s [2]float64 // the gradient of u on this triangle
		for i := range t {
			s[0] += u[t[i]] * g[i][0]
			s[1] += u[t[i]] * g[i][1]
		}
		for i := range t {
			if !m.Fixed[t[i]] {
				w[t[i]] += area * (s[0]*g[i][0] + s[1]*g[i][1])
			}
		}
	}
	return w
}

// endregion

// Load returns the integrals of f v for the basis functions v, with the rule
// that uses the middle points of the sides.
func (m Mesh) Load(f func(x, y float64) float64) []float64 {
	b := make([]float64, len(m.P))
	for _, t := range m.T {
		area, _ := m.Element(t)
		for i := range t {
			p, q := m.P[t[i]], m.P[t[(i+1)%3]]
			v := area / 6 * f((p[0]+q[0])/2, (p[1]+q[1])/2)
			b[t[i]] += v
			b[t[(i+1)%3]] += v
		}
	}
	for i := range b {
		if m.Fixed[i] {
			b[i] = 0
		}
	}
	return b
}

func dot(a, b []float64) float64 {
	sum := 0.0
	for i := range a {
		sum += a[i] * b[i]
	}
	return sum
}

// region solve

// Solve returns the values at the vertices of the solution of -Laplace u = f by
// the method of conjugate gradients.
func (m Mesh) Solve(f func(x, y float64) float64) []float64 {
	r := m.Load(f)
	u, d := make([]float64, len(r)), append([]float64{}, r...)
	rr := dot(r, r)
	for stop := 1e-24 * rr; rr > stop; {
		w := m.Apply(d)
		alpha := rr / dot(d, w)
		for i := range u {
			u[i] += alpha * d[i]
			r[i] -= alpha * w[i]
		}
		old := rr
		rr = dot(r, r)
		for i := range d {
			d[i] = r[i] + rr/old*d[i]
		}
	}
	return u
}

// endregion

// Energy returns the integral of the square of the gradient of u.
func (m Mesh) Energy(u []float64) float64 {
	return dot(u, m.Apply(u))
}

// EnergyError returns the norm in L^2 of the difference of the gradient of u
// and the field grad, with the middle points of the sides.
func (m Mesh) EnergyError(u []float64, grad func(x, y float64) (float64, float64)) float64 {
	sum := 0.0
	for _, t := range m.T {
		area, g := m.Element(t)
		var s [2]float64
		for i := range t {
			s[0] += u[t[i]] * g[i][0]
			s[1] += u[t[i]] * g[i][1]
		}
		for i := range t {
			p, q := m.P[t[i]], m.P[t[(i+1)%3]]
			a, b := grad((p[0]+q[0])/2, (p[1]+q[1])/2)
			sum += area / 3 * ((a-s[0])*(a-s[0]) + (b-s[1])*(b-s[1]))
		}
	}
	return math.Sqrt(sum)
}

// Corner returns a mesh with n steps on each side of the three unit squares
// that form the L-shaped domain: the square (-1, 1)^2 without [0, 1) x (-1, 0].
func Corner(n int) Mesh {
	var m Mesh
	h, w := 1/float64(n), 2*n+1
	id := make([]int, w*w)
	for j := 0; j < w; j++ {
		for i := 0; i < w; i++ {
			if i > n && j < n {
				continue // outside the domain
			}
			id[j*w+i] = len(m.P)
			m.P = append(m.P, [2]float64{float64(i)*h - 1, float64(j)*h - 1})
			m.Fixed = append(m.Fixed, i == 0 || j == 0 || i == 2*n || j == 2*n || (i >= n && j <= n))
		}
	}
	for j := 0; j < 2*n; j++ {
		for i := 0; i < 2*n; i++ {
			if i >= n && j < n {
				continue
			}
			a := j*w + i
			b, c, d := a+1, a+w, a+w+1
			m.T = append(m.T, [3]int{id[a], id[b], id[d]}, [3]int{id[a], id[d], id[c]})
		}
	}
	return m
}
