// Package decompositions factors matrices of SL(n, R): the Iwasawa, polar and
// KAK factorizations and the Bruhat permutation. It also computes restricted
// roots with their multiplicities.
package decompositions

import (
	"math"
	"slices"
)

// Matrix is a real matrix as a list of rows.
type Matrix [][]float64

// New returns the zero matrix with r rows and c columns.
func New(r, c int) Matrix {
	m := make(Matrix, r)
	for i := range m {
		m[i] = make([]float64, c)
	}
	return m
}

// Identity returns the identity matrix of size n.
func Identity(n int) Matrix {
	m := New(n, n)
	for i := range m {
		m[i][i] = 1
	}
	return m
}

// Diag returns the diagonal matrix with the entries d.
func Diag(d []float64) Matrix {
	m := New(len(d), len(d))
	for i, x := range d {
		m[i][i] = x
	}
	return m
}

// Mul returns the product of its arguments.
func Mul(ms ...Matrix) Matrix {
	p := ms[0]
	for _, b := range ms[1:] {
		q := New(len(p), len(b[0]))
		for i := range p {
			for k, x := range p[i] {
				for j, y := range b[k] {
					q[i][j] += x * y
				}
			}
		}
		p = q
	}
	return p
}

// Transpose returns the transpose of m.
func Transpose(m Matrix) Matrix {
	t := New(len(m[0]), len(m))
	for i, r := range m {
		for j, x := range r {
			t[j][i] = x
		}
	}
	return t
}

func dot(v, w []float64) float64 {
	s := 0.0
	for i, x := range v {
		s += x * w[i]
	}
	return s
}

// Iwasawa returns k, a, n with g = k diag(a) n. The matrix k is orthogonal, the
// numbers a are positive, and n is upper triangular with ones on the diagonal.
//
// region iwasawa
func Iwasawa(g Matrix) (k Matrix, a []float64, n Matrix) {
	q, n := Transpose(g), Identity(len(g)) // the rows of q are the columns of g
	a = make([]float64, len(g))
	for j := range q {
		a[j] = math.Sqrt(dot(q[j], q[j]))
		for l := range q[j] {
			q[j][l] /= a[j]
		}
		for m := j + 1; m < len(q); m++ {
			c := dot(q[j], q[m])
			n[j][m] = c / a[j]
			for l := range q[m] {
				q[m][l] -= c * q[j][l]
			}
		}
	}
	return Transpose(q), a, n
}

// endregion

// KAK returns k1, a, k2 with g = k1 diag(a) k2 for a square matrix with positive
// determinant. Both k1 and k2 are rotations, and a is positive and decreasing.
//
// region kak
func KAK(g Matrix) (k1 Matrix, a []float64, k2 Matrix) {
	q, v := Transpose(g), Identity(len(g)) // rows are columns; q = (gv)^T
	for turned := true; turned; {
		turned = false
		for i := range q {
			for j := i + 1; j < len(q); j++ {
				x, y, z := dot(q[i], q[i]), dot(q[j], q[j]), dot(q[i], q[j])
				if math.Abs(z) > 1e-14*math.Sqrt(x*y) {
					turned = true
					turn(q[i], q[j], x, y, z)
					turn(v[i], v[j], x, y, z)
				}
			}
		}
	}
	return finish(q, v)
}

// endregion

// turn rotates the pair v, w by the angle that makes two vectors with the inner
// products x, y and z orthogonal.
func turn(v, w []float64, x, y, z float64) {
	sin, cos := math.Sincos(0.5 * math.Atan2(2*z, x-y))
	for l := range v {
		v[l], w[l] = cos*v[l]+sin*w[l], cos*w[l]-sin*v[l]
	}
}

// finish sorts the lengths of the rows of q and makes both factors rotations.
func finish(q, v Matrix) (Matrix, []float64, Matrix) {
	order := make([]int, len(q))
	for i := range order {
		order[i] = i
	}
	slices.SortFunc(order, func(i, j int) int {
		if dot(q[i], q[i]) > dot(q[j], q[j]) {
			return -1
		}
		return 1
	})
	k1, k2, a := make(Matrix, len(q)), make(Matrix, len(q)), make([]float64, len(q))
	for i, o := range order {
		a[i] = math.Sqrt(dot(q[o], q[o]))
		k1[i], k2[i] = q[o], v[o]
		for l := range k1[i] {
			k1[i][l] /= a[i]
		}
	}
	if Det(k2) < 0 {
		for l := range k1[0] {
			k1[0][l], k2[0][l] = -k1[0][l], -k2[0][l]
		}
	}
	return Transpose(k1), a, k2
}

// Polar returns the rotation k and the positive matrix p with g = kp.
func Polar(g Matrix) (k, p Matrix) {
	k1, a, k2 := KAK(g)
	return Mul(k1, k2), Mul(Transpose(k2), Diag(a), k2)
}

// Det returns the determinant of m.
func Det(m Matrix) float64 {
	a, d := New(len(m), len(m)), 1.0
	for i := range m {
		copy(a[i], m[i])
	}
	for c := range a {
		p := c
		for i := c + 1; i < len(a); i++ {
			if math.Abs(a[i][c]) > math.Abs(a[p][c]) {
				p = i
			}
		}
		if a[p][c] == 0 {
			return 0
		}
		if p != c {
			a[p], a[c], d = a[c], a[p], -d
		}
		d *= a[c][c]
		for i := c + 1; i < len(a); i++ {
			f := a[i][c] / a[c][c]
			for j := c; j < len(a); j++ {
				a[i][j] -= f * a[c][j]
			}
		}
	}
	return d
}
