// Package hqr has the programs of Chapter 7 of C3: the reduction to Hessenberg form by Householder reflections,
// the Francis double shift QR algorithm with deflation and exceptional shifts, the eigenvectors from the real Schur
// form, balancing, the roots of a polynomial from its companion matrix, the implicit symmetric QR algorithm with
// the Wilkinson shift, and Cuppen's divide and conquer method with the secular equation.
package hqr

import (
	"errors"
	"math"
	"math/cmplx"
	"sort"
)

// Eps is the machine epsilon 2^-52 of float64.
const Eps = 0x1p-52

// ErrNoConvergence is returned when the QR algorithm needs more than 30 n iterations.
var ErrNoConvergence = errors.New("hqr: no convergence")

func zeros(n int) [][]float64 {
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, n)
	}
	return A
}

func identity(n int) [][]float64 {
	I := zeros(n)
	for i := range I {
		I[i][i] = 1
	}
	return I
}

func clone(A [][]float64) [][]float64 {
	B := make([][]float64, len(A))
	for i := range A {
		B[i] = append([]float64(nil), A[i]...)
	}
	return B
}

// house returns v with v[0] = 1 and beta such that (I - beta v vᵀ) x is a multiple of e_1.
func house(x []float64) ([]float64, float64) {
	v := append([]float64(nil), x...)
	sigma := 0.0
	for _, t := range x[1:] {
		sigma += t * t
	}
	v[0] = 1
	if sigma == 0 {
		return v, 0
	}
	mu := math.Sqrt(x[0]*x[0] + sigma)
	var v0 float64
	if x[0] <= 0 {
		v0 = x[0] - mu
	} else {
		v0 = -sigma / (x[0] + mu)
	}
	beta := 2 * v0 * v0 / (sigma + v0*v0)
	for i := 1; i < len(v); i++ {
		v[i] = x[i] / v0
	}
	return v, beta
}

// left applies I - beta v vᵀ to rows r, r+1, ... of A, in the columns c0 to c1.
func left(A [][]float64, v []float64, beta float64, r, c0, c1 int) {
	for j := c0; j <= c1; j++ {
		s := 0.0
		for i, vi := range v {
			s += vi * A[r+i][j]
		}
		s *= beta
		for i, vi := range v {
			A[r+i][j] -= s * vi
		}
	}
}

// right applies I - beta v vᵀ to columns c, c+1, ... of A, in the rows r0 to r1.
func right(A [][]float64, v []float64, beta float64, c, r0, r1 int) {
	for i := r0; i <= r1; i++ {
		s := 0.0
		for j, vj := range v {
			s += A[i][c+j] * vj
		}
		s *= beta
		for j, vj := range v {
			A[i][c+j] -= s * vj
		}
	}
}

// Hessenberg reduces A to upper Hessenberg form H = Qᵀ A Q by n - 2 Householder reflections (alg:qra-hessenberg).
// Q = P_1 ⋯ P_{n-2} is accumulated backward, from P_{n-2} to P_1, so each reflection touches only the trailing
// block. A is not changed.
func Hessenberg(A [][]float64) (H, Q [][]float64) {
	n := len(A)
	H = clone(A)
	vs := make([][]float64, n)
	betas := make([]float64, n)
	for k := 0; k+2 < n; k++ {
		x := make([]float64, n-k-1)
		for i := range x {
			x[i] = H[k+1+i][k]
		}
		v, beta := house(x)
		vs[k], betas[k] = v, beta
		if beta == 0 {
			continue
		}
		left(H, v, beta, k+1, k, n-1)
		right(H, v, beta, k+1, 0, n-1)
		for i := k + 2; i < n; i++ {
			H[i][k] = 0
		}
	}
	Q = identity(n)
	for k := n - 3; k >= 0; k-- {
		if betas[k] != 0 {
			left(Q, vs[k], betas[k], k+1, k+1, n-1)
		}
	}
	return H, Q
}

// Balance returns D A D^-1 for a diagonal D of powers of 2 that makes each row and column of the off-diagonal
// part close in 1-norm (Parlett and Reinsch), and the diagonal of D. A is not changed.
func Balance(A [][]float64) ([][]float64, []float64) {
	n := len(A)
	B, d := clone(A), make([]float64, n)
	for i := range d {
		d[i] = 1
	}
	for done := false; !done; {
		done = true
		for i := 0; i < n; i++ {
			c, r := 0.0, 0.0
			for j := 0; j < n; j++ {
				if j != i {
					c += math.Abs(B[j][i])
					r += math.Abs(B[i][j])
				}
			}
			if c == 0 || r == 0 {
				continue
			}
			f, s := 1.0, c+r
			for c < r/2 {
				c, r, f = 2*c, r/2, 2*f
			}
			for c >= 2*r {
				c, r, f = c/2, 2*r, f/2
			}
			if c+r < 0.95*s {
				done = false
				d[i] *= f
				for j := 0; j < n; j++ {
					B[i][j] /= f
					B[j][i] *= f
				}
			}
		}
	}
	return B, d
}

