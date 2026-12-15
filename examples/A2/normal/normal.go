// Package normal diagonalizes normal matrices by unitary matrices. It finds
// the eigenvalues and eigenvectors of a Hermitian matrix by the cyclic Jacobi
// method, it diagonalizes a normal matrix T through its Hermitian parts
// A = (T + T^*)/2 and B = (T - T^*)/(2i), and it gives the positive square
// root of a positive matrix. It holds the listings of A2 Advanced Linear
// Algebra, Chapter 9 (Normal operators and the spectral theorem), Sections
// 9.5 and 9.6.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package normal

import (
	"errors"
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
)

var (
	// ErrNotSquare reports a matrix that is not square.
	ErrNotSquare = errors.New("normal: the matrix is not square")
	// ErrNotHermitian reports a matrix with A^* != A.
	ErrNotHermitian = errors.New("normal: the matrix is not Hermitian")
	// ErrNotNormal reports a matrix with T^*T != TT^*.
	ErrNotNormal = errors.New("normal: the matrix is not normal")
	// ErrNotPositive reports a Hermitian matrix with a negative eigenvalue.
	ErrNotPositive = errors.New("normal: the matrix is not positive")
	// ErrNoConvergence reports that the Jacobi sweeps did not converge.
	ErrNoConvergence = errors.New("normal: the Jacobi method did not converge")
)

// Mix is the number c of the matrix A + cB. Two different eigenvalues
// a + ib and a' + ib' of T give the same eigenvalue a + cb = a' + cb' of
// A + cB only when c = (a - a')/(b' - b), and c is irrational.
const Mix = 0.6180339887498949

const maxSweeps = 60

func square(a cmat.Matrix) bool {
	return len(a) == cmat.Cols(a)
}

func copyOf(a cmat.Matrix) cmat.Matrix {
	b := cmat.Zero(len(a), cmat.Cols(a))
	for i := range a {
		copy(b[i], a[i])
	}
	return b
}

func frobenius(a cmat.Matrix) float64 {
	return cmat.Dist(a, cmat.Zero(len(a), cmat.Cols(a)))
}

// off returns the Frobenius norm of the part of a off the diagonal.
func off(a cmat.Matrix) float64 {
	var s float64
	for i := range a {
		for j := range a[i] {
			if i != j {
				d := cmplx.Abs(a[i][j])
				s += d * d
			}
		}
	}
	return math.Sqrt(s)
}

// rotateCols replaces columns p and q of a by the columns of a times g,
// where g acts on these two columns only.
func rotateCols(a cmat.Matrix, p, q int, g [2][2]complex128) {
	for i := range a {
		x, y := a[i][p], a[i][q]
		a[i][p] = x*g[0][0] + y*g[1][0]
		a[i][q] = x*g[0][1] + y*g[1][1]
	}
}

// rotateRows replaces rows p and q of a by the rows of g^* times a.
func rotateRows(a cmat.Matrix, p, q int, g [2][2]complex128) {
	for j := range a[p] {
		x, y := a[p][j], a[q][j]
		a[p][j] = cmplx.Conj(g[0][0])*x + cmplx.Conj(g[1][0])*y
		a[q][j] = cmplx.Conj(g[0][1])*x + cmplx.Conj(g[1][1])*y
	}
}

