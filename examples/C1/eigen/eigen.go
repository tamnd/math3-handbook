// Package eigen has the programs of Chapter 9 of C1: the power method, inverse iteration and the Rayleigh quotient
// iteration, the unshifted QR algorithm and simultaneous iteration, the QR algorithm on a Hessenberg matrix with the
// Wilkinson shift and deflation, Sturm counts and bisection for symmetric tridiagonal matrices, the cyclic Jacobi
// eigenvalue method, Gauss-Legendre rules by Golub-Welsch, and the roots of a polynomial as the eigenvalues of its
// companion matrix.
package eigen

import (
	"math"
	"math/cmplx"
	"sort"
)

// Copy returns a copy of a matrix.
func Copy(A [][]float64) [][]float64 {
	a := make([][]float64, len(A))
	for i := range A {
		a[i] = append([]float64(nil), A[i]...)
	}
	return a
}

// Identity returns the n by n identity matrix.
func Identity(n int) [][]float64 {
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		a[i][i] = 1
	}
	return a
}

// Mul returns the product AB.
func Mul(A, B [][]float64) [][]float64 {
	n, m, p := len(A), len(B), len(B[0])
	c := make([][]float64, n)
	for i := range c {
		c[i] = make([]float64, p)
		for k := 0; k < m; k++ {
			for j := 0; j < p; j++ {
				c[i][j] += A[i][k] * B[k][j]
			}
		}
	}
	return c
}

// Transpose returns the transpose of A.
func Transpose(A [][]float64) [][]float64 {
	t := make([][]float64, len(A[0]))
	for j := range t {
		t[j] = make([]float64, len(A))
		for i := range A {
			t[j][i] = A[i][j]
		}
	}
	return t
}

