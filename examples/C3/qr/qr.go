// Package qr has the programs of Chapter 4 of C3: Householder QR with the compact WY form, Givens rotations
// computed without overflow and QR of a Hessenberg matrix by rotations, classical and modified Gram-Schmidt and
// classical Gram-Schmidt run twice, QR with column pivoting and the Kahan matrix, and least squares by QR, by the
// normal equations and by the augmented system.
package qr

import (
	"errors"
	"math"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
)

// ErrNotPositive is returned when Cholesky meets a pivot that is not positive.
var ErrNotPositive = errors.New("qr: matrix is not positive definite")

// House returns the Householder vector of x: v with v[0] = 1 and beta with (I - beta v vᵀ) x = alpha e_1. The sign
// of alpha is opposite to that of x[0], so v[0] = x[0] - alpha has no cancellation.
func House(x []float64) (v []float64, beta, alpha float64) {
	// region house
	norm := mat.Norm2(x)
	v = append([]float64(nil), x...)
	if norm == 0 {
		v[0] = 1
		return v, 0, 0
	}
	alpha = -norm
	if x[0] < 0 {
		alpha = norm
	}
	v0 := x[0] - alpha // |x[0]| + ||x||, a sum of two numbers of the same sign
	for i := range v {
		v[i] /= v0
	}
	v[0] = 1
	beta = -v0 / alpha // = 2 / (vᵀv)
	// endregion
	return v, beta, alpha
}

// Householder holds A = QR from Householder reflections: the vectors v_k (with v_k[0] = 1, stored from row k
// down) and the numbers beta_k, and R.
type Householder struct {
	M, N int
	V    [][]float64 // V[k] has length m - k
	Beta []float64
	R    *mat.Dense // n by n upper triangular
}

// HouseholderQR factors the m by n matrix A, m >= n, by n reflections.
func HouseholderQR(A *mat.Dense) *Householder {
	m, n := A.Rows, A.Cols
	W := A.Copy()
	h := &Householder{M: m, N: n, V: make([][]float64, n), Beta: make([]float64, n)}
	// region householder-qr
	for k := 0; k < n; k++ {
		x := make([]float64, m-k)
		for i := k; i < m; i++ {
			x[i-k] = W.At(i, k)
		}
		v, beta, alpha := House(x)
		h.V[k], h.Beta[k] = v, beta
		W.Set(k, k, alpha)
		for i := k + 1; i < m; i++ {
			W.Set(i, k, 0)
		}
		for j := k + 1; j < n; j++ { // apply I - beta v vᵀ to column j without forming it
			s := 0.0
			for i := k; i < m; i++ {
				s += v[i-k] * W.At(i, j)
			}
			s *= beta
			for i := k; i < m; i++ {
				W.Set(i, j, W.At(i, j)-s*v[i-k])
			}
		}
	}
	// endregion
	h.R = mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := i; j < n; j++ {
			h.R.Set(i, j, W.At(i, j))
		}
	}
	return h
}

// applyRefl applies I - beta v vᵀ, with v acting on rows k.., to the vector y in place.
func applyRefl(v []float64, beta float64, k int, y []float64) {
	s := 0.0
	for i := range v {
		s += v[i] * y[k+i]
	}
	s *= beta
	for i := range v {
		y[k+i] -= s * v[i]
	}
}

// QTVec returns Qᵀ b = H_n ... H_1 b.
func (h *Householder) QTVec(b []float64) []float64 {
	y := append([]float64(nil), b...)
	for k := 0; k < h.N; k++ {
		applyRefl(h.V[k], h.Beta[k], k, y)
	}
	return y
}

// QVec returns Q y = H_1 ... H_n y for a vector y of length m.
func (h *Householder) QVec(y []float64) []float64 {
	x := append([]float64(nil), y...)
	for k := h.N - 1; k >= 0; k-- {
		applyRefl(h.V[k], h.Beta[k], k, x)
	}
	return x
}

// Q returns the first n columns of Q = H_1 ... H_n, accumulated backward.
func (h *Householder) Q() *mat.Dense {
	Q := mat.New(h.M, h.N)
	for j := 0; j < h.N; j++ {
		e := make([]float64, h.M)
		e[j] = 1
		q := h.QVec(e)
		for i := 0; i < h.M; i++ {
			Q.Set(i, j, q[i])
		}
	}
	return Q
}

