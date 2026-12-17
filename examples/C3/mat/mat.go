// Package mat is the dense matrix type of C3 Numerical Linear Algebra. It has the products, the transpose, the 1, ∞
// and Frobenius norms, and a solver by Gaussian elimination with partial pivoting. Later chapters of C3 import it.
package mat

import (
	"errors"
	"fmt"
	"math"
	"strings"
)

// ErrSingular is returned when elimination meets a zero pivot.
var ErrSingular = errors.New("mat: matrix is singular to working precision")

// Dense is an m by n matrix of float64, stored by rows: the entry (i, j) is Data[i*Cols+j].
type Dense struct {
	Rows, Cols int
	Data       []float64
}

// New returns the m by n zero matrix.
func New(m, n int) *Dense { return &Dense{Rows: m, Cols: n, Data: make([]float64, m*n)} }

// FromRows returns the matrix with the given rows. All rows must have the same length.
func FromRows(rows [][]float64) *Dense {
	m := len(rows)
	if m == 0 {
		return New(0, 0)
	}
	n := len(rows[0])
	A := New(m, n)
	for i, r := range rows {
		if len(r) != n {
			panic("mat: rows of different lengths")
		}
		copy(A.Data[i*n:], r)
	}
	return A
}

// Identity returns the n by n identity matrix.
func Identity(n int) *Dense {
	I := New(n, n)
	for i := 0; i < n; i++ {
		I.Data[i*n+i] = 1
	}
	return I
}

// Diag returns the square diagonal matrix with the given diagonal.
func Diag(d []float64) *Dense {
	n := len(d)
	D := New(n, n)
	for i, v := range d {
		D.Data[i*n+i] = v
	}
	return D
}

// At returns the entry (i, j).
func (A *Dense) At(i, j int) float64 { return A.Data[i*A.Cols+j] }

// Set sets the entry (i, j) to v.
func (A *Dense) Set(i, j int, v float64) { A.Data[i*A.Cols+j] = v }

// Row returns row i as a slice that shares the storage of A.
func (A *Dense) Row(i int) []float64 { return A.Data[i*A.Cols : (i+1)*A.Cols] }

// Copy returns a copy of A.
func (A *Dense) Copy() *Dense {
	B := New(A.Rows, A.Cols)
	copy(B.Data, A.Data)
	return B
}

// T returns the transpose of A.
func (A *Dense) T() *Dense {
	B := New(A.Cols, A.Rows)
	for i := 0; i < A.Rows; i++ {
		for j := 0; j < A.Cols; j++ {
			B.Data[j*A.Rows+i] = A.Data[i*A.Cols+j]
		}
	}
	return B
}

// Abs returns the matrix |A| of the absolute values of the entries.
func (A *Dense) Abs() *Dense {
	B := A.Copy()
	for k, v := range B.Data {
		B.Data[k] = math.Abs(v)
	}
	return B
}

// Scale returns sA.
func (A *Dense) Scale(s float64) *Dense {
	B := A.Copy()
	for k := range B.Data {
		B.Data[k] *= s
	}
	return B
}

// Add returns A + B.
func Add(A, B *Dense) *Dense {
	sameShape(A, B)
	C := A.Copy()
	for k, v := range B.Data {
		C.Data[k] += v
	}
	return C
}

// Sub returns A − B.
func Sub(A, B *Dense) *Dense {
	sameShape(A, B)
	C := A.Copy()
	for k, v := range B.Data {
		C.Data[k] -= v
	}
	return C
}

func sameShape(A, B *Dense) {
	if A.Rows != B.Rows || A.Cols != B.Cols {
		panic(fmt.Sprintf("mat: shapes %dx%d and %dx%d differ", A.Rows, A.Cols, B.Rows, B.Cols))
	}
}

// Mul returns the product AB.
func Mul(A, B *Dense) *Dense {
	if A.Cols != B.Rows {
		panic(fmt.Sprintf("mat: cannot multiply %dx%d by %dx%d", A.Rows, A.Cols, B.Rows, B.Cols))
	}
	C := New(A.Rows, B.Cols)
	for i := 0; i < A.Rows; i++ {
		ci := C.Row(i)
		for k := 0; k < A.Cols; k++ {
			a := A.Data[i*A.Cols+k]
			if a == 0 {
				continue
			}
			for j, b := range B.Row(k) {
				ci[j] += a * b
			}
		}
	}
	return C
}

// MulVec returns the product Ax.
func (A *Dense) MulVec(x []float64) []float64 {
	if len(x) != A.Cols {
		panic("mat: vector length does not match")
	}
	y := make([]float64, A.Rows)
	for i := range y {
		s := 0.0
		for j, a := range A.Row(i) {
			s += a * x[j]
		}
		y[i] = s
	}
	return y
}

// MulTVec returns the product Aᵀx without forming Aᵀ.
func (A *Dense) MulTVec(x []float64) []float64 {
	if len(x) != A.Rows {
		panic("mat: vector length does not match")
	}
	y := make([]float64, A.Cols)
	for i, xi := range x {
		for j, a := range A.Row(i) {
			y[j] += a * xi
		}
	}
	return y
}

// Norm1 returns ‖A‖₁, the largest column sum of |A|.
func (A *Dense) Norm1() float64 {
	s := make([]float64, A.Cols)
	for i := 0; i < A.Rows; i++ {
		for j, a := range A.Row(i) {
			s[j] += math.Abs(a)
		}
	}
	m := 0.0
	for _, v := range s {
		m = math.Max(m, v)
	}
	return m
}