func mulVec(A [][]float64, x, y []float64) {
	for i := range A {
		s := 0.0
		for j, a := range A[i] {
			s += a * x[j]
		}
		y[i] = s
	}
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func norm(x []float64) float64 { return math.Sqrt(dot(x, x)) }

func unit(x []float64) []float64 {
	s := norm(x)
	y := make([]float64, len(x))
	for i := range x {
		y[i] = x[i] / s
	}
	return y
}

// Rayleigh returns the Rayleigh quotient x^T A x / x^T x.
func Rayleigh(A [][]float64, x []float64) float64 {
	y := make([]float64, len(x))
	mulVec(A, x, y)
	return dot(x, y) / dot(x, x)
}

// Power runs the power method for the given number of steps from x0. It returns the last unit vector x_k and the
// Rayleigh quotients of x_0, ..., x_{k-1}.
func Power(A [][]float64, x0 []float64, steps int) (x []float64, rq []float64) {
	x = unit(x0)
	y := make([]float64, len(x))
	for k := 0; k < steps; k++ {
		// region power
		mulVec(A, x, y)            // y = A x_k
		rq = append(rq, dot(x, y)) // the Rayleigh quotient of the unit vector x_k
		s := norm(y)
		for i := range x {
			x[i] = y[i] / s // x_{k+1} = A x_k / ||A x_k||
		}
		// endregion
	}
	return x, rq
}

// lu factors B = PLU in place by partial pivoting and returns the row order. A zero pivot is replaced by a tiny
// number, so that a solve with an exactly singular matrix still returns a large vector.
func lu(b [][]float64) []int {
	n := len(b)
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	scale := 0.0
	for i := range b {
		for _, v := range b[i] {
			scale = math.Max(scale, math.Abs(v))
		}
	}
	tiny := 1e-300 + scale*1e-17
	for k := 0; k < n; k++ {
		r := k
		for i := k + 1; i < n; i++ {
			if math.Abs(b[i][k]) > math.Abs(b[r][k]) {
				r = i
			}
		}
		b[k], b[r] = b[r], b[k]
		p[k], p[r] = p[r], p[k]
		if b[k][k] == 0 {
			b[k][k] = tiny
		}
		for i := k + 1; i < n; i++ {
			l := b[i][k] / b[k][k]
			b[i][k] = l
			for j := k + 1; j < n; j++ {
				b[i][j] -= l * b[k][j]
			}
		}
	}
	return p
}

func luSolve(b [][]float64, p []int, x []float64) []float64 {
	n := len(b)
	y := make([]float64, n)
	for i := 0; i < n; i++ {
		s := x[p[i]]
		for j := 0; j < i; j++ {
			s -= b[i][j] * y[j]
		}
		y[i] = s
	}
	for i := n - 1; i >= 0; i-- {
		s := y[i]
		for j := i + 1; j < n; j++ {
			s -= b[i][j] * y[j]
		}
		y[i] = s / b[i][i]
	}
	return y
}

func shifted(A [][]float64, sigma float64) [][]float64 {
	b := Copy(A)
	for i := range b {
		b[i][i] -= sigma
	}
	return b
}

// Inverse runs inverse iteration with the fixed shift sigma for the given number of steps from x0. The matrix
// A - sigma I is factored once. It returns the last unit vector and the Rayleigh quotients of x_1, ..., x_k.
func Inverse(A [][]float64, sigma float64, x0 []float64, steps int) (x []float64, rq []float64) {
	b := shifted(A, sigma)
	p := lu(b)
	x = unit(x0)
	for k := 0; k < steps; k++ {
		// region inverse
		y := luSolve(b, p, x) // solve (A - sigma I) y = x_k
		x = unit(y)           // x_{k+1} = y / ||y||
		rq = append(rq, Rayleigh(A, x))
		// endregion
	}
	return x, rq
}

// RQI runs the Rayleigh quotient iteration for the given number of steps from x0. It returns the last unit vector
// and the shifts sigma_0, sigma_1, ..., one for each step and one for the last vector.
func RQI(A [][]float64, x0 []float64, steps int) (x []float64, sigma []float64) {
	x = unit(x0)
	for k := 0; k < steps; k++ {
		// region rqi
		s := Rayleigh(A, x) // the shift is the Rayleigh quotient of x_k
		sigma = append(sigma, s)
		b := shifted(A, s)
		p := lu(b)
		x = unit(luSolve(b, p, x)) // x_{k+1} solves (A - sigma_k I) y = x_k, scaled
		// endregion
	}
	return x, append(sigma, Rayleigh(A, x))
}

// QR computes A = QR by Householder reflections, with Q orthogonal and R upper triangular. A is square and is not
// changed.
func QR(A [][]float64) (Q, R [][]float64) {
	n := len(A)
	R = Copy(A)
	Q = Identity(n)
	v := make([]float64, n)
	for k := 0; k < n-1; k++ {
		s := 0.0
		for i := k; i < n; i++ {
			s += R[i][k] * R[i][k]
		}
		s = math.Sqrt(s)
		if s == 0 {
			continue
		}
		alpha := -s
		if R[k][k] < 0 {
			alpha = s
		}
		for i := range v {
			v[i] = 0
		}
		for i := k; i < n; i++ {
			v[i] = R[i][k]
		}
		v[k] -= alpha
		vv := dot(v, v)
		if vv == 0 {
			continue
		}
		for j := 0; j < n; j++ { // R <- (I - 2vv^T/v^Tv) R
			t := 0.0
			for i := k; i < n; i++ {
				t += v[i] * R[i][j]
			}
			t *= 2 / vv
			for i := k; i < n; i++ {
				R[i][j] -= t * v[i]
			}
		}
		for i := 0; i < n; i++ { // Q <- Q (I - 2vv^T/v^Tv)
			t := 0.0
			for j := k; j < n; j++ {
				t += Q[i][j] * v[j]
			}
			t *= 2 / vv
			for j := k; j < n; j++ {
				Q[i][j] -= t * v[j]
			}
		}
	}
	for i := 1; i < n; i++ {
		for j := 0; j < i; j++ {
			R[i][j] = 0
		}
	}
	return Q, R
}

// QRUnshifted runs the given number of steps of the unshifted QR algorithm. It returns A_k and the product
// Q_1 Q_2 ... Q_k of the orthogonal factors.
func QRUnshifted(A [][]float64, steps int) (Ak, Qbar [][]float64) {
	a := Copy(A)
	Qbar = Identity(len(A))
	for k := 0; k < steps; k++ {
		// region qr-unshifted
		q, r := QR(a)       // A_k = Q_{k+1} R_{k+1}
		a = Mul(r, q)       // A_{k+1} = R_{k+1} Q_{k+1} = Q_{k+1}^T A_k Q_{k+1}
		Qbar = Mul(Qbar, q) // the product Q_1 ... Q_{k+1}
		// endregion
	}
	return a, Qbar
}

// Simultaneous runs simultaneous iteration on the n columns of the identity: Z = A Q, then Q R = Z. It returns the
// last Q.
func Simultaneous(A [][]float64, steps int) [][]float64 {
	q := Identity(len(A))
	for k := 0; k < steps; k++ {
		q, _ = QR(Mul(A, q))
	}
	return q
}

// Hessenberg returns Q^T A Q in upper Hessenberg form, computed by n - 2 Householder reflections. For a symmetric
// A the result is tridiagonal.
func Hessenberg(A [][]float64) [][]float64 {
	n := len(A)
	h := Copy(A)
	for k := 0; k < n-2; k++ {
		s := 0.0
		for i := k + 1; i < n; i++ {
			s += h[i][k] * h[i][k]
		}
		s = math.Sqrt(s)
		if s == 0 {
			continue
		}
		alpha := -s
		if h[k+1][k] < 0 {
			alpha = s
		}
		v := make([]float64, n)
		for i := k + 1; i < n; i++ {
			v[i] = h[i][k]
		}
		v[k+1] -= alpha
		vv := dot(v, v)
		if vv == 0 {
			continue
		}
		for j := 0; j < n; j++ { // rows: P h
			t := 0.0
			for i := k + 1; i < n; i++ {
				t += v[i] * h[i][j]
			}
			t *= 2 / vv
			for i := k + 1; i < n; i++ {
				h[i][j] -= t * v[i]
			}
		}
		for i := 0; i < n; i++ { // columns: h P
			t := 0.0
			for j := k + 1; j < n; j++ {
				t += h[i][j] * v[j]
			}
			t *= 2 / vv
			for j := k + 1; j < n; j++ {
				h[i][j] -= t * v[j]
			}
		}
		for i := k + 2; i < n; i++ {
			h[i][k] = 0
		}
	}
	return h
}

// Wilkinson returns the Wilkinson shift of the trailing 2 by 2 block [[a, b], [c, d]]: its eigenvalue that is
// closer to d. A tie is broken towards the root with the plus sign.
func Wilkinson(a, b, c, d complex128) complex128 {
	m := (a + d) / 2
	r := cmplx.Sqrt((a-d)*(a-d)/4 + b*c)
	if cmplx.Abs(m-r-d) < cmplx.Abs(m+r-d) {
		return m - r
	}
	return m + r
}

// qrStep replaces the leading n by n block of the complex Hessenberg matrix h by RQ + sI, where h - sI = QR is
// computed with n - 1 plane rotations.
func qrStep(h [][]complex128, n int, s complex128) {
	c := make([]complex128, n)
	sn := make([]complex128, n)
	for i := 0; i < n; i++ {
		h[i][i] -= s
	}
	for k := 0; k < n-1; k++ { // rotate rows k, k+1 to make h[k+1][k] zero
		x, y := h[k][k], h[k+1][k]
		r := math.Hypot(cmplx.Abs(x), cmplx.Abs(y))
		c[k], sn[k] = 1, 0
		if r > 0 {
			c[k], sn[k] = x/complex(r, 0), y/complex(r, 0)
		}
		for j := k; j < n; j++ {
			a, b := h[k][j], h[k+1][j]
			h[k][j] = cmplx.Conj(c[k])*a + cmplx.Conj(sn[k])*b
			h[k+1][j] = -sn[k]*a + c[k]*b
		}
	}
	for k := 0; k < n-1; k++ { // R Q: rotate columns k, k+1
		top := k + 2
		if top > n {
			top = n
		}
		for i := 0; i < top; i++ {
			a, b := h[i][k], h[i][k+1]
			h[i][k] = a*c[k] + b*sn[k]
			h[i][k+1] = -a*cmplx.Conj(sn[k]) + b*cmplx.Conj(c[k])
		}
	}
	for i := 0; i < n; i++ {
		h[i][i] += s
	}
}

// Eig returns the eigenvalues of a real square matrix and the number of QR steps. It balances A, reduces it to
// Hessenberg form, and runs the shifted QR algorithm in complex arithmetic with the Wilkinson shift and deflation.
func Eig(A [][]float64) ([]complex128, int) {
	hr := Hessenberg(Balance(A))
	n := len(hr)
	h := make([][]complex128, n)
	for i := range h {
		h[i] = make([]complex128, n)
		for j := range h[i] {
			h[i][j] = complex(hr[i][j], 0)
		}
	}
	const eps = 0x1p-52
	var eig []complex128
	steps, since := 0, 0
	for n > 1 && steps < 100*len(h) {
		// region qr-shifted
		if cmplx.Abs(h[n-1][n-2]) <= eps*(cmplx.Abs(h[n-1][n-1])+cmplx.Abs(h[n-2][n-2])) {
			eig = append(eig, h[n-1][n-1]) // deflation: h_nn is an eigenvalue
			n, since = n-1, 0
			continue
		}
		s := Wilkinson(h[n-2][n-2], h[n-2][n-1], h[n-1][n-2], h[n-1][n-1])
		if since > 0 && since%10 == 0 { // an exceptional shift breaks a rare cycle
			s = h[n-1][n-1] + complex(0.75*cmplx.Abs(h[n-1][n-2]), 0.5*cmplx.Abs(h[n-1][n-2]))
		}
		qrStep(h, n, s) // the leading n by n block becomes RQ + sI
		steps, since = steps+1, since+1
		// endregion
	}
	for ; n > 0; n-- {
		eig = append(eig, h[n-1][n-1])
	}
	return eig, steps
}

// Balance returns D^{-1} A D for a diagonal D of powers of 2 that makes the norms of each row and column close.
// The eigenvalues do not change.
func Balance(A [][]float64) [][]float64 {
	a := Copy(A)
	n := len(a)
	for done := false; !done; {
		done = true
		for i := 0; i < n; i++ {
			c, r := 0.0, 0.0
			for j := 0; j < n; j++ {
				if j != i {
					c += math.Abs(a[j][i])
					r += math.Abs(a[i][j])
				}
			}
			if c == 0 || r == 0 {
				continue
			}
			s, f := c+r, 1.0
			for c < r/2 {
				f, c = f*2, c*4
			}
			for c > r*2 {
				f, c = f/2, c/4
			}
			if (c+r)/f < 0.95*s {
				done = false
				for j := 0; j < n; j++ {
					a[i][j] /= f
					a[j][i] *= f
				}
			}
		}
	}
	return a
}

// Companion returns the companion matrix of the monic polynomial x^n + c[n-1] x^{n-1} + ... + c[0]: ones below the
// diagonal and -c[0], ..., -c[n-1] in the last column.
func Companion(c []float64) [][]float64 {
	n := len(c)
	a := make([][]float64, n)
	// region companion
	for i := range a {
		a[i] = make([]float64, n)
		if i > 0 {
			a[i][i-1] = 1 // ones below the diagonal
		}
		a[i][n-1] = -c[i] // -c_0, ..., -c_{n-1} in the last column
	}
	// endregion
	return a
}

// Roots returns the roots of x^n + c[n-1] x^{n-1} + ... + c[0] as the eigenvalues of the companion matrix.
func Roots(c []float64) []complex128 {
	r, _ := Eig(Companion(c))
	return r
}

// SturmCount returns the number of eigenvalues less than x of the symmetric tridiagonal matrix with the diagonal a
// and the off-diagonal b. It counts the negative pivots d_i = p_i(x)/p_{i-1}(x) of T - xI.
func SturmCount(a, b []float64, x float64) int {
	count := 0
	d := 1.0
	for i := range a {
		e := 0.0
		if i > 0 {
			e = b[i-1] * b[i-1] / d
		}
		d = a[i] - x - e
		if d == 0 {
			d = -1e-300 // x is an eigenvalue of a leading block: move it a little to the right
		}
		if d < 0 {
			count++
		}
	}
	return count
}

// Bisect returns the k-th smallest eigenvalue, k = 1, ..., n, of the symmetric tridiagonal matrix with the
// diagonal a and the off-diagonal b, to the absolute accuracy tol.
func Bisect(a, b []float64, k int, tol float64) float64 {
	lo, hi := a[0], a[0]
	for i := range a { // a Gershgorin interval that holds all eigenvalues
		r := 0.0
		if i > 0 {
			r += math.Abs(b[i-1])
		}
		if i < len(b) {
			r += math.Abs(b[i])
		}
		lo, hi = math.Min(lo, a[i]-r), math.Max(hi, a[i]+r)
	}
	// region sturm-bisect
	for hi-lo > tol {
		mid := (lo + hi) / 2
		if mid <= lo || mid >= hi {
			break // the interval holds no more floating point numbers
		}
		if SturmCount(a, b, mid) >= k {
			hi = mid // at least k eigenvalues lie below mid
		} else {
			lo = mid
		}
	}
	// endregion
	return (lo + hi) / 2
}

// Off returns the Frobenius norm of the off-diagonal part of A.
func Off(A [][]float64) float64 {
	s := 0.0
	for i := range A {
		for j := range A[i] {
			if i != j {
				s += A[i][j] * A[i][j]
			}
		}
	}
	return math.Sqrt(s)
}

// JacobiEig runs cyclic Jacobi sweeps on the symmetric matrix A until Off(A_k) <= tol * ||A||_F, or for at most 50
// sweeps. It returns the eigenvalues (the diagonal of the last A_k), the matrix V whose columns are the eigenvectors,
// and Off after each sweep, starting with Off(A).
func JacobiEig(A [][]float64, tol float64) (lam []float64, V [][]float64, off []float64) {
	a := Copy(A)
	n := len(a)
	V = Identity(n)
	fro := 0.0
	for i := range a {
		for j := range a[i] {
			fro += a[i][j] * a[i][j]
		}
	}
	fro = math.Sqrt(fro)
	off = append(off, Off(a))
	for sweep := 0; sweep < 50 && off[len(off)-1] > tol*fro; sweep++ {
		// region jacobi-eig
		for p := 0; p < n-1; p++ {
			for q := p + 1; q < n; q++ {
				if a[p][q] == 0 {
					continue
				}
				theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
				t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1)) // the smaller root of t^2 + 2 theta t = 1
				if theta < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(t*t+1)
				rotate(a, V, p, q, c, t*c) // A <- J^T A J makes a_pq zero
			}
		}
		// endregion
		off = append(off, Off(a))
	}
	lam = make([]float64, n)
	for i := range lam {
		lam[i] = a[i][i]
	}
	return lam, V, off
}

