// Package monotone computes the matrices of Chapter 8 in floating point:
// functions of symmetric matrices, Loewner matrices of divided differences,
// Kraus matrices, the extreme points g_lambda and operator means.
//
// A17, Chapter 8: Matrix monotone and matrix convex functions. EigSym
// diagonalizes a real symmetric matrix by the cyclic method of Jacobi, and
// Func forms f(A) from the eigenvalues and eigenvectors. Divided and Divided2
// are the divided differences f[a, b] and f[a, u, b] of Section 8.3, and
// LoewnerMatrix and KrausMatrix are the matrices of Loewner's test and of
// Kraus's test. Gap is the smallest eigenvalue of f(B) - f(A), and SearchPair
// looks for a pair A <= B with f(A) not <= f(B). G is the extreme point
// g_lambda of Section 8.6, and SqrtIntegral computes the integral of g_lambda
// against the integrator of the square root of Section 8.7. Hankel is the
// matrix of moments of Section 8.8, and Mean the operator mean of Section
// 8.9. Each region "// region <name>" ends at the next line "// endregion".
package monotone

import (
	"errors"
	"math"
	"math/rand/v2"
	"sort"
)

// Matrix is a dense real matrix, stored by rows.
type Matrix [][]float64

// New returns the zero matrix with m rows and n columns.
func New(m, n int) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

// FromRows returns a copy of rows as a matrix.
func FromRows(rows [][]float64) Matrix {
	a := New(len(rows), len(rows[0]))
	for i, r := range rows {
		copy(a[i], r)
	}
	return a
}

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	a := New(n, n)
	for i := range a {
		a[i][i] = 1
	}
	return a
}

// Clone returns a copy of a.
func (a Matrix) Clone() Matrix { return FromRows(a) }

// T returns the transpose of a.
func (a Matrix) T() Matrix {
	b := New(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			b[j][i] = a[i][j]
		}
	}
	return b
}

// Add returns a + b.
func Add(a, b Matrix) Matrix {
	c := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j] = a[i][j] + b[i][j]
		}
	}
	return c
}

// Minus returns a - b.
func Minus(a, b Matrix) Matrix {
	c := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j] = a[i][j] - b[i][j]
		}
	}
	return c
}

// Scale returns t a.
func Scale(t float64, a Matrix) Matrix {
	c := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j] = t * a[i][j]
		}
	}
	return c
}