// NormInf returns ‖A‖∞, the largest row sum of |A|.
func (A *Dense) NormInf() float64 {
	m := 0.0
	for i := 0; i < A.Rows; i++ {
		s := 0.0
		for _, a := range A.Row(i) {
			s += math.Abs(a)
		}
		m = math.Max(m, s)
	}
	return m
}

// NormFro returns the Frobenius norm ‖A‖_F, with scaling so that no square overflows.
func (A *Dense) NormFro() float64 { return Norm2(A.Data) }

// NormMax returns the largest |a_ij|.
func (A *Dense) NormMax() float64 { return NormInfVec(A.Data) }

// Norm1Vec returns ‖x‖₁.
func Norm1Vec(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += math.Abs(v)
	}
	return s
}

// NormInfVec returns ‖x‖∞.
func NormInfVec(x []float64) float64 {
	m := 0.0
	for _, v := range x {
		m = math.Max(m, math.Abs(v))
	}
	return m
}

// Norm2 returns ‖x‖₂. It scales by the largest |x_i| so that no square overflows or underflows to zero.
func Norm2(x []float64) float64 {
	m := NormInfVec(x)
	if m == 0 || math.IsInf(m, 1) {
		return m
	}
	s := 0.0
	for _, v := range x {
		t := v / m
		s += t * t
	}
	return m * math.Sqrt(s)
}

// Dot returns xᵀy.
func Dot(x, y []float64) float64 {
	s := 0.0
	for i, v := range x {
		s += v * y[i]
	}
	return s
}

// LU holds PA = LU from Gaussian elimination with partial pivoting: the multipliers of L below the diagonal, U on
// and above it, and the row order P (row i of PA is row P[i] of A).
type LU struct {
	F *Dense
	P []int
}

// Factor computes PA = LU by Gaussian elimination with partial pivoting. A is not changed.
func Factor(A *Dense) (*LU, error) {
	if A.Rows != A.Cols {
		panic("mat: Factor needs a square matrix")
	}
	n := A.Rows
	F := A.Copy()
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	for k := 0; k < n; k++ {
		r := k
		for i := k + 1; i < n; i++ {
			if math.Abs(F.At(i, k)) > math.Abs(F.At(r, k)) {
				r = i
			}
		}
		if F.At(r, k) == 0 {
			return nil, ErrSingular
		}
		if r != k {
			rk, rr := F.Row(k), F.Row(r)
			for j := range rk {
				rk[j], rr[j] = rr[j], rk[j]
			}
			p[k], p[r] = p[r], p[k]
		}
		piv := F.At(k, k)
		for i := k + 1; i < n; i++ {
			l := F.At(i, k) / piv
			F.Set(i, k, l)
			if l == 0 {
				continue
			}
			ri, rk := F.Row(i), F.Row(k)
			for j := k + 1; j < n; j++ {
				ri[j] -= l * rk[j]
			}
		}
	}
	return &LU{F: F, P: p}, nil
}

// Solve returns the solution of Ax = b from the factors.
func (f *LU) Solve(b []float64) []float64 {
	n := f.F.Rows
	x := make([]float64, n)
	for i := 0; i < n; i++ {
		s := b[f.P[i]]
		for j, l := range f.F.Row(i)[:i] {
			s -= l * x[j]
		}
		x[i] = s
	}
	for i := n - 1; i >= 0; i-- {
		r := f.F.Row(i)
		s := x[i]
		for j := i + 1; j < n; j++ {
			s -= r[j] * x[j]
		}
		x[i] = s / r[i]
	}
	return x
}

// SolveT returns the solution of Aᵀx = b from the factors.
func (f *LU) SolveT(b []float64) []float64 {
	n := f.F.Rows
	y := append([]float64(nil), b...)
	for i := 0; i < n; i++ { // Uᵀy = b
		s := y[i]
		for j := 0; j < i; j++ {
			s -= f.F.At(j, i) * y[j]
		}
		y[i] = s / f.F.At(i, i)
	}
	for i := n - 1; i >= 0; i-- { // Lᵀz = y
		s := y[i]
		for j := i + 1; j < n; j++ {
			s -= f.F.At(j, i) * y[j]
		}
		y[i] = s
	}
	x := make([]float64, n)
	for i := 0; i < n; i++ {
		x[f.P[i]] = y[i]
	}
	return x
}

// Inverse returns A⁻¹, column by column from the factors.
func (f *LU) Inverse() *Dense {
	n := f.F.Rows
	X := New(n, n)
	e := make([]float64, n)
	for j := 0; j < n; j++ {
		for i := range e {
			e[i] = 0
		}
		e[j] = 1
		for i, v := range f.Solve(e) {
			X.Set(i, j, v)
		}
	}
	return X
}

// Inverse returns A⁻¹ by Gaussian elimination with partial pivoting.
func Inverse(A *Dense) (*Dense, error) {
	f, err := Factor(A)
	if err != nil {
		return nil, err
	}
	return f.Inverse(), nil
}

// String prints A by rows, for tests and examples.
func (A *Dense) String() string {
	var b strings.Builder
	for i := 0; i < A.Rows; i++ {
		for j, v := range A.Row(i) {
			if j > 0 {
				b.WriteByte(' ')
			}
			fmt.Fprintf(&b, "%.6g", v)
		}
		b.WriteByte('\n')
	}
	return b.String()
}