// rotate replaces A by J^T A J and V by V J, where J is the identity except for J_pp = J_qq = c, J_pq = s and
// J_qp = -s.
func rotate(a, v [][]float64, p, q int, c, s float64) {
	for k := range a {
		x, y := a[k][p], a[k][q]
		a[k][p], a[k][q] = c*x-s*y, s*x+c*y
	}
	for k := range a {
		x, y := a[p][k], a[q][k]
		a[p][k], a[q][k] = c*x-s*y, s*x+c*y
	}
	for k := range v {
		x, y := v[k][p], v[k][q]
		v[k][p], v[k][q] = c*x-s*y, s*x+c*y
	}
	a[p][q], a[q][p] = 0, 0
}

// GaussLegendre returns the nodes, in increasing order, and the weights of the Gauss-Legendre rule with n nodes on
// [-1, 1], computed by Golub-Welsch from the eigenvalues and eigenvectors of the Jacobi matrix.
func GaussLegendre(n int) (x, w []float64) {
	J := make([][]float64, n)
	for i := range J {
		J[i] = make([]float64, n)
	}
	x, w = make([]float64, n), make([]float64, n)
	// region golub-welsch
	for k := 1; k < n; k++ {
		b := float64(k) / math.Sqrt(4*float64(k*k)-1) // sqrt(beta_k) for the Legendre polynomials
		J[k-1][k], J[k][k-1] = b, b
	}
	lam, V, _ := JacobiEig(J, 1e-15)
	for j := range lam {
		x[j] = lam[j]                // the nodes are the eigenvalues
		w[j] = 2 * V[0][j] * V[0][j] // the integral of the weight 1 over [-1, 1] is 2
	}
	// endregion
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(i, j int) bool { return x[idx[i]] < x[idx[j]] })
	xs, ws := make([]float64, n), make([]float64, n)
	for i, k := range idx {
		xs[i], ws[i] = x[k], w[k]
	}
	return xs, ws
}
