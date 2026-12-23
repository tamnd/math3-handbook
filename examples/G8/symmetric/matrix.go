package symmetric

import "math"

// Mat is a square matrix, given by its rows.
type Mat [][]float64

// Zero returns the n x n matrix 0.
func Zero(n int) Mat {
	A := make(Mat, n)
	for i := range A {
		A[i] = make([]float64, n)
	}
	return A
}

// Diag returns the diagonal matrix with the entries x.
func Diag(x ...float64) Mat {
	A := Zero(len(x))
	for i, v := range x {
		A[i][i] = v
	}
	return A
}

// Mul returns the product of the matrices.
func Mul(As ...Mat) Mat {
	P := As[0]
	for _, B := range As[1:] {
		n := len(P)
		C := Zero(n)
		for i := range n {
			for k := range n {
				for j := range n {
					C[i][j] += P[i][k] * B[k][j]
				}
			}
		}
		P = C
	}
	return P
}

// T returns the transpose of A.
func (A Mat) T() Mat {
	B := Zero(len(A))
	for i := range A {
		for j := range A {
			B[j][i] = A[i][j]
		}
	}
	return B
}

// Add returns A + cB.
func Add(A Mat, c float64, B Mat) Mat {
	C := Zero(len(A))
	for i := range A {
		for j := range A {
			C[i][j] = A[i][j] + c*B[i][j]
		}
	}
	return C
}

// Norm returns the square root of the sum of the squares of the entries.
func Norm(A Mat) float64 {
	s := 0.0
	for _, row := range A {
		for _, v := range row {
			s += v * v
		}
	}
	return math.Sqrt(s)
}

// Tr returns the trace of A.
func Tr(A Mat) float64 {
	s := 0.0
	for i := range A {
		s += A[i][i]
	}
	return s
}

// Eigen returns the eigenvalues x of a symmetric matrix and an orthogonal matrix U with A = U diag(x) U^T. It turns the
// pairs of coordinates in cycles, until the entries off the diagonal are 0 up to rounding (Jacobi's method).
func Eigen(A Mat) (x []float64, U Mat) {
	n := len(A)
	A = Add(A, 0, A)
	U = Zero(n)
	for i := range n {
		U[i][i] = 1
	}
	for range 30 {
		off := 0.0
		for p := range n {
			for q := p + 1; q < n; q++ {
				off += math.Abs(A[p][q])
				if A[p][q] == 0 {
					continue
				}
				h := (A[q][q] - A[p][p]) / (2 * A[p][q])
				t := math.Copysign(1/(math.Abs(h)+math.Hypot(h, 1)), h)
				c := 1 / math.Hypot(t, 1)
				s := t * c
				for k := range n {
					A[k][p], A[k][q] = c*A[k][p]-s*A[k][q], s*A[k][p]+c*A[k][q]
				}
				for k := range n {
					A[p][k], A[q][k] = c*A[p][k]-s*A[q][k], s*A[p][k]+c*A[q][k]
					U[k][p], U[k][q] = c*U[k][p]-s*U[k][q], s*U[k][p]+c*U[k][q]
				}
			}
		}
		if off <= 1e-17*Norm(A) {
			break
		}
	}
	x = make([]float64, n)
	for i := range x {
		x[i] = A[i][i]
	}
	return x, U
}

// solve returns x with Mx = b, by elimination with a choice of pivots. It changes M and b.
func solve(M [][]float64, b []float64) []float64 {
	n := len(b)
	for c := range n {
		p := c
		for r := c; r < n; r++ {
			if math.Abs(M[r][c]) > math.Abs(M[p][c]) {
				p = r
			}
		}
		M[c], M[p], b[c], b[p] = M[p], M[c], b[p], b[c]
		for r := range n {
			if r != c {
				f := M[r][c] / M[c][c]
				for k := c; k < n; k++ {
					M[r][k] -= f * M[c][k]
				}
				b[r] -= f * b[c]
			}
		}
	}
	for i := range b {
		b[i] /= M[i][i]
	}
	return b
}