// WY returns the compact WY form of Q = H_1 ... H_n: the m by n unit lower trapezoidal Y with the vectors v_k in
// its columns and the n by n upper triangular T with Q = I - Y T Yᵀ.
func (h *Householder) WY() (Y, T *mat.Dense) {
	m, n := h.M, h.N
	Y = mat.New(m, n)
	for k := 0; k < n; k++ {
		for i, v := range h.V[k] {
			Y.Set(k+i, k, v)
		}
	}
	T = mat.New(n, n)
	// region compact-wy
	for k := 0; k < n; k++ {
		// T_k = [T_{k-1}, -beta_k T_{k-1} Y_{k-1}ᵀ v_k; 0, beta_k]
		z := make([]float64, k) // Y_{k-1}ᵀ v_k
		for j := 0; j < k; j++ {
			s := 0.0
			for i := k; i < m; i++ {
				s += Y.At(i, j) * Y.At(i, k)
			}
			z[j] = s
		}
		for i := 0; i < k; i++ {
			s := 0.0
			for j := i; j < k; j++ {
				s += T.At(i, j) * z[j]
			}
			T.Set(i, k, -h.Beta[k]*s)
		}
		T.Set(k, k, h.Beta[k])
	}
	// endregion
	return Y, T
}

// Givens returns c, s and r with [c s; -s c] (a, b)ᵀ = (r, 0)ᵀ. It never squares a or b, so it overflows only
// when r itself overflows.
func Givens(a, b float64) (c, s, r float64) {
	// region givens
	switch {
	case b == 0:
		c, s, r = 1, 0, a
	case math.Abs(b) > math.Abs(a):
		t := a / b // |t| < 1
		u := math.Copysign(math.Sqrt(1+t*t), b)
		s = 1 / u
		c = t / u
		r = b * u
	default:
		t := b / a // |t| <= 1
		u := math.Copysign(math.Sqrt(1+t*t), a)
		c = 1 / u
		s = t / u
		r = a * u
	}
	// endregion
	return c, s, r
}

// HessenbergQR factors an upper Hessenberg matrix H = QR by n - 1 rotations, in O(n^2) flops. It returns R and the
// rotations (c_k, s_k), where rotation k acts on rows k and k + 1.
func HessenbergQR(H *mat.Dense) (R *mat.Dense, cs, sn []float64) {
	n := H.Rows
	R = H.Copy()
	cs, sn = make([]float64, n-1), make([]float64, n-1)
	for k := 0; k < n-1; k++ {
		c, s, r := Givens(R.At(k, k), R.At(k+1, k))
		cs[k], sn[k] = c, s
		R.Set(k, k, r)
		R.Set(k+1, k, 0)
		for j := k + 1; j < n; j++ {
			x, y := R.At(k, j), R.At(k+1, j)
			R.Set(k, j, c*x+s*y)
			R.Set(k+1, j, -s*x+c*y)
		}
	}
	return R, cs, sn
}

// CGS is classical Gram-Schmidt: column j is made orthogonal to q_1, ..., q_{j-1} with the coefficients computed
// from the original column.
func CGS(A *mat.Dense) (Q, R *mat.Dense) {
	m, n := A.Rows, A.Cols
	Q, R = mat.New(m, n), mat.New(n, n)
	// region cgs
	for j := 0; j < n; j++ {
		a := col(A, j)
		w := append([]float64(nil), a...)
		for i := 0; i < j; i++ {
			r := mat.Dot(col(Q, i), a) // the original column
			R.Set(i, j, r)
			axpy(-r, col(Q, i), w)
		}
		setUnit(Q, R, j, w)
	}
	// endregion
	return Q, R
}

// MGS is modified Gram-Schmidt: each coefficient is computed from the column as updated so far.
func MGS(A *mat.Dense) (Q, R *mat.Dense) {
	m, n := A.Rows, A.Cols
	Q, R = mat.New(m, n), mat.New(n, n)
	// region mgs
	for j := 0; j < n; j++ {
		w := col(A, j)
		for i := 0; i < j; i++ {
			r := mat.Dot(col(Q, i), w) // the updated column
			R.Set(i, j, r)
			axpy(-r, col(Q, i), w)
		}
		setUnit(Q, R, j, w)
	}
	// endregion
	return Q, R
}

// CGS2 is classical Gram-Schmidt run twice on each column, and the two sets of coefficients are added.
func CGS2(A *mat.Dense) (Q, R *mat.Dense) {
	m, n := A.Rows, A.Cols
	Q, R = mat.New(m, n), mat.New(n, n)
	for j := 0; j < n; j++ {
		w := col(A, j)
		for pass := 0; pass < 2; pass++ {
			v := append([]float64(nil), w...)
			for i := 0; i < j; i++ {
				r := mat.Dot(col(Q, i), v)
				R.Set(i, j, R.At(i, j)+r)
				axpy(-r, col(Q, i), w)
			}
		}
		setUnit(Q, R, j, w)
	}
	return Q, R
}

