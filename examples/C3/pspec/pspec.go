// Package pspec has the programs of Chapter 6 of C3: the condition number of an eigenvalue from its left and
// right eigenvectors, the complex Schur form, the smallest singular value of zI - T by inverse iteration with
// triangular solves, the pseudospectra on a grid, and the boundary of the field of values by rotation. It also
// builds the Jordan block and the Grcar matrix of the chapter.
package pspec

import (
	"errors"
	"math"
	"math/cmplx"
)

// Eps is the machine epsilon 2^-52 of float64.
const Eps = 0x1p-52

// ErrNoConvergence is returned when the QR algorithm needs more than 100 n steps.
var ErrNoConvergence = errors.New("pspec: no convergence")

// Jordan returns the Jordan block of order n with the eigenvalue lam.
func Jordan(n int, lam float64) [][]float64 {
	A := zeros(n)
	for i := 0; i < n; i++ {
		A[i][i] = lam
		if i+1 < n {
			A[i][i+1] = 1
		}
	}
	return A
}

// Grcar returns the Grcar matrix of order n: -1 below the diagonal, 1 on the diagonal and on the three diagonals
// above it.
func Grcar(n int) [][]float64 {
	A := zeros(n)
	for i := 0; i < n; i++ {
		if i > 0 {
			A[i][i-1] = -1
		}
		for j := i; j < n && j <= i+3; j++ {
			A[i][j] = 1
		}
	}
	return A
}

// Lcg returns n numbers from the generator of examples/C3/krylov: s <- (1103515245 s + 12345) mod 2^31, each
// number s/2^31 - 0.5.
func Lcg(n int, seed uint64) []float64 {
	out := make([]float64, n)
	s := seed
	for i := range out {
		s = (1103515245*s + 12345) % (1 << 31)
		out[i] = float64(s)/(1<<31) - 0.5
	}
	return out
}

func zeros(n int) [][]float64 {
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, n)
	}
	return A
}

func czeros(n int) [][]complex128 {
	A := make([][]complex128, n)
	for i := range A {
		A[i] = make([]complex128, n)
	}
	return A
}

// Complex returns a copy of the real matrix A with complex entries.
func Complex(A [][]float64) [][]complex128 {
	C := czeros(len(A))
	for i := range A {
		for j := range A[i] {
			C[i][j] = complex(A[i][j], 0)
		}
	}
	return C
}

func cnorm(x []complex128) float64 {
	s := 0.0
	for _, v := range x {
		s = math.Hypot(s, cmplx.Abs(v))
	}
	return s
}

func cdot(x, y []complex128) complex128 { // x^H y
	var s complex128
	for i := range x {
		s += cmplx.Conj(x[i]) * y[i]
	}
	return s
}

func cscale(a complex128, x []complex128) {
	for i := range x {
		x[i] *= a
	}
}

// start returns a fixed unit start vector with entries of varied size and phase.
func start(n int) []complex128 {
	r := Lcg(2*n, 7)
	x := make([]complex128, n)
	for i := range x {
		x[i] = complex(1+r[2*i], r[2*i+1])
	}
	cscale(complex(1/cnorm(x), 0), x)
	return x
}

// hessenberg reduces the complex matrix A in place to upper Hessenberg form Q^H A Q by Householder reflections.
func hessenberg(A [][]complex128) {
	n := len(A)
	for k := 0; k+2 < n; k++ {
		v := make([]complex128, n)
		alpha := 0.0
		for i := k + 1; i < n; i++ {
			v[i] = A[i][k]
			alpha = math.Hypot(alpha, cmplx.Abs(v[i]))
		}
		if alpha == 0 {
			continue
		}
		phase := complex(1, 0)
		if a := cmplx.Abs(v[k+1]); a > 0 {
			phase = v[k+1] / complex(a, 0)
		}
		v[k+1] += phase * complex(alpha, 0) // v = x + e^{i arg x_1} ||x|| e_1 avoids cancellation
		cscale(complex(1/cnorm(v), 0), v)
		for j := 0; j < n; j++ { // A <- (I - 2 v v^H) A
			var s complex128
			for i := k + 1; i < n; i++ {
				s += cmplx.Conj(v[i]) * A[i][j]
			}
			for i := k + 1; i < n; i++ {
				A[i][j] -= 2 * v[i] * s
			}
		}
		for i := 0; i < n; i++ { // A <- A (I - 2 v v^H)
			var s complex128
			for j := k + 1; j < n; j++ {
				s += A[i][j] * v[j]
			}
			for j := k + 1; j < n; j++ {
				A[i][j] -= 2 * s * cmplx.Conj(v[j])
			}
		}
		for i := k + 2; i < n; i++ {
			A[i][k] = 0
		}
	}
}