// Result holds the output of Francis: the real Schur form T, the orthogonal Z with Zᵀ H Z = T, the eigenvalues
// wr + i wi in the order of the diagonal of T, the number of double shift steps, and for each step the size of
// the last subdiagonal entry of the active window after it.
type Result struct {
	T, Z    [][]float64
	Wr, Wi  []float64
	Steps   int
	Subdiag []float64
}

// Francis computes the real Schur form of the upper Hessenberg matrix H by the Francis double shift QR algorithm
// (alg:qra-francis). An entry h_{k+1,k} is set to zero when it is at most Eps (|h_kk| + |h_{k+1,k+1}|). The 10th
// and 20th steps on a window use exceptional shifts. Z0, if not nil, is multiplied by the transformations, so
// Z0 = Q from Hessenberg gives the Schur vectors of A. H and Z0 are not changed.
func Francis(H, Z0 [][]float64) (*Result, error) {
	n := len(H)
	T := clone(H)
	Z := identity(n)
	if Z0 != nil {
		Z = clone(Z0)
	}
	res := &Result{T: T, Z: Z, Wr: make([]float64, n), Wi: make([]float64, n)}
	hi, its, total := n-1, 0, 0
	for hi >= 0 {
		l := hi
		for ; l > 0; l-- {
			s := math.Abs(T[l-1][l-1]) + math.Abs(T[l][l])
			if math.Abs(T[l][l-1]) <= Eps*s {
				T[l][l-1] = 0
				break
			}
		}
		if l == hi {
			res.Wr[hi] = T[hi][hi]
			hi, its = hi-1, 0
			continue
		}
		if l == hi-1 {
			block(res, hi)
			hi, its = hi-2, 0
			continue
		}
		if total > 30*n {
			return res, ErrNoConvergence
		}
		its++
		total++
		var s, t float64
		if its == 10 || its == 20 {
			w := math.Abs(T[hi][hi-1]) + math.Abs(T[hi-1][hi-2])
			h := T[hi][hi] + 0.75*w
			s, t = 2*h, h*h+0.4375*w*w
		} else {
			s = T[hi-1][hi-1] + T[hi][hi]
			t = T[hi-1][hi-1]*T[hi][hi] - T[hi-1][hi]*T[hi][hi-1]
		}
		Step(T, Z, l, hi, s, t)
		res.Subdiag = append(res.Subdiag, math.Abs(T[hi][hi-1]))
	}
	res.Steps = total
	return res, nil
}

// Step does one Francis double shift step on the window l..hi of the full matrix T, with the shifts the roots of
// x² - s x + t, and multiplies Z by the reflections (def:qra-francis-step). The first column of
// (H - σ₁I)(H - σ₂I) has the three entries x, y, z; the reflections then chase the bulge down.
func Step(T, Z [][]float64, l, hi int, s, t float64) {
	n := len(T)
	x := T[l][l]*T[l][l] + T[l][l+1]*T[l+1][l] - s*T[l][l] + t
	y := T[l+1][l] * (T[l][l] + T[l+1][l+1] - s)
	z := T[l+1][l] * T[l+2][l+1]
	for k := l; k <= hi-2; k++ {
		v, beta := house([]float64{x, y, z})
		q := max(l, k-1)
		left(T, v, beta, k, q, n-1)
		right(T, v, beta, k, 0, min(k+3, hi))
		right(Z, v, beta, k, 0, n-1)
		if k > l {
			T[k+1][k-1], T[k+2][k-1] = 0, 0
		}
		x, y = T[k+1][k], T[k+2][k]
		if k < hi-2 {
			z = T[k+3][k]
		}
	}
	v, beta := house([]float64{x, y})
	left(T, v, beta, hi-1, hi-2, n-1)
	right(T, v, beta, hi-1, 0, hi)
	right(Z, v, beta, hi-1, 0, n-1)
	T[hi][hi-2] = 0
}

// block finishes a 2 by 2 block in rows hi-1 and hi: real eigenvalues are split by a rotation that makes the block
// upper triangular, complex ones stay in the block.
func block(res *Result, hi int) {
	T, Z := res.T, res.Z
	n := len(T)
	a, b, c, d := T[hi-1][hi-1], T[hi-1][hi], T[hi][hi-1], T[hi][hi]
	p := (a - d) / 2
	disc := p*p + b*c
	if disc < 0 {
		re, im := (a+d)/2, math.Sqrt(-disc)
		res.Wr[hi-1], res.Wr[hi] = re, re
		res.Wi[hi-1], res.Wi[hi] = im, -im
		return
	}
	z := p + math.Copysign(math.Sqrt(disc), p)
	r := math.Hypot(z, c)
	if r == 0 {
		res.Wr[hi-1], res.Wr[hi] = a, d
		return
	}
	cs, sn := z/r, c/r
	for j := hi - 1; j < n; j++ {
		u, w := T[hi-1][j], T[hi][j]
		T[hi-1][j], T[hi][j] = cs*u+sn*w, cs*w-sn*u
	}
	for i := 0; i <= hi; i++ {
		u, w := T[i][hi-1], T[i][hi]
		T[i][hi-1], T[i][hi] = cs*u+sn*w, cs*w-sn*u
	}
	for i := 0; i < n; i++ {
		u, w := Z[i][hi-1], Z[i][hi]
		Z[i][hi-1], Z[i][hi] = cs*u+sn*w, cs*w-sn*u
	}
	T[hi][hi-1] = 0
	res.Wr[hi-1], res.Wr[hi] = T[hi-1][hi-1], T[hi][hi]
}