func col(A *mat.Dense, j int) []float64 {
	c := make([]float64, A.Rows)
	for i := range c {
		c[i] = A.At(i, j)
	}
	return c
}

func axpy(a float64, x, y []float64) {
	for i := range y {
		y[i] += a * x[i]
	}
}

func setUnit(Q, R *mat.Dense, j int, w []float64) {
	r := mat.Norm2(w)
	R.Set(j, j, r)
	for i := range w {
		Q.Set(i, j, w[i]/r)
	}
}

// ColumnPivoting is QR with the column pivoting of Businger and Golub: at step k the column of largest norm in
// rows k to m - 1 is moved to position k. It returns R and the column order p, with A[:, p] = QR.
func ColumnPivoting(A *mat.Dense) (R *mat.Dense, p []int) {
	m, n := A.Rows, A.Cols
	W := A.Copy()
	p = make([]int, n)
	for j := range p {
		p[j] = j
	}
	// region column-pivoting
	for k := 0; k < n; k++ {
		best, bj := -1.0, k
		for j := k; j < n; j++ {
			s := 0.0
			for i := k; i < m; i++ {
				s += W.At(i, j) * W.At(i, j)
			}
			if s > best {
				best, bj = s, j
			}
		}
		if bj != k {
			for i := 0; i < m; i++ {
				a, b := W.At(i, k), W.At(i, bj)
				W.Set(i, k, b)
				W.Set(i, bj, a)
			}
			p[k], p[bj] = p[bj], p[k]
		}
		x := make([]float64, m-k)
		for i := k; i < m; i++ {
			x[i-k] = W.At(i, k)
		}
		v, beta, alpha := House(x)
		W.Set(k, k, alpha)
		for i := k + 1; i < m; i++ {
			W.Set(i, k, 0)
		}
		for j := k + 1; j < n; j++ {
			y := col(W, j)
			applyRefl(v, beta, k, y)
			for i := k; i < m; i++ {
				W.Set(i, j, y[i])
			}
		}
	}
	// endregion
	R = mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := i; j < n; j++ {
			R.Set(i, j, W.At(i, j))
		}
	}
	return R, p
}

// Kahan returns the Kahan matrix of order n: diag(1, s, ..., s^{n-1}) times the unit upper triangular matrix with
// -c above the diagonal, where s = sin theta and c = cos theta. All its columns have norm 1. To break the ties in
// column pivoting toward the natural order, pert * 2^{-52} * (n - i) is added to the diagonal entry i, as in the
// Kahan matrix of Higham's test collection.
func Kahan(n int, theta, pert float64) *mat.Dense {
	s, c := math.Sin(theta), math.Cos(theta)
	K := mat.New(n, n)
	d := 1.0
	for i := 0; i < n; i++ {
		K.Set(i, i, d+pert*0x1p-52*float64(n-i))
		for j := i + 1; j < n; j++ {
			K.Set(i, j, -c*d)
		}
		d *= s
	}
	return K
}

// backSolve solves R x = y with R upper triangular, using its first n rows and columns.
func backSolve(R *mat.Dense, y []float64) []float64 {
	n := R.Cols
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := y[i]
		for j := i + 1; j < n; j++ {
			s -= R.At(i, j) * x[j]
		}
		x[i] = s / R.At(i, i)
	}
	return x
}

// LSQR solves min ||Ax - b||_2 by Householder QR: Rx = the first n entries of Qᵀ b.
func LSQR(A *mat.Dense, b []float64) []float64 {
	h := HouseholderQR(A)
	return backSolve(h.R, h.QTVec(b))
}

// LSNormal solves min ||Ax - b||_2 by the normal equations AᵀA x = Aᵀb and Cholesky.
func LSNormal(A *mat.Dense, b []float64) ([]float64, error) {
	C := mat.Mul(A.T(), A)
	n := C.Rows
	L := mat.New(n, n)
	for j := 0; j < n; j++ {
		s := C.At(j, j)
		for k := 0; k < j; k++ {
			s -= L.At(j, k) * L.At(j, k)
		}
		if s <= 0 {
			return nil, ErrNotPositive
		}
		L.Set(j, j, math.Sqrt(s))
		for i := j + 1; i < n; i++ {
			t := C.At(i, j)
			for k := 0; k < j; k++ {
				t -= L.At(i, k) * L.At(j, k)
			}
			L.Set(i, j, t/L.At(j, j))
		}
	}
	y := A.MulTVec(b)
	for i := 0; i < n; i++ {
		for k := 0; k < i; k++ {
			y[i] -= L.At(i, k) * y[k]
		}
		y[i] /= L.At(i, i)
	}
	return backSolve(L.T(), y), nil
}