// wilkinson returns the eigenvalue of the 2 by 2 matrix (a, b; c, d) closer to d.
func wilkinson(a, b, c, d complex128) complex128 {
	m := (a + d) / 2
	r := cmplx.Sqrt((a-d)*(a-d)/4 + b*c)
	if cmplx.Abs(m-r-d) < cmplx.Abs(m+r-d) {
		return m - r
	}
	return m + r
}

// Schur returns an upper triangular T = Q^H A Q with Q unitary, the complex Schur form of A. It reduces A to
// Hessenberg form and runs the shifted QR algorithm with the Wilkinson shift, deflating at the bottom, and applies
// each rotation to the whole of T. The matrix is not balanced: balancing is a similarity that is not unitary, and
// it would change the pseudospectra.
func Schur(A [][]float64) ([][]complex128, error) {
	T := Complex(A)
	hessenberg(T)
	N := len(T)
	n, steps, since := N, 0, 0
	for n > 1 {
		if steps > 100*N {
			return T, ErrNoConvergence
		}
		if cmplx.Abs(T[n-1][n-2]) <= Eps*(cmplx.Abs(T[n-1][n-1])+cmplx.Abs(T[n-2][n-2])) {
			T[n-1][n-2] = 0
			n, since = n-1, 0
			continue
		}
		s := wilkinson(T[n-2][n-2], T[n-2][n-1], T[n-1][n-2], T[n-1][n-1])
		if since > 0 && since%10 == 0 { // an exceptional shift breaks a rare cycle
			s = T[n-1][n-1] + complex(0.75*cmplx.Abs(T[n-1][n-2]), 0.5*cmplx.Abs(T[n-1][n-2]))
		}
		qrStep(T, n, s)
		steps, since = steps+1, since+1
	}
	return T, nil
}

// qrStep carries out one shifted QR step on the leading n by n block of the Hessenberg matrix T. The rotations
// act on whole rows of T, so that T stays unitarily similar to the matrix it came from.
func qrStep(T [][]complex128, n int, s complex128) {
	N := len(T)
	c := make([]complex128, n)
	sn := make([]complex128, n)
	for i := 0; i < n; i++ {
		T[i][i] -= s
	}
	for k := 0; k < n-1; k++ {
		x, y := T[k][k], T[k+1][k]
		r := math.Hypot(cmplx.Abs(x), cmplx.Abs(y))
		c[k], sn[k] = 1, 0
		if r > 0 {
			c[k], sn[k] = x/complex(r, 0), y/complex(r, 0)
		}
		for j := k; j < N; j++ {
			a, b := T[k][j], T[k+1][j]
			T[k][j] = cmplx.Conj(c[k])*a + cmplx.Conj(sn[k])*b
			T[k+1][j] = -sn[k]*a + c[k]*b
		}
	}
	for k := 0; k < n-1; k++ {
		top := min(k+2, n)
		for i := 0; i < top; i++ {
			a, b := T[i][k], T[i][k+1]
			T[i][k] = a*c[k] + b*sn[k]
			T[i][k+1] = -a*cmplx.Conj(sn[k]) + b*cmplx.Conj(c[k])
		}
	}
	for i := 0; i < n; i++ {
		T[i][i] += s
	}
}

