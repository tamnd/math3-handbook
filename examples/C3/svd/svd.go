// Package svd has the programs of Chapter 5 of C3: the Golub-Kahan bidiagonalization, the Golub-Reinsch algorithm
// with the shifted implicit QR step and the zero-shift step of Demmel and Kahan, the filter factors of the truncated
// SVD and of Tikhonov regularization with the L-curve, total least squares, and the randomized SVD. It also builds
// the blurring matrix and the test problem of the chapter.
package svd

import (
	"errors"
	"math"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C3/qr"
)

// Eps is the machine epsilon 2^-52 of float64.
const Eps = 0x1p-52

// ErrNoConvergence is returned when the Golub-Reinsch algorithm needs more than 30 n steps.
var ErrNoConvergence = errors.New("svd: no convergence")

// ErrNoTLS is returned when the total least squares problem has no solution or no unique one.
var ErrNoTLS = errors.New("svd: no unique total least squares solution")

// Bidiagonalize reduces an m by n matrix A with m >= n to upper bidiagonal form by Householder reflections from the
// left and from the right. It returns U (m by n, orthonormal columns), the diagonal d and the superdiagonal e of B,
// and V (n by n, orthogonal), with A = U B Vᵀ.
func Bidiagonalize(A *mat.Dense) (U *mat.Dense, d, e []float64, V *mat.Dense) {
	m, n := A.Rows, A.Cols
	if m < n {
		panic("svd: Bidiagonalize needs m >= n")
	}
	W := A.Copy()
	d = make([]float64, n)
	e = make([]float64, max(n-1, 0))
	left := make([][]float64, n)
	lbeta := make([]float64, n)
	V = mat.Identity(n)
	for k := 0; k < n; k++ {
		// The reflection from the left makes column k zero below the diagonal.
		x := make([]float64, m-k)
		for i := k; i < m; i++ {
			x[i-k] = W.At(i, k)
		}
		v, beta, alpha := qr.House(x)
		left[k], lbeta[k] = v, beta
		for j := k + 1; j < n; j++ {
			s := 0.0
			for i := k; i < m; i++ {
				s += v[i-k] * W.At(i, j)
			}
			s *= beta
			for i := k; i < m; i++ {
				W.Set(i, j, W.At(i, j)-s*v[i-k])
			}
		}
		if beta == 0 {
			alpha = x[0]
		}
		d[k] = alpha
		if k >= n-1 {
			continue
		}
		if k == n-2 {
			e[k] = W.At(k, k+1)
			continue
		}
		// The reflection from the right makes row k zero beyond the superdiagonal.
		y := append([]float64(nil), W.Row(k)[k+1:]...)
		w, gamma, delta := qr.House(y)
		if gamma == 0 {
			delta = y[0]
		}
		for i := k + 1; i < m; i++ {
			applyRight(W.Row(i)[k+1:], w, gamma)
		}
		for i := 0; i < n; i++ {
			applyRight(V.Row(i)[k+1:], w, gamma)
		}
		e[k] = delta
	}
	// U = H_1 ... H_n applied to the first n columns of the identity, from the last reflection to the first.
	U = mat.New(m, n)
	for j := 0; j < n; j++ {
		U.Set(j, j, 1)
	}
	for k := n - 1; k >= 0; k-- {
		v, beta := left[k], lbeta[k]
		for j := k; j < n; j++ {
			s := 0.0
			for i := k; i < m; i++ {
				s += v[i-k] * U.At(i, j)
			}
			s *= beta
			for i := k; i < m; i++ {
				U.Set(i, j, U.At(i, j)-s*v[i-k])
			}
		}
	}
	return U, d, e, V
}

// applyRight sets the row r to r (I - beta w wᵀ).
func applyRight(r, w []float64, beta float64) {
	s := 0.0
	for j := range w {
		s += r[j] * w[j]
	}
	s *= beta
	for j := range w {
		r[j] -= s * w[j]
	}
}