// Augmented returns the matrix of order m + n with the blocks alpha I, A, Aᵀ and 0.
func Augmented(A *mat.Dense, alpha float64) *mat.Dense {
	m, n := A.Rows, A.Cols
	K := mat.New(m+n, m+n)
	for i := 0; i < m; i++ {
		K.Set(i, i, alpha)
		for j := 0; j < n; j++ {
			K.Set(i, m+j, A.At(i, j))
			K.Set(m+j, i, A.At(i, j))
		}
	}
	return K
}

// LSAugmented solves min ||Ax - b||_2 from the augmented system [alpha I, A; Aᵀ, 0] (r/alpha, x) = (b, 0) by LU
// with partial pivoting. It returns x and the residual r = b - Ax.
func LSAugmented(A *mat.Dense, b []float64, alpha float64) (x, r []float64, err error) {
	m := A.Rows
	f, err := mat.Factor(Augmented(A, alpha))
	if err != nil {
		return nil, nil, err
	}
	rhs := make([]float64, m+A.Cols)
	copy(rhs, b)
	z := f.Solve(rhs)
	r = z[:m]
	for i := range r {
		r[i] *= alpha
	}
	return z[m:], r, nil
}

// Orthogonal returns a random m by n matrix with orthonormal columns: the Q of Householder QR of a Gaussian
// matrix.
func Orthogonal(m, n int, rng *rand.Rand) *mat.Dense {
	G := mat.New(m, n)
	for i := range G.Data {
		G.Data[i] = rng.NormFloat64()
	}
	return HouseholderQR(G).Q()
}

// WithCond returns U diag(s) Vᵀ, an m by n matrix with the singular values s_i = kappa^{-(i-1)/(n-1)}, from 1 down to
// 1/kappa evenly on a log scale, and random U and V with orthonormal columns.
func WithCond(m, n int, kappa float64, rng *rand.Rand) *mat.Dense {
	A, _ := WithCondPerp(m, n, kappa, rng)
	return A
}

// WithCondPerp returns the matrix of WithCond and an m by m - n matrix whose columns are orthonormal and orthogonal
// to the range of A. Both come from one random orthogonal matrix of order m, so the second one does not depend on
// a QR factorization of A.
func WithCondPerp(m, n int, kappa float64, rng *rand.Rand) (A, Perp *mat.Dense) {
	U, V := Orthogonal(m, m, rng), Orthogonal(n, n, rng)
	U1, Perp := mat.New(m, n), mat.New(m, m-n)
	for i := 0; i < m; i++ {
		copy(U1.Row(i), U.Row(i)[:n])
		copy(Perp.Row(i), U.Row(i)[n:])
	}
	s := make([]float64, n)
	for i := range s {
		s[i] = math.Pow(kappa, -float64(i)/float64(n-1))
	}
	return mat.Mul(mat.Mul(U1, mat.Diag(s)), V.T()), Perp
}

// OrthLoss returns ||I - QᵀQ||_2, computed as the largest absolute eigenvalue of the symmetric matrix I - QᵀQ by
// the cyclic Jacobi method.
func OrthLoss(Q *mat.Dense) float64 {
	E := mat.Sub(mat.Identity(Q.Cols), mat.Mul(Q.T(), Q))
	ev := SymEig(E)
	big := 0.0
	for _, v := range ev {
		big = math.Max(big, math.Abs(v))
	}
	return big
}

// SymEig returns the eigenvalues of a symmetric matrix by the cyclic Jacobi method.
func SymEig(S *mat.Dense) []float64 {
	A := S.Copy()
	n := A.Rows
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				off += A.At(i, j) * A.At(i, j)
			}
		}
		if off == 0 || math.Sqrt(off) < 1e-300 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				apq := A.At(p, q)
				if apq == 0 {
					continue
				}
				tau := (A.At(q, q) - A.At(p, p)) / (2 * apq)
				t := math.Copysign(1, tau) / (math.Abs(tau) + math.Sqrt(1+tau*tau))
				c := 1 / math.Sqrt(1+t*t)
				s := t * c
				for k := 0; k < n; k++ { // A <- A J
					akp, akq := A.At(k, p), A.At(k, q)
					A.Set(k, p, c*akp-s*akq)
					A.Set(k, q, s*akp+c*akq)
				}
				for k := 0; k < n; k++ { // A <- Jᵀ A
					apk, aqk := A.At(p, k), A.At(q, k)
					A.Set(p, k, c*apk-s*aqk)
					A.Set(q, k, s*apk+c*aqk)
				}
			}
		}
	}
	ev := make([]float64, n)
	for i := range ev {
		ev[i] = A.At(i, i)
	}
	return ev
}
