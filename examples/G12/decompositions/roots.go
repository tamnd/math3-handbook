package decompositions

import "math"

// Weights returns the eigenvalues of ad h on the Lie algebra spanned by the given
// matrices, rounded to 1e-6, with their multiplicities. The matrix h must be
// symmetric and lie in the algebra, and the algebra must be closed under
// transposes. A complex matrix is entered as a real one of twice the size.
func Weights(h Matrix, span []Matrix) map[float64]int {
	basis := orthonormal(span)
	ad := New(len(basis), len(basis))
	for j, x := range basis {
		p, q := Mul(h, x), Mul(x, h)
		for i, y := range basis {
			for l := range y {
				ad[i][j] += dot(p[l], y[l]) - dot(q[l], y[l])
			}
		}
	}
	m := map[float64]int{}
	for _, x := range symmetric(ad) {
		m[math.Round(x*1e6)/1e6+0]++
	}
	return m
}

// orthonormal applies the Gram-Schmidt process for the inner product tr(XY^T)
// and leaves out the vectors that depend on earlier ones.
func orthonormal(span []Matrix) []Matrix {
	var out []Matrix
	for _, x := range span {
		y := Mul(x, Identity(len(x)))
		for range 2 {
			for _, z := range out {
				c := inner(y, z)
				for l := range y {
					for m := range y[l] {
						y[l][m] -= c * z[l][m]
					}
				}
			}
		}
		if s := math.Sqrt(inner(y, y)); s > 1e-9 {
			for _, r := range y {
				for m := range r {
					r[m] /= s
				}
			}
			out = append(out, y)
		}
	}
	return out
}

func inner(x, y Matrix) float64 {
	s := 0.0
	for l := range x {
		s += dot(x[l], y[l])
	}
	return s
}

// symmetric returns the eigenvalues of a symmetric matrix, by Jacobi rotations.
func symmetric(m Matrix) []float64 {
	a := Mul(m, Identity(len(m)))
	for range 60 {
		for i := range a {
			for j := i + 1; j < len(a); j++ {
				if math.Abs(a[i][j]) < 1e-14 {
					continue
				}
				x, y, z := a[i][i], a[j][j], a[i][j]
				turn(a[i], a[j], x, y, z)
				a = Transpose(a)
				turn(a[i], a[j], x, y, z)
			}
		}
	}
	d := make([]float64, len(a))
	for i := range d {
		d[i] = a[i][i]
	}
	return d
}

// SU returns matrices that span su(p, q), each complex entry x + iy as the block
// ((x, -y), (y, x)).
func SU(p, q int) []Matrix {
	n := p + q
	unit := func(terms ...[4]float64) Matrix { // row, column, real part, imaginary part
		m := New(2*n, 2*n)
		for _, t := range terms {
			i, j := 2*int(t[0]), 2*int(t[1])
			m[i][j] += t[2]
			m[i+1][j+1] += t[2]
			m[i][j+1] -= t[3]
			m[i+1][j] += t[3]
		}
		return m
	}
	var s []Matrix
	for i := range n {
		for j := i + 1; j < n; j++ {
			e := -1.0 // a pair with the same sign is skew-Hermitian
			if i < p && j >= p {
				e = 1
			}
			a, b := float64(i), float64(j)
			s = append(s, unit([4]float64{a, a, 0, 1}, [4]float64{b, b, 0, -1}),
				unit([4]float64{a, b, 1, 0}, [4]float64{b, a, e, 0}),
				unit([4]float64{a, b, 0, 1}, [4]float64{b, a, 0, -e}))
		}
	}
	return s
}

// Boost returns the element of the space a of su(p, q) with the values t.
func Boost(p, q int, t []float64) Matrix {
	m := New(2*(p+q), 2*(p+q))
	for i, x := range t {
		for l := range 2 {
			m[2*i+l][2*(p+i)+l], m[2*(p+i)+l][2*i+l] = x, x
		}
	}
	return m
}