// SigmaMin returns the smallest singular value of zI - T for an upper triangular T, by inverse iteration on
// (zI - T)^H (zI - T). Each step solves one lower and one upper triangular system, in O(n^2) operations. It
// stops when the estimate changes by less than 10^-10 of itself, or after 100 steps.
func SigmaMin(T [][]complex128, z complex128) float64 {
	n := len(T)
	for i := 0; i < n; i++ {
		if z == T[i][i] {
			return 0
		}
	}
	v := start(n)
	est := 0.0
	for it := 0; it < 100; it++ {
		w := make([]complex128, n) // solve (zI - T)^H w = v, a lower triangular system
		for i := 0; i < n; i++ {
			s := v[i]
			for k := 0; k < i; k++ {
				s += cmplx.Conj(T[k][i]) * w[k]
			}
			w[i] = s / cmplx.Conj(z-T[i][i])
		}
		u := make([]complex128, n) // solve (zI - T) u = w, an upper triangular system
		for i := n - 1; i >= 0; i-- {
			s := w[i]
			for k := i + 1; k < n; k++ {
				s += T[i][k] * u[k]
			}
			u[i] = s / (z - T[i][i])
		}
		nu := cnorm(u)
		if math.IsInf(nu, 0) {
			return 0
		}
		cscale(complex(1/nu, 0), u)
		v = u
		if math.Abs(nu-est) <= 1e-10*nu {
			est = nu
			break
		}
		est = nu
	}
	return 1 / math.Sqrt(est)
}

// Grid returns the smallest singular value of zI - A at the points z = xs[j] + i ys[i], as out[i][j]. It
// computes the Schur form once, in O(n^3) operations, and then spends O(n^2) operations per step at each point.
func Grid(A [][]float64, xs, ys []float64) ([][]float64, error) {
	// region pseudospectra-grid
	T, err := Schur(A)
	if err != nil {
		return nil, err
	}
	out := make([][]float64, len(ys))
	for i, y := range ys {
		out[i] = make([]float64, len(xs))
		for j, x := range xs {
			out[i][j] = SigmaMin(T, complex(x, y))
		}
	}
	// endregion
	return out, nil
}

// jacobi returns the eigenvalues and the orthonormal eigenvectors (the columns of V) of the real symmetric
// matrix S by the cyclic Jacobi method.
func jacobi(S [][]float64) ([]float64, [][]float64) {
	n := len(S)
	A := zeros(n)
	V := zeros(n)
	for i := range S {
		copy(A[i], S[i])
		V[i][i] = 1
	}
	for sweep := 0; sweep < 50; sweep++ {
		off, tot := 0.0, 0.0
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				if i != j {
					off += A[i][j] * A[i][j]
				}
				tot += A[i][j] * A[i][j]
			}
		}
		if off <= Eps*Eps*tot {
			break
		}
		for p := 0; p < n-1; p++ {
			for q := p + 1; q < n; q++ {
				if A[p][q] == 0 {
					continue
				}
				theta := (A[q][q] - A[p][p]) / (2 * A[p][q])
				t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < n; k++ {
					akp, akq := A[k][p], A[k][q]
					A[k][p], A[k][q] = c*akp-s*akq, s*akp+c*akq
				}
				for k := 0; k < n; k++ {
					apk, aqk := A[p][k], A[q][k]
					A[p][k], A[q][k] = c*apk-s*aqk, s*apk+c*aqk
				}
				for k := 0; k < n; k++ {
					vkp, vkq := V[k][p], V[k][q]
					V[k][p], V[k][q] = c*vkp-s*vkq, s*vkp+c*vkq
				}
			}
		}
	}
	lam := make([]float64, n)
	for i := range lam {
		lam[i] = A[i][i]
	}
	return lam, V
}

