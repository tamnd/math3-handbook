// Package liegroup computes with matrix Lie groups, for G4, Chapter 12: the matrix exponential by scaling and
// squaring with a Taylor step, the commutator bracket of the Lie algebra, Rodrigues's closed form for the
// exponential of a skew 3 by 3 matrix, the test that a matrix of SL(2, R) lies in the image of exp, and the
// double cover SU(2) -> SO(3) that sends a unit quaternion q to the rotation v -> q v q*.
package liegroup

import "math"

// Mat is a square matrix stored by rows.
type Mat [][]float64

// Zero returns the n by n zero matrix.
func Zero(n int) Mat {
	m := make(Mat, n)
	for i := range m {
		m[i] = make([]float64, n)
	}
	return m
}

// Identity returns the n by n identity matrix.
func Identity(n int) Mat {
	m := Zero(n)
	for i := range m {
		m[i][i] = 1
	}
	return m
}

// Mul returns the product AB.
func Mul(a, b Mat) Mat {
	n := len(a)
	c := Zero(n)
	for i := 0; i < n; i++ {
		for k := 0; k < n; k++ {
			if a[i][k] == 0 {
				continue
			}
			for j := 0; j < n; j++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Comb returns sA + tB.
func Comb(s float64, a Mat, t float64, b Mat) Mat {
	n := len(a)
	c := Zero(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			c[i][j] = s*a[i][j] + t*b[i][j]
		}
	}
	return c
}

// Transpose returns the transpose of A.
func Transpose(a Mat) Mat {
	n := len(a)
	c := Zero(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			c[j][i] = a[i][j]
		}
	}
	return c
}

// Trace returns the sum of the diagonal entries.
func Trace(a Mat) float64 {
	s := 0.0
	for i := range a {
		s += a[i][i]
	}
	return s
}

// Det returns the determinant by Gaussian elimination with partial pivoting.
func Det(a Mat) float64 {
	n := len(a)
	m := Comb(1, a, 0, a)
	d := 1.0
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[p][c]) {
				p = r
			}
		}
		if m[p][c] == 0 {
			return 0
		}
		if p != c {
			m[p], m[c] = m[c], m[p]
			d = -d
		}
		d *= m[c][c]
		for r := c + 1; r < n; r++ {
			f := m[r][c] / m[c][c]
			for j := c; j < n; j++ {
				m[r][j] -= f * m[c][j]
			}
		}
	}
	return d
}

// Norm returns the largest absolute row sum, an operator norm.
func Norm(a Mat) float64 {
	best := 0.0
	for i := range a {
		s := 0.0
		for _, x := range a[i] {
			s += math.Abs(x)
		}
		best = math.Max(best, s)
	}
	return best
}

// Dist returns the norm of A - B.
func Dist(a, b Mat) float64 { return Norm(Comb(1, a, -1, b)) }

// Bracket returns the commutator [A, B] = AB - BA, the bracket of the Lie algebra gl(n, R).
func Bracket(a, b Mat) Mat { return Comb(1, Mul(a, b), -1, Mul(b, a)) }

// region exp

// Exp returns e^A by scaling and squaring: it halves A until its norm is at most 1/2, sums the Taylor series
// of the small matrix to 18 terms, and squares the result as many times as it halved.
func Exp(a Mat) Mat {
	n := len(a)
	s := 0
	for nm := Norm(a); nm > 0.5; nm /= 2 {
		s++
	}
	b := Comb(math.Ldexp(1, -s), a, 0, a)
	sum, term := Identity(n), Identity(n)
	for k := 1; k <= 18; k++ {
		term = Comb(1/float64(k), Mul(term, b), 0, b)
		sum = Comb(1, sum, 1, term)
	}
	for i := 0; i < s; i++ {
		sum = Mul(sum, sum)
	}
	return sum
}

// endregion

// Hat returns the skew matrix [w] with [w] v = w x v.
func Hat(w [3]float64) Mat {
	return Mat{{0, -w[2], w[1]}, {w[2], 0, -w[0]}, {-w[1], w[0], 0}}
}

// Rodrigues returns the closed form e^[w] = I + (sin t / t) [w] + ((1 - cos t) / t^2) [w]^2 with t = |w|.
func Rodrigues(w [3]float64) Mat {
	t := math.Sqrt(w[0]*w[0] + w[1]*w[1] + w[2]*w[2])
	if t == 0 {
		return Identity(3)
	}
	k := Hat(w)
	return Comb(1, Comb(1, Identity(3), math.Sin(t)/t, k), (1-math.Cos(t))/(t*t), Mul(k, k))
}

// InExpSL2 reports whether a matrix of SL(2, R) equals e^X for some traceless X. By the classification of
// traceless 2 by 2 matrices this holds exactly when tr g > -2 or g = -I.
func InExpSL2(g Mat) bool {
	tr := Trace(g)
	if tr > -2 {
		return true
	}
	return Dist(g, Comb(-1, Identity(2), 0, g)) < 1e-12
}

// region su2so3

// Quat is the quaternion a + b i + c j + d k.
type Quat [4]float64

// QMul returns the Hamilton product pq, with i^2 = j^2 = k^2 = ijk = -1.
func QMul(p, q Quat) Quat {
	return Quat{
		p[0]*q[0] - p[1]*q[1] - p[2]*q[2] - p[3]*q[3],
		p[0]*q[1] + p[1]*q[0] + p[2]*q[3] - p[3]*q[2],
		p[0]*q[2] - p[1]*q[3] + p[2]*q[0] + p[3]*q[1],
		p[0]*q[3] + p[1]*q[2] - p[2]*q[1] + p[3]*q[0],
	}
}

// Conj returns the conjugate a - b i - c j - d k.
func Conj(q Quat) Quat { return Quat{q[0], -q[1], -q[2], -q[3]} }

// RotationOf returns the matrix of the map v -> q v q* on the pure quaternions, for a unit quaternion q. Its
// column j is q e_j q*, where e_1, e_2, e_3 are i, j, k.
func RotationOf(q Quat) Mat {
	r := Zero(3)
	for j := 0; j < 3; j++ {
		var e Quat
		e[j+1] = 1
		v := QMul(QMul(q, e), Conj(q))
		for i := 0; i < 3; i++ {
			r[i][j] = v[i+1]
		}
	}
	return r
}

// endregion