// rotCols sets the columns j and k of X to c x_j + s x_k and -s x_j + c x_k. X may be nil.
func rotCols(X *mat.Dense, j, k int, c, s float64) {
	if X == nil {
		return
	}
	for i := 0; i < X.Rows; i++ {
		xj, xk := X.At(i, j), X.At(i, k)
		X.Set(i, j, c*xj+s*xk)
		X.Set(i, k, -s*xj+c*xk)
	}
}

// Shift returns the eigenvalue of the trailing 2 by 2 block of BᵀB, for the block lo..hi of B, that is closer to
// the last diagonal entry of BᵀB.
func Shift(d, e []float64, lo, hi int) float64 {
	a := d[hi-1] * d[hi-1]
	if hi-1 > lo {
		a += e[hi-2] * e[hi-2]
	}
	b := d[hi-1] * e[hi-1]
	c := d[hi]*d[hi] + e[hi-1]*e[hi-1]
	delta := (a - c) / 2
	if delta == 0 {
		return c - math.Abs(b)
	}
	return c - b*b/(delta+math.Copysign(math.Hypot(delta, b), delta))
}

// Step does one implicit QR step with the shift mu on the block lo..hi of the bidiagonal matrix with diagonal d and
// superdiagonal e. The first rotation from the right is chosen from the first column of BᵀB - mu I; the others chase
// the bulge down. The rotations from the left update U and those from the right update V; U and V may be nil.
func Step(d, e []float64, lo, hi int, mu float64, U, V *mat.Dense) {
	y := d[lo]*d[lo] - mu
	z := d[lo] * e[lo]
	for k := lo; k < hi; k++ {
		// From the right, on the columns k and k+1: zero the entry z in row k-1, or start the step.
		c, s, r := qr.Givens(y, z)
		if k > lo {
			e[k-1] = r
		}
		dk, ek := c*d[k]+s*e[k], -s*d[k]+c*e[k]
		bulge := s * d[k+1]
		d[k+1] *= c
		rotCols(V, k, k+1, c, s)
		// From the left, on the rows k and k+1: zero the bulge in position (k+1, k).
		c, s, r = qr.Givens(dk, bulge)
		d[k] = r
		e[k] = c*ek + s*d[k+1]
		d[k+1] = -s*ek + c*d[k+1]
		if k+1 < hi {
			y, z = e[k], s*e[k+1]
			e[k+1] *= c
		}
		rotCols(U, k, k+1, c, s)
	}
}

// ZeroShiftStep does one QR step with the shift 0 on the block lo..hi, in the form of Demmel and Kahan: every new
// entry is computed by products, quotients and square roots of sums of squares, with no subtraction.
func ZeroShiftStep(d, e []float64, lo, hi int, U, V *mat.Dense) {
	cs, oldcs, oldsn := 1.0, 1.0, 0.0
	for i := lo; i < hi; i++ {
		var sn, r float64
		cs, sn, r = qr.Givens(d[i]*cs, e[i])
		rotCols(V, i, i+1, cs, sn)
		if i > lo {
			e[i-1] = oldsn * r
		}
		oldcs, oldsn, d[i] = qr.Givens(oldcs*r, d[i+1]*sn)
		rotCols(U, i, i+1, oldcs, oldsn)
	}
	h := d[hi] * cs
	d[hi] = h * oldcs
	e[hi-1] = h * oldsn
}

// Trace records the run of GolubReinsch: Last[s] is |e| at the end of the active block after step s, Block[s] is
// the end of that block, and Zero[s] tells whether step s used the zero shift.
type Trace struct {
	Last  []float64
	Block []int
	Zero  []bool
}