// Eig returns the eigenvalues of A by balancing, Hessenberg reduction and the Francis algorithm.
func Eig(A [][]float64) ([]complex128, error) {
	B, _ := Balance(A)
	H, _ := Hessenberg(B)
	res, err := Francis(H, nil)
	if err != nil {
		return nil, err
	}
	w := make([]complex128, len(A))
	for i := range w {
		w[i] = complex(res.Wr[i], res.Wi[i])
	}
	return w, nil
}

// Vectors returns unit eigenvectors x_k = Z y_k of A = Z T Zᵀ, one for each eigenvalue of the real Schur form T
// (alg:qra-schur-vectors). y_k solves (T - λ_k I) y = 0 by back substitution with 1 by 1 and 2 by 2 diagonal
// blocks; in the block of λ_k with rows (a, b) and (c, d) it is (b, λ_k - a).
func Vectors(res *Result) [][]complex128 {
	T, Z := res.T, res.Z
	n := len(T)
	norm := 0.0
	for i := range T {
		for _, t := range T[i] {
			norm = math.Max(norm, math.Abs(t))
		}
	}
	small := Eps * math.Max(norm, 1)
	X := make([][]complex128, n)
	for k := 0; k < n; k++ {
		lam := complex(res.Wr[k], res.Wi[k])
		y := make([]complex128, n)
		top := k
		switch {
		case k > 0 && T[k][k-1] != 0:
			top = k - 1
			y[k-1], y[k] = complex(T[k-1][k], 0), lam-complex(T[k-1][k-1], 0)
		case k+1 < n && T[k+1][k] != 0:
			y[k], y[k+1] = complex(T[k][k+1], 0), lam-complex(T[k][k], 0)
			top = k
		default:
			y[k] = 1
		}
		hiRow := k
		if k+1 < n && T[k+1][k] != 0 {
			hiRow = k + 1
		}
		for i := top - 1; i >= 0; i-- {
			if i > 0 && T[i][i-1] != 0 {
				r1, r2 := complex(0, 0), complex(0, 0)
				for j := i + 1; j <= hiRow; j++ {
					r1 += complex(T[i-1][j], 0) * y[j]
					r2 += complex(T[i][j], 0) * y[j]
				}
				a11, a12 := complex(T[i-1][i-1], 0)-lam, complex(T[i-1][i], 0)
				a21, a22 := complex(T[i][i-1], 0), complex(T[i][i], 0)-lam
				det := a11*a22 - a12*a21
				if cmplx.Abs(det) < small {
					det = complex(small, 0)
				}
				y[i-1] = (-r1*a22 + r2*a12) / det
				y[i] = (-r2*a11 + r1*a21) / det
				i--
				continue
			}
			r := complex(0, 0)
			for j := i + 1; j <= hiRow; j++ {
				r += complex(T[i][j], 0) * y[j]
			}
			p := complex(T[i][i], 0) - lam
			if cmplx.Abs(p) < small {
				p = complex(small, 0)
			}
			y[i] = -r / p
		}
		x := make([]complex128, n)
		s := 0.0
		for i := 0; i < n; i++ {
			for j := 0; j <= hiRow; j++ {
				x[i] += complex(Z[i][j], 0) * y[j]
			}
			s += real(x[i] * cmplx.Conj(x[i]))
		}
		s = math.Sqrt(s)
		for i := range x {
			x[i] /= complex(s, 0)
		}
		X[k] = x
	}
	return X
}

// Companion returns the companion matrix of x^n + c[n-1] x^{n-1} + ... + c[0]: ones below the diagonal and
// -c in the last column.
func Companion(c []float64) [][]float64 {
	n := len(c)
	C := zeros(n)
	for i := 0; i < n; i++ {
		if i > 0 {
			C[i][i-1] = 1
		}
		C[i][n-1] = -c[i]
	}
	return C
}

// Roots returns the roots of x^n + c[n-1] x^{n-1} + ... + c[0] as the eigenvalues of the balanced companion
// matrix, sorted by real part.
func Roots(c []float64) ([]complex128, error) {
	B, _ := Balance(Companion(c))
	res, err := Francis(B, nil)
	if err != nil {
		return nil, err
	}
	w := make([]complex128, len(c))
	for i := range w {
		w[i] = complex(res.Wr[i], res.Wi[i])
	}
	sort.Slice(w, func(i, j int) bool { return real(w[i]) < real(w[j]) })
	return w, nil
}