// EigHermitian returns the eigenvalues of the Hermitian matrix h in
// increasing order and a unitary matrix v whose column k is a unit
// eigenvector for eigenvalue k. The sweeps stop when the part off the
// diagonal is at most tol times the Frobenius norm of h.
func EigHermitian(h cmat.Matrix, tol float64) ([]float64, cmat.Matrix, error) {
	if !square(h) {
		return nil, nil, ErrNotSquare
	}
	n := len(h)
	scale := frobenius(h)
	if !cmat.IsHermitian(h, tol*scale) {
		return nil, nil, ErrNotHermitian
	}
	a, v := copyOf(h), cmat.Identity(n)
	// region jacobi
	for sweep := 0; off(a) > tol*scale; sweep++ {
		if sweep == maxSweeps {
			return nil, nil, ErrNoConvergence
		}
		for p := 0; p < n-1; p++ {
			for q := p + 1; q < n; q++ {
				r := cmplx.Abs(a[p][q])
				if r == 0 {
					continue
				}
				phase := a[p][q] / complex(r, 0) // a_pq = r e^{i phi}
				theta := (real(a[q][q]) - real(a[p][p])) / (2 * r)
				t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				if theta < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				// g = diag(1, e^{-i phi}) times the real rotation
				g := [2][2]complex128{
					{complex(c, 0), complex(s, 0)},
					{complex(-s, 0) * cmplx.Conj(phase), complex(c, 0) * cmplx.Conj(phase)},
				}
				rotateCols(a, p, q, g) // a <- g^* a g
				rotateRows(a, p, q, g)
				rotateCols(v, p, q, g) // v <- v g
			}
		}
	}
	// endregion
	vals := make([]float64, n)
	for k := range vals {
		vals[k] = real(a[k][k])
	}
	// sort the eigenvalues, and the columns of v with them
	for i := 0; i < n; i++ {
		m := i
		for j := i + 1; j < n; j++ {
			if vals[j] < vals[m] {
				m = j
			}
		}
		vals[i], vals[m] = vals[m], vals[i]
		for r := range v {
			v[r][i], v[r][m] = v[r][m], v[r][i]
		}
	}
	return vals, v, nil
}

// IsNormal reports whether T^*T = TT^* to within tol times the square of the
// Frobenius norm of t.
func IsNormal(t cmat.Matrix, tol float64) bool {
	if !square(t) {
		return false
	}
	ts := cmat.ConjTranspose(t)
	left, _ := cmat.Mul(ts, t)
	right, _ := cmat.Mul(t, ts)
	f := frobenius(t)
	return cmat.Dist(left, right) <= tol*f*f
}

// Diagonalize returns the eigenvalues of the normal matrix t and a unitary
// matrix u with u^* t u diagonal: column k of u is a unit eigenvector for the
// eigenvalue k.
func Diagonalize(t cmat.Matrix, tol float64) ([]complex128, cmat.Matrix, error) {
	if !square(t) {
		return nil, nil, ErrNotSquare
	}
	if !IsNormal(t, tol) {
		return nil, nil, ErrNotNormal
	}
	n := len(t)
	// region diagonalize
	ts := cmat.ConjTranspose(t)
	h := cmat.Zero(n, n) // h = A + cB
	for j := 0; j < n; j++ {
		for k := 0; k < n; k++ {
			a := (t[j][k] + ts[j][k]) / 2  // the entry of A
			b := (t[j][k] - ts[j][k]) / 2i // the entry of B
			h[j][k] = a + Mix*b
		}
	}
	_, u, err := EigHermitian(h, tol)
	if err != nil {
		return nil, nil, err
	}
	tu, _ := cmat.Mul(t, u)
	lambda := make([]complex128, n)
	for k := range lambda {
		col := make([]complex128, n)
		for i := range col {
			col[i] = u[i][k]
		}
		tcol := make([]complex128, n)
		for i := range tcol {
			tcol[i] = tu[i][k]
		}
		lambda[k] = cmat.Inner(col, tcol) // <u_k, T u_k>
	}
	// endregion
	return lambda, u, nil
}

// Sqrt returns the positive square root of the positive matrix p.
func Sqrt(p cmat.Matrix, tol float64) (cmat.Matrix, error) {
	vals, v, err := EigHermitian(p, tol)
	if err != nil {
		return nil, err
	}
	n := len(p)
	scale := frobenius(p)
	// region sqrt
	r := cmat.Zero(n, n) // r = V diag(sqrt(lambda_k)) V^*
	for k, x := range vals {
		if x < -tol*scale {
			return nil, ErrNotPositive
		}
		s := complex(math.Sqrt(math.Max(x, 0)), 0)
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				r[i][j] += s * v[i][k] * cmplx.Conj(v[j][k])
			}
		}
	}
	// endregion
	return r, nil
}
