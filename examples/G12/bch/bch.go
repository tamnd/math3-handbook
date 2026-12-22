// Package bch computes with the exponential map of a Lie group, for G12, Chapter 2: the homogeneous parts of
// X * Y = log(exp X exp Y) by a recursion on the degree, the derivative of exp and its inverse, and the
// exponents of two splitting methods. An element of a Lie algebra is a vector of coordinates, and the algebra is
// given by its bracket.
package bch

import (
	"errors"
	"math"
)

// Vec is an element of a Lie algebra in coordinates.
type Vec []float64

// Bracket is the product of a Lie algebra.
type Bracket func(x, y Vec) Vec

// Comb returns s x + t y.
func Comb(s float64, x Vec, t float64, y Vec) Vec {
	z := make(Vec, len(x))
	for i := range x {
		z[i] = s*x[i] + t*y[i]
	}
	return z
}

// Norm returns the Euclidean length of x.
func Norm(x Vec) float64 {
	s := 0.0
	for _, v := range x {
		s += v * v
	}
	return math.Sqrt(s)
}

// Cross is the bracket of so(3) in the coordinates of the rotation vector. Its constant for Norm is C = 1.
func Cross(a, b Vec) Vec {
	return Vec{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

// CothCoefficients returns the numbers b_0, b_2, b_4, ... up to the index n (with zeros at the odd places) for
// which (z/2) coth(z/2) is the sum of the b_j z^j. They come from the division of the series of cosh(z/2) by the
// series of sinh(z/2)/(z/2).
func CothCoefficients(n int) []float64 {
	b := make([]float64, n+1)
	c, s := make([]float64, n+1), make([]float64, n+1)
	f := 1.0 // 1/(2^j j!)
	for j := 0; j <= n; j++ {
		if j%2 == 0 {
			c[j], s[j] = f, f/float64(j+1)
		}
		f /= 2 * float64(j+1)
	}
	for j := 0; j <= n; j += 2 {
		b[j] = c[j]
		for i := 0; i < j; i += 2 {
			b[j] -= b[i] * s[j-i]
		}
	}
	return b
}

// region parts
// Parts returns Z[1], ..., Z[n], the homogeneous parts of X * Y. T[j][m] is the part of degree m+1 of
// (ad Z)^j (X + Y).
func Parts(br Bracket, x, y Vec, n int) []Vec {
	b, zero := CothCoefficients(n), make(Vec, len(x))
	d, z := Comb(1, x, -1, y), make([]Vec, n+1)
	z[0], z[1] = zero, Comb(1, x, 1, y)
	T := [][]Vec{{z[1]}}
	for m := 1; m < n; m++ {
		T[0] = append(T[0], zero)
		T = append(T, make([]Vec, m))
		next := Comb(0.5, br(d, z[m]), 0, zero)
		for j := 1; j <= m; j++ {
			t := zero
			for k := 1; k <= m-j+1; k++ {
				t = Comb(1, t, 1, br(z[k], T[j-1][m-k]))
			}
			T[j] = append(T[j], t)
			next = Comb(1, next, b[j], t)
		}
		z[m+1] = Comb(1/float64(m+1), next, 0, zero)
	}
	return z
}

// endregion

// Sum returns z[1] + ... + z[n].
func Sum(z []Vec, n int) Vec {
	s := make(Vec, len(z[1]))
	for k := 1; k <= n; k++ {
		s = Comb(1, s, 1, z[k])
	}
	return s
}

// Mat is a square matrix stored by rows.
type Mat [][]float64

// Identity returns the n by n identity matrix.
func Identity(n int) Mat {
	m := make(Mat, n)
	for i := range m {
		m[i] = make([]float64, n)
		m[i][i] = 1
	}
	return m
}

// Mul returns the product AB.
func Mul(a, b Mat) Mat {
	n := len(a)
	c := make(Mat, n)
	for i := range c {
		c[i] = make([]float64, n)
		for k := 0; k < n; k++ {
			for j := 0; j < n; j++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// CombMat returns sA + tB.
func CombMat(s float64, a Mat, t float64, b Mat) Mat {
	c := make(Mat, len(a))
	for i := range a {
		c[i] = Comb(s, a[i], t, b[i])
	}
	return c
}

// RowNorm returns the largest sum of the absolute values in a row, a norm with |AB| <= |A||B|.
func RowNorm(a Mat) float64 {
	m := 0.0
	for _, r := range a {
		s := 0.0
		for _, v := range r {
			s += math.Abs(v)
		}
		m = math.Max(m, s)
	}
	return m
}

// Apply returns the product of the matrix A and the vector x.
func Apply(a Mat, x Vec) Vec {
	y := make(Vec, len(a))
	for i := range a {
		for j, v := range a[i] {
			y[i] += v * x[j]
		}
	}
	return y
}

// Ad returns the matrix of ad X in the coordinates: its columns are the brackets of X with the basis vectors.
func Ad(br Bracket, x Vec) Mat {
	n := len(x)
	a := CombMat(0, Identity(n), 0, Identity(n))
	for j := 0; j < n; j++ {
		e := make(Vec, n)
		e[j] = 1
		for i, v := range br(x, e) {
			a[i][j] = v
		}
	}
	return a
}

// Dexp returns the matrix of (1 - e^{-A})/A for A = ad X, and the matrix e^{-A}. The first one sends X' to the left
// velocity of exp X(t). It sums both series for A/2^s with a norm of at most 1/2 to the degree 18, and doubles s
// times: if B = beta(A) and E = e^{-A}, then beta(2A) = (1 + E)B/2 and e^{-2A} = E^2.
func Dexp(a Mat) (Mat, Mat) {
	s := 0
	for v := RowNorm(a); v > 0.5; v /= 2 {
		s++
	}
	one := Identity(len(a))
	h := CombMat(-math.Ldexp(1, -s), a, 0, a)
	beta, e, term := one, one, one
	for k := 1; k <= 18; k++ {
		term = CombMat(1/float64(k), Mul(term, h), 0, one)
		e = CombMat(1, e, 1, term)
		beta = CombMat(1, beta, 1/float64(k+1), term)
	}
	for ; s > 0; s-- {
		beta = CombMat(0.5, beta, 0.5, Mul(e, beta))
		e = Mul(e, e)
	}
	return beta, e
}

// ErrSingular is returned if exp is not a local diffeomorphism at the given point, up to rounding.
var ErrSingular = errors.New("bch: the derivative of exp is singular")

// DexpInv solves beta(A) x = v by elimination with partial pivoting. A pivot below 1e-10 counts as zero.
func DexpInv(a Mat, v Vec) (Vec, error) {
	m, _ := Dexp(a)
	n := len(m)
	for i := range m {
		m[i] = append(append([]float64{}, m[i]...), v[i])
	}
	for c := 0; c < n; c++ {
		p := c
		for i := c; i < n; i++ {
			if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
				p = i
			}
		}
		if math.Abs(m[p][c]) < 1e-10 {
			return nil, ErrSingular
		}
		m[c], m[p] = m[p], m[c]
		for i := 0; i < n; i++ {
			if i != c {
				f := m[i][c] / m[c][c]
				for j := c; j <= n; j++ {
					m[i][j] -= f * m[c][j]
				}
			}
		}
	}
	x := make(Vec, n)
	for i := range x {
		x[i] = m[i][n] / m[i][i]
	}
	return x, nil
}

// Quat is the unit quaternion of a rotation.
type Quat [4]float64

// QuatExp returns the quaternion cos(t/2) + sin(t/2) a/t of the rotation vector a of length t.
func QuatExp(a Vec) Quat {
	t := Norm(a)
	f := 0.5
	if t > 1e-8 {
		f = math.Sin(t/2) / t
	}
	return Quat{math.Cos(t / 2), f * a[0], f * a[1], f * a[2]}
}

// QuatMul returns the product pq.
func QuatMul(p, q Quat) Quat {
	return Quat{
		p[0]*q[0] - p[1]*q[1] - p[2]*q[2] - p[3]*q[3],
		p[0]*q[1] + p[1]*q[0] + p[2]*q[3] - p[3]*q[2],
		p[0]*q[2] - p[1]*q[3] + p[2]*q[0] + p[3]*q[1],
		p[0]*q[3] + p[1]*q[2] - p[2]*q[1] + p[3]*q[0],
	}
}

// QuatLog returns the rotation vector of length at most pi of a unit quaternion.
func QuatLog(q Quat) Vec {
	if q[0] < 0 {
		q = Quat{-q[0], -q[1], -q[2], -q[3]}
	}
	v := Vec{q[1], q[2], q[3]}
	s := Norm(v)
	if s < 1e-300 {
		return Vec{0, 0, 0}
	}
	return Comb(2*math.Atan2(s, q[0])/s, v, 0, v)
}

// Split returns the angle between the rotation exp(a + b) and n steps of a splitting method: exp(a/n) exp(b/n) in
// each step, or exp(a/2n) exp(b/n) exp(a/2n) if symmetric is true.
func Split(a, b Vec, n int, symmetric bool) float64 {
	h := 1 / float64(n)
	step := QuatMul(QuatExp(Comb(h, a, 0, a)), QuatExp(Comb(h, b, 0, b)))
	if symmetric {
		p := QuatExp(Comb(h/2, a, 0, a))
		step = QuatMul(QuatMul(p, QuatExp(Comb(h, b, 0, b))), p)
	}
	q := QuatExp(Comb(-1, a, -1, b))
	for i := 0; i < n; i++ {
		q = QuatMul(q, step)
	}
	return Norm(QuatLog(q))
}