// GolubReinsch computes the singular values of the bidiagonal matrix with diagonal d and superdiagonal e, which it
// overwrites, and updates the columns of U and V (which may be nil) with the rotations. On return d holds the
// singular values, not yet sorted and possibly negative.
func GolubReinsch(d, e []float64, U, V *mat.Dense) (*Trace, error) {
	n := len(d)
	tr := &Trace{}
	norm := 0.0
	for i := range d {
		norm = math.Max(norm, math.Abs(d[i]))
		if i < n-1 {
			norm = math.Max(norm, math.Abs(e[i]))
		}
	}
	for steps := 0; ; {
		for i := 0; i < n-1; i++ { // deflation
			if math.Abs(e[i]) <= Eps*(math.Abs(d[i])+math.Abs(d[i+1])) {
				e[i] = 0
			}
		}
		hi := n - 1
		for hi > 0 && e[hi-1] == 0 {
			hi--
		}
		if hi == 0 {
			return tr, nil
		}
		lo := hi - 1
		for lo > 0 && e[lo-1] != 0 {
			lo--
		}
		if steps >= 30*n {
			return tr, ErrNoConvergence
		}
		if zeroDiagonal(d, e, lo, hi, norm, U, V) {
			continue
		}
		mu := Shift(d, e, lo, hi)
		zero := mu <= Eps*d[lo]*d[lo]
		if zero {
			ZeroShiftStep(d, e, lo, hi, U, V)
		} else {
			Step(d, e, lo, hi, mu, U, V)
		}
		steps++
		tr.Last = append(tr.Last, math.Abs(e[hi-1]))
		tr.Block = append(tr.Block, hi)
		tr.Zero = append(tr.Zero, zero)
	}
}

// zeroDiagonal looks for a negligible diagonal entry in the block lo..hi. If it finds one, it sets the entry to 0,
// moves the superdiagonal entry of its row (or, for the last entry, of its column) out by rotations so that the
// block splits, and returns true.
func zeroDiagonal(d, e []float64, lo, hi int, norm float64, U, V *mat.Dense) bool {
	for i := lo; i <= hi; i++ {
		if math.Abs(d[i]) > Eps*norm {
			continue
		}
		d[i] = 0
		if i < hi { // rotations from the left on the rows j and i carry e[i] to the right and out
			f := e[i]
			e[i] = 0
			for j := i + 1; j <= hi && f != 0; j++ {
				c, s, r := qr.Givens(d[j], f)
				d[j] = r
				rotCols(U, j, i, c, s)
				if j < hi {
					f, e[j] = -s*e[j], c*e[j]
				}
			}
			return true
		}
		// i == hi: rotations from the right on the columns j and hi carry e[hi-1] up and out
		f := e[hi-1]
		e[hi-1] = 0
		for j := hi - 1; j >= lo && f != 0; j-- {
			c, s, r := qr.Givens(d[j], f)
			d[j] = r
			rotCols(V, j, hi, c, s)
			if j > lo {
				f, e[j-1] = -s*e[j-1], c*e[j-1]
			}
		}
		return true
	}
	return false
}

// SVD computes A = U Σ Vᵀ by bidiagonalization and the Golub-Reinsch algorithm. U is m by p and V is n by p with
// p = min(m, n), and sigma is sorted in decreasing order.
func SVD(A *mat.Dense) (U *mat.Dense, sigma []float64, V *mat.Dense, tr *Trace, err error) {
	if A.Rows < A.Cols {
		V, sigma, U, tr, err = SVD(A.T())
		return U, sigma, V, tr, err
	}
	U, d, e, V := Bidiagonalize(A)
	tr, err = GolubReinsch(d, e, U, V)
	if err != nil {
		return nil, nil, nil, tr, err
	}
	for j := range d { // make the values positive
		if d[j] < 0 {
			d[j] = -d[j]
			for i := 0; i < V.Rows; i++ {
				V.Set(i, j, -V.At(i, j))
			}
		}
	}
	for j := range d { // sort by selection, moving the columns of U and V
		k := j
		for l := j + 1; l < len(d); l++ {
			if d[l] > d[k] {
				k = l
			}
		}
		if k != j {
			d[j], d[k] = d[k], d[j]
			swapCols(U, j, k)
			swapCols(V, j, k)
		}
	}
	return U, d, V, tr, nil
}

func swapCols(X *mat.Dense, j, k int) {
	for i := 0; i < X.Rows; i++ {
		a, b := X.At(i, j), X.At(i, k)
		X.Set(i, j, b)
		X.Set(i, k, a)
	}
}