// FieldBoundary returns m points on the boundary of the field of values of A, running counterclockwise. For
// theta = -2 pi k / m it takes a unit eigenvector x of the largest eigenvalue of the Hermitian part
// H = (e^{i theta} A + e^{-i theta} A^H)/2 and returns x^H A x. The Hermitian H = P + iQ is handled through the
// real symmetric matrix (P, -Q; Q, P) of order 2n, which has the same eigenvalues, each twice.
func FieldBoundary(A [][]complex128, m int) []complex128 {
	n := len(A)
	out := make([]complex128, m)
	for k := 0; k < m; k++ {
		// region field-boundary
		e := cmplx.Exp(complex(0, -2*math.Pi*float64(k)/float64(m)))
		S := zeros(2 * n)
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				h := (e*A[i][j] + cmplx.Conj(e*A[j][i])) / 2
				S[i][j], S[n+i][n+j] = real(h), real(h)
				S[i][n+j], S[n+i][j] = -imag(h), imag(h)
			}
		}
		lam, V := jacobi(S)
		top := 0
		for i := range lam {
			if lam[i] > lam[top] {
				top = i
			}
		}
		x := make([]complex128, n)
		for i := 0; i < n; i++ {
			x[i] = complex(V[i][top], V[n+i][top])
		}
		cscale(complex(1/cnorm(x), 0), x)
		Ax := make([]complex128, n)
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				Ax[i] += A[i][j] * x[j]
			}
		}
		out[k] = cdot(x, Ax)
		// endregion
	}
	return out
}

// lu factors the complex matrix M in place with partial pivoting and returns the row order. A zero pivot is
// replaced by eps times the norm, so that inverse iteration can use the computed eigenvalue as its shift.
func lu(M [][]complex128, norm float64) []int {
	n := len(M)
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	for k := 0; k < n; k++ {
		piv := k
		for i := k + 1; i < n; i++ {
			if cmplx.Abs(M[i][k]) > cmplx.Abs(M[piv][k]) {
				piv = i
			}
		}
		M[k], M[piv] = M[piv], M[k]
		p[k], p[piv] = p[piv], p[k]
		if cmplx.Abs(M[k][k]) < Eps*norm {
			M[k][k] = complex(Eps*norm, 0)
		}
		for i := k + 1; i < n; i++ {
			M[i][k] /= M[k][k]
			for j := k + 1; j < n; j++ {
				M[i][j] -= M[i][k] * M[k][j]
			}
		}
	}
	return p
}

func luSolve(M [][]complex128, p []int, b []complex128) []complex128 {
	n := len(M)
	x := make([]complex128, n)
	for i := 0; i < n; i++ {
		s := b[p[i]]
		for k := 0; k < i; k++ {
			s -= M[i][k] * x[k]
		}
		x[i] = s
	}
	for i := n - 1; i >= 0; i-- {
		s := x[i]
		for k := i + 1; k < n; k++ {
			s -= M[i][k] * x[k]
		}
		x[i] = s / M[i][i]
	}
	return x
}

// inverseIteration returns a unit vector from three steps of inverse iteration with M = A - mu I.
func inverseIteration(M [][]complex128, norm float64) []complex128 {
	p := lu(M, norm)
	x := start(len(M))
	for it := 0; it < 3; it++ {
		x = luSolve(M, p, x)
		cscale(complex(1/cnorm(x), 0), x)
	}
	return x
}

// EigenCondition returns the condition number kappa = ||x|| ||y|| / |y^H x| of a simple eigenvalue mu of A,
// with the unit right eigenvector x and the unit left eigenvector y, both found by inverse iteration with the
// shift mu, from A - mu I and from its conjugate transpose.
func EigenCondition(A [][]float64, mu complex128) (kappa float64, x, y []complex128) {
	// region eigencondition
	n := len(A)
	norm := 0.0
	M, H := czeros(n), czeros(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			norm = math.Hypot(norm, A[i][j])
			M[i][j] = complex(A[i][j], 0)
			H[j][i] = complex(A[i][j], 0)
		}
		M[i][i] -= mu
		H[i][i] -= cmplx.Conj(mu)
	}
	x = inverseIteration(M, norm)
	y = inverseIteration(H, norm)
	kappa = 1 / cmplx.Abs(cdot(y, x))
	// endregion
	return kappa, x, y
}