// Mul returns the product a b.
func Mul(a, b Matrix) Matrix {
	c := New(len(a), len(b[0]))
	for i := range a {
		for k := range b {
			if a[i][k] == 0 {
				continue
			}
			for j := range b[0] {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// MaxAbs returns the largest absolute value of an entry of a.
func MaxAbs(a Matrix) float64 {
	m := 0.0
	for i := range a {
		for j := range a[i] {
			m = math.Max(m, math.Abs(a[i][j]))
		}
	}
	return m
}

// Symmetrize returns (a + a^T)/2. Products of symmetric matrices that should
// be symmetric differ from it only by rounding.
func Symmetrize(a Matrix) Matrix { return Scale(0.5, Add(a, a.T())) }

// region jacobi
// EigSym returns the eigenvalues of the real symmetric matrix a in increasing
// order, and an orthogonal matrix whose column k is a unit eigenvector for the
// eigenvalue k. Each step of the cyclic method of Jacobi makes one entry
// (p, q) zero by a plane rotation; the sum of squares off the diagonal drops
// by 2 a_pq^2 at each step, and the sweeps stop when it is below 1e-30 times
// the sum of all squares.
func EigSym(a Matrix) ([]float64, Matrix) {
	n := len(a)
	w := a.Clone()
	v := Identity(n)
	total := 0.0
	for i := range w {
		for j := range w[i] {
			total += w[i][j] * w[i][j]
		}
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for i := range w {
			for j := range w[i] {
				if i != j {
					off += w[i][j] * w[i][j]
				}
			}
		}
		if off <= 1e-30*total {
			break
		}
		for p := 0; p < n-1; p++ {
			for q := p + 1; q < n; q++ {
				rotate(w, v, p, q)
			}
		}
	}
	vals := make([]float64, n)
	for i := range vals {
		vals[i] = w[i][i]
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(x, y int) bool { return vals[idx[x]] < vals[idx[y]] })
	sorted := make([]float64, n)
	vecs := New(n, n)
	for k, i := range idx {
		sorted[k] = vals[i]
		for r := 0; r < n; r++ {
			vecs[r][k] = v[r][i]
		}
	}
	return sorted, vecs
}

// rotate makes w_pq zero by w <- R^T w R, where R is the identity outside the
// rows and columns p and q and equals [[c, s], [-s, c]] there. The angle
// solves cot(2 theta) = (w_qq - w_pp)/(2 w_pq); we take the root t = tan theta
// of t^2 + 2 t cot(2 theta) - 1 = 0 with |t| <= 1. It also updates v <- v R.
func rotate(w, v Matrix, p, q int) {
	if w[p][q] == 0 {
		return
	}
	theta := (w[q][q] - w[p][p]) / (2 * w[p][q])
	t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
	if theta < 0 {
		t = -t
	}
	c := 1 / math.Sqrt(t*t+1)
	s := t * c
	n := len(w)
	for k := 0; k < n; k++ {
		wkp, wkq := w[k][p], w[k][q]
		w[k][p] = c*wkp - s*wkq
		w[k][q] = s*wkp + c*wkq
	}
	for k := 0; k < n; k++ {
		wpk, wqk := w[p][k], w[q][k]
		w[p][k] = c*wpk - s*wqk
		w[q][k] = s*wpk + c*wqk
	}
	for k := 0; k < n; k++ {
		vkp, vkq := v[k][p], v[k][q]
		v[k][p] = c*vkp - s*vkq
		v[k][q] = s*vkp + c*vkq
	}
}

// endregion

// MinEig returns the smallest eigenvalue of the symmetric matrix a.
func MinEig(a Matrix) float64 {
	vals, _ := EigSym(a)
	return vals[0]
}

// region func
// Func returns f(a) = V diag(f(lambda_1), ..., f(lambda_n)) V^T for the real
// symmetric matrix a = V diag(lambda) V^T, as in Section 8.2.
func Func(a Matrix, f func(float64) float64) Matrix {
	vals, v := EigSym(a)
	n := len(a)
	c := New(n, n)
	for k, x := range vals {
		fx := f(x)
		for i := 0; i < n; i++ {
			if v[i][k] == 0 {
				continue
			}
			for j := 0; j < n; j++ {
				c[i][j] += fx * v[i][k] * v[j][k]
			}
		}
	}
	return Symmetrize(c)
}

// endregion

// Fn is a real function with its first and second derivatives. The second
// derivative is needed only by Divided2.
type Fn struct {
	F, D, D2 func(float64) float64
}

// near reports whether x and y are so near that the quotient of the
// differences loses most of its digits; then the derivative is used.
func near(x, y float64) bool {
	return math.Abs(x-y) <= 1e-9*math.Max(1, math.Max(math.Abs(x), math.Abs(y)))
}

// region divided
// Divided returns the divided difference f[x, y] = (f(x) - f(y))/(x - y) for
// x != y and f'(x) for x = y.
func Divided(f Fn, x, y float64) float64 {
	if near(x, y) {
		return f.D((x + y) / 2)
	}
	return (f.F(x) - f.F(y)) / (x - y)
}

// Divided2 returns the divided difference f[x, u, y] of three points. For
// x != y it is (f[x, u] - f[u, y])/(x - y). For x = y != u it is the
// derivative of f[., u] at x, which is (f'(x)(x - u) - f(x) + f(u))/(x - u)^2,
// and for x = y = u it is half the second derivative of f at u.
func Divided2(f Fn, x, u, y float64) float64 {
	switch {
	case !near(x, y):
		return (Divided(f, x, u) - Divided(f, u, y)) / (x - y)
	case !near(x, u):
		d := x - u
		return (f.D(x)*d - f.F(x) + f.F(u)) / (d * d)
	default:
		return f.D2(u) / 2
	}
}

// endregion

// region loewner
// LoewnerMatrix returns L_f(lambda_1, ..., lambda_n) = [f[lambda_i,
// lambda_j]]. By Loewner's test, f is monotone of order n on an open
// interval if and only if this matrix is positive semidefinite for all
// points of the interval.
func LoewnerMatrix(f Fn, pts []float64) Matrix {
	n := len(pts)
	l := New(n, n)
	for i := range pts {
		for j := i; j < n; j++ {
			l[i][j] = Divided(f, pts[i], pts[j])
			l[j][i] = l[i][j]
		}
	}
	return l
}

// KrausMatrix returns [f[lambda_i, u, lambda_j]]. By Kraus's test this
// matrix is positive semidefinite when f is convex of order n + 1.
func KrausMatrix(f Fn, pts []float64, u float64) Matrix {
	n := len(pts)
	k := New(n, n)
	for i := range pts {
		for j := i; j < n; j++ {
			k[i][j] = Divided2(f, pts[i], u, pts[j])
			k[j][i] = k[i][j]
		}
	}
	return k
}

// endregion

// region pair
// Gap returns the smallest eigenvalue of f(b) - f(a). It is negative exactly
// when f(a) <= f(b) fails.
func Gap(f func(float64) float64, a, b Matrix) float64 {
	return MinEig(Minus(Func(b, f), Func(a, f)))
}

// RandomPair returns a random pair 0 < A <= B of size n: A = X X^T + eps I
// and B = A + y y^T, with the entries of X and y uniform in [-1, 1].
func RandomPair(r *rand.Rand, n int, eps float64) (Matrix, Matrix) {
	x := New(n, n)
	y := New(n, 1)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			x[i][j] = 2*r.Float64() - 1
		}
		y[i][0] = 2*r.Float64() - 1
	}
	a := Add(Mul(x, x.T()), Scale(eps, Identity(n)))
	b := Add(a, Mul(y, y.T()))
	return Symmetrize(a), Symmetrize(b)
}

// SearchPair draws trials random pairs 0 < A <= B of size n and returns the
// pair with the smallest value of Gap, and that value.
func SearchPair(f func(float64) float64, r *rand.Rand, n, trials int) (Matrix, Matrix, float64) {
	var ba, bb Matrix
	best := math.Inf(1)
	for k := 0; k < trials; k++ {
		a, b := RandomPair(r, n, 0.01)
		if g := Gap(f, a, b); g < best {
			ba, bb, best = a, b, g
		}
	}
	return ba, bb, best
}

// endregion

// region extreme
// G returns g_lambda(t) = t/(lambda + (1 - lambda) t), the extreme points of
// Section 8.6. G(0, t) = 1 and G(1, t) = t.
func G(lambda, t float64) float64 {
	if lambda == 0 {
		return 1
	}
	return t / (lambda + (1-lambda)*t)
}

// SqrtIntegral returns the integral of g_lambda(t) d alpha(lambda) over
// [0, 1] with alpha(lambda) = (2/pi) arcsin(sqrt(lambda)), by the
// substitution lambda = sin^2(theta), alpha = 2 theta/pi and the trapezoid
// rule with m steps on [0, pi/2]. By Section 8.7 the exact value is sqrt(t).
func SqrtIntegral(t float64, m int) float64 {
	h := math.Pi / 2 / float64(m)
	sum := 0.0
	for k := 0; k <= m; k++ {
		s := math.Sin(float64(k) * h)
		v := G(s*s, t)
		if k == 0 || k == m {
			v /= 2
		}
		sum += v
	}
	return 2 / math.Pi * h * sum
}

// endregion

// Hankel returns the matrix [m_{i+j}] with i, j = 0, ..., n - 1. By Section
// 8.8 it is positive semidefinite when m_0, m_1, ... are the moments of an
// operator monotone function on (-1, 1).
func Hankel(m []float64, n int) (Matrix, error) {
	if len(m) < 2*n-1 {
		return nil, errors.New("monotone: too few moments")
	}
	h := New(n, n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			h[i][j] = m[i+j]
		}
	}
	return h, nil
}

// region mean
// Mean returns the operator mean A sigma_f B = A^{1/2} f(A^{-1/2} B A^{-1/2})
// A^{1/2} of two positive definite matrices, as in Section 8.9.
func Mean(f func(float64) float64, a, b Matrix) (Matrix, error) {
	if MinEig(a) <= 0 || MinEig(b) <= 0 {
		return nil, errors.New("monotone: the matrices must be positive definite")
	}
	r := Func(a, math.Sqrt)
	ri := Func(a, func(x float64) float64 { return 1 / math.Sqrt(x) })
	c := Symmetrize(Mul(Mul(ri, b), ri))
	return Symmetrize(Mul(Mul(r, Func(c, f)), r)), nil
}

// endregion

// Inverse returns the inverse of the positive definite matrix a, as f(a)
// with f(t) = 1/t.
func Inverse(a Matrix) Matrix {
	return Func(a, func(x float64) float64 { return 1 / x })
}