// Values returns the singular values of A in decreasing order.
func Values(A *mat.Dense) ([]float64, error) {
	_, s, _, _, err := SVD(A)
	return s, err
}

// Blur returns the blurring matrix of order n with entries exp(-(i-j)^2 / (2 s^2)) / (s sqrt(2 pi)).
func Blur(n int, s float64) *mat.Dense {
	A := mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			t := float64(i - j)
			A.Set(i, j, math.Exp(-t*t/(2*s*s))/(s*math.Sqrt(2*math.Pi)))
		}
	}
	return A
}

// Signal returns the signal of the deblurring problem at the points t = (i + 1/2)/n: a box on (0.2, 0.45) and a
// bump of height 0.8 at 0.7.
func Signal(n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		t := (float64(i) + 0.5) / float64(n)
		if t > 0.2 && t < 0.45 {
			x[i] = 1
		}
		x[i] += 0.8 * math.Exp(-((t-0.7)/0.08)*((t-0.7)/0.08))
	}
	return x
}

// LCG returns n numbers s/2^31 - 1/2 from the linear congruential generator s <- (1103515245 s + 12345) mod 2^31.
func LCG(n int, seed uint64) []float64 {
	out := make([]float64, n)
	s := seed
	for i := range out {
		s = (1103515245*s + 12345) % (1 << 31)
		out[i] = float64(s)/(1<<31) - 0.5
	}
	return out
}

// Problem returns the blurring matrix of order 64 with s = 3, the signal x, and b = A x + e, where e has the
// entries of LCG(64, 7) scaled to the norm 10^-3 ||A x||.
func Problem() (A *mat.Dense, x, b []float64) {
	A = Blur(64, 3)
	x = Signal(64)
	b = A.MulVec(x)
	e := LCG(64, 7)
	scale := 1e-3 * mat.Norm2(b) / mat.Norm2(e)
	for i := range b {
		b[i] += scale * e[i]
	}
	return A, x, b
}

// TSVDFilter returns the filter factors of the truncated SVD of rank k: 1 for the first k values, 0 after.
func TSVDFilter(sigma []float64, k int) []float64 {
	phi := make([]float64, len(sigma))
	for i := 0; i < k && i < len(phi); i++ {
		phi[i] = 1
	}
	return phi
}

// TikhonovFilter returns the filter factors sigma^2 / (sigma^2 + lambda^2).
func TikhonovFilter(sigma []float64, lambda float64) []float64 {
	phi := make([]float64, len(sigma))
	for i, s := range sigma {
		phi[i] = s * s / (s*s + lambda*lambda)
	}
	return phi
}

// Filtered returns x = sum phi_i (u_iᵀ b / sigma_i) v_i.
func Filtered(U *mat.Dense, sigma []float64, V *mat.Dense, b, phi []float64) []float64 {
	c := U.MulTVec(b)
	x := make([]float64, V.Rows)
	for j, s := range sigma {
		if phi[j] == 0 {
			continue
		}
		f := phi[j] * c[j] / s
		for i := range x {
			x[i] += f * V.At(i, j)
		}
	}
	return x
}

// LCurve returns the residual norms ||A x - b|| and the solution norms ||x|| of the Tikhonov solutions for the
// given values of lambda, from the coefficients u_iᵀ b. The part of b outside the range of U adds to each residual.
func LCurve(U *mat.Dense, sigma []float64, b, lambdas []float64) (res, sol []float64) {
	c := U.MulTVec(b)
	out := mat.Norm2(b)*mat.Norm2(b) - mat.Dot(c, c)
	for _, l := range lambdas {
		phi := TikhonovFilter(sigma, l)
		r, x := math.Max(out, 0), 0.0
		for i, s := range sigma {
			r += (1 - phi[i]) * (1 - phi[i]) * c[i] * c[i]
			if s > 0 { // phi_i = 0 when sigma_i = 0
				x += phi[i] * phi[i] * c[i] * c[i] / (s * s)
			}
		}
		res = append(res, math.Sqrt(r))
		sol = append(sol, math.Sqrt(x))
	}
	return res, sol
}

