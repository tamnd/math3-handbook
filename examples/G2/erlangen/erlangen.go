// Package erlangen computes with the reflections of a symmetric bilinear
// form. One function writes an isometry of E^2, S^2 or H^2 as a product of
// at most three reflections, another writes an element of O(B) for a
// diagonal form B on R^n as a product of at most n reflections, and a third
// computes the distance of the Klein model as a cross ratio. It goes with
// G2, Chapter 12, Section 12.7, and it uses the package hyper of Chapter 10.
package erlangen

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G2/hyper"
)

// A Vec is a vector of R^3, as in the package hyper.
type Vec = hyper.Vec

// A Mat is a 3 by 3 matrix, as in the package hyper.
type Mat = hyper.Mat

// region form
// A Form is the diagonal form B(x, y) = d1 x1 y1 + ... + dn xn yn.
type Form []float64

// Apply returns B(x, y).
func (b Form) Apply(x, y []float64) float64 {
	s := 0.0
	for i, d := range b {
		s += d * x[i] * y[i]
	}
	return s
}

// Reflection returns the matrix of r_v(x) = x - 2 B(x, v)/B(v, v) v, the
// reflection of B in a vector v with B(v, v) != 0.
func (b Form) Reflection(v []float64) [][]float64 {
	n, q := len(b), b.Apply(v, v)
	r := make([][]float64, n)
	for i := range n {
		r[i] = make([]float64, n)
		for j := range n {
			r[i][j] = -2 * v[i] * b[j] * v[j] / q
		}
		r[i][i]++
	}
	return r
}

// endregion form

// region cartan
// Decompose returns vectors v1, ..., vk with k <= n and A = r_v1 ... r_vk,
// for A in O(B). At most one entry of B may be negative, and it must be the
// last. Step i makes the product fix e_i, for i = n, ..., 1.
func (b Form) Decompose(a [][]float64, tol float64) [][]float64 {
	n := len(b)
	var vs [][]float64
	for i := n - 1; i >= 0; i-- {
		v := make([]float64, n) // v = A e_i - e_i
		for k := range n {
			v[k] = a[k][i]
		}
		v[i]--
		if norm(v) <= tol {
			continue // A fixes e_i already
		}
		vs = append(vs, v)
		a = mul(b.Reflection(v), a) // r_v maps A e_i to e_i
	}
	return vs
}

// endregion cartan

func norm(v []float64) float64 {
	s := 0.0
	for _, x := range v {
		s += x * x
	}
	return math.Sqrt(s)
}

func mul(a, b [][]float64) [][]float64 {
	n := len(a)
	c := make([][]float64, n)
	for i := range n {
		c[i] = make([]float64, n)
		for j := range n {
			for k := range n {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// region chart
// Reflect returns the matrix I - 2 (J m) m^T / (m^T J m), J = diag(1, 1, e).
// For e = 1 or e = -1 it is the reflection of the form diag(1, 1, e) in the
// vector J m. For e = 0 it is the reflection of the chart x3 = 1 in the line
// m1 u1 + m2 u2 + m3 = 0. In each case it fixes the plane m . x = 0.
func Reflect(e float64, m Vec) Mat {
	jm := Vec{m[0], m[1], e * m[2]}
	q := m[0]*jm[0] + m[1]*jm[1] + m[2]*jm[2]
	var r Mat
	for i := range 3 {
		for j := range 3 {
			r[i][j] = -2 * jm[i] * m[j] / q
		}
		r[i][i]++
	}
	return r
}

// Decompose returns at most three covectors m1, ..., mk with
// A = Reflect(e, m1) ... Reflect(e, mk). A is in O(3) for e = 1, in
// O+(2,1) for e = -1, and the matrix [[Q, t], [0, 1]] of the motion
// u -> Q u + t of the plane for e = 0.
func Decompose(e float64, a Mat, tol float64) []Vec {
	var ms []Vec
	w := a.Apply(hyper.Origin) // the image of the base point e3
	if math.Hypot(w[0], w[1]) > tol || w[2] < 0 {
		m := Vec{w[0], w[1], e * (w[2] - 1)} // J(w - e3)
		// For w3 > 0 the same value, without cancellation:
		if w[2] > 0 {
			m[2] = -(w[0]*w[0] + w[1]*w[1]) / (1 + w[2])
		}
		ms = append(ms, m)
		a = hyper.Mul(Reflect(e, m), a) // now a fixes e3
	}
	// a is diag(Q, 1) with Q in O(2): one or two lines through e3.
	q00, q01, q10 := a[0][0], a[0][1], a[1][0]
	if q00*a[1][1]-q01*q10 < 0 { // Q is the reflection in the line at angle t
		t := math.Atan2(q10, q00) / 2
		return append(ms, Vec{-math.Sin(t), math.Cos(t), 0})
	}
	if t := math.Atan2(q10, q00); math.Abs(t) > tol { // Q is a rotation by t
		ms = append(ms, Vec{-math.Sin(t / 2), math.Cos(t / 2), 0}, Vec{0, 1, 0})
	}
	return ms
}

// endregion chart

// region klein
// KleinDist returns the distance of the points p and q of the open unit
// disc in the Klein model: half of |log (A, B; P, Q)|, where A and B are the
// ends of the chord through p and q.
func KleinDist(p, q [2]float64) float64 {
	d := [2]float64{q[0] - p[0], q[1] - p[1]}
	dd := d[0]*d[0] + d[1]*d[1]
	if dd == 0 {
		return 0
	}
	// p + s d lies on the unit circle when dd s^2 + 2 pd s + pp - 1 = 0.
	pd, pp := p[0]*d[0]+p[1]*d[1], p[0]*p[0]+p[1]*p[1]
	root := math.Sqrt(pd*pd - dd*(pp-1))
	var a, b float64 // the roots, a < 0 < 1 < b, with a b = (pp - 1)/dd
	if pd >= 0 {
		a = (-pd - root) / dd
		b = (pp - 1) / (dd * a)
	} else {
		b = (-pd + root) / dd
		a = (pp - 1) / (dd * b)
	}
	// The cross ratio (A, B; P, Q) in the coordinate s, where P is 0, Q is 1.
	cr := (0 - a) * (1 - b) / ((0 - b) * (1 - a))
	return math.Abs(math.Log(cr)) / 2
}

// endregion klein

// Klein returns the central projection (x1/x3, x2/x3) of a point x of H^2.
func Klein(x Vec) [2]float64 { return [2]float64{x[0] / x[2], x[1] / x[2]} }

// Lift returns the point of H^2 whose central projection is u, |u| < 1.
func Lift(u [2]float64) Vec {
	s := 1 / math.Sqrt(1-u[0]*u[0]-u[1]*u[1])
	return Vec{s * u[0], s * u[1], s}
}