// Corner returns the index of the point of largest curvature of the curve (log res, log sol), with lambdas spaced
// evenly in log lambda. The derivatives are differences: central inside, one-sided at the two ends.
func Corner(lambdas, res, sol []float64) int {
	n := len(lambdas)
	t, p, q := make([]float64, n), make([]float64, n), make([]float64, n)
	for i := range t {
		t[i], p[i], q[i] = math.Log(lambdas[i]), math.Log(res[i]), math.Log(sol[i])
	}
	p1, q1 := gradient(p, t), gradient(q, t)
	p2, q2 := gradient(p1, t), gradient(q1, t)
	best, kmax := 0, math.Inf(-1)
	for i := range t {
		k := (p1[i]*q2[i] - p2[i]*q1[i]) / math.Pow(p1[i]*p1[i]+q1[i]*q1[i], 1.5)
		if k > kmax {
			best, kmax = i, k
		}
	}
	return best
}

func gradient(f, t []float64) []float64 {
	n := len(f)
	g := make([]float64, n)
	for i := 1; i < n-1; i++ {
		g[i] = (f[i+1] - f[i-1]) / (t[i+1] - t[i-1])
	}
	g[0] = (f[1] - f[0]) / (t[1] - t[0])
	g[n-1] = (f[n-1] - f[n-2]) / (t[n-1] - t[n-2])
	return g
}

// TLS solves the total least squares problem min ||[dA, db]||_F with (A + dA) x = b + db, from the last right
// singular vector of [A, b]. It returns x and sigma_{n+1}([A, b]), the norm of the smallest correction. It returns
// ErrNoTLS unless sigma_n(A) > sigma_{n+1}([A, b]).
func TLS(A *mat.Dense, b []float64) ([]float64, float64, error) {
	m, n := A.Rows, A.Cols
	C := mat.New(m, n+1)
	for i := 0; i < m; i++ {
		copy(C.Row(i), A.Row(i))
		C.Set(i, n, b[i])
	}
	_, sc, V, _, err := SVD(C)
	if err != nil {
		return nil, 0, err
	}
	sa, err := Values(A)
	if err != nil {
		return nil, 0, err
	}
	if len(sc) < n+1 || sa[n-1] <= sc[n] {
		return nil, 0, ErrNoTLS
	}
	x := make([]float64, n)
	for i := range x {
		x[i] = -V.At(i, n) / V.At(n, n)
	}
	return x, sc[n], nil
}

// Randomized returns an approximate SVD of rank k of A by the method of Halko, Martinsson and Tropp: sample the
// range with k + p random vectors and q power steps, then take the SVD of the small matrix Qᵀ A.
func Randomized(A *mat.Dense, k, p, q int, rng *rand.Rand) (U *mat.Dense, sigma []float64, V *mat.Dense, err error) {
	l := k + p
	omega := mat.New(A.Cols, l)
	for i := range omega.Data {
		omega.Data[i] = rng.NormFloat64()
	}
	Q := orth(mat.Mul(A, omega))
	At := A.T()
	for step := 0; step < q; step++ {
		Q = orth(mat.Mul(A, orth(mat.Mul(At, Q))))
	}
	B := mat.Mul(Q.T(), A) // l by n
	Ub, s, Vb, _, err := SVD(B)
	if err != nil {
		return nil, nil, nil, err
	}
	U = mat.Mul(Q, Ub)
	return keepCols(U, k), s[:k], keepCols(Vb, k), nil
}

// orth returns a matrix with orthonormal columns and the same column space, by Householder QR.
func orth(Y *mat.Dense) *mat.Dense {
	return qr.HouseholderQR(Y).Q()
}

func keepCols(X *mat.Dense, k int) *mat.Dense {
	Y := mat.New(X.Rows, k)
	for i := 0; i < X.Rows; i++ {
		copy(Y.Row(i), X.Row(i)[:k])
	}
	return Y
}
