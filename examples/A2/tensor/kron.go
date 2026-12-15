package tensor

// A2, Chapter 11: Tensor products. This file has the Kronecker product
// of Section 11.4 and the vec identity that avoids forming it.

import "errors"

// Matrix is a dense matrix of float64, stored by rows.
type Matrix [][]float64

// ErrShape reports matrices whose sizes do not fit the operation.
var ErrShape = errors.New("tensor: the sizes do not fit")

// Zero returns the m by n zero matrix.
func Zero(m, n int) Matrix {
	c := make(Matrix, m)
	for i := range c {
		c[i] = make([]float64, n)
	}
	return c
}

func cols(a Matrix) int {
	if len(a) == 0 {
		return 0
	}
	return len(a[0])
}

// region kron
// Kron returns the Kronecker product of an m by n matrix a and a
// p by q matrix b: the mp by nq matrix whose block (i, j) is a[i][j] b.
func Kron(a, b Matrix) Matrix {
	m, n, p, q := len(a), cols(a), len(b), cols(b)
	c := Zero(m*p, n*q)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			for k := 0; k < p; k++ {
				for l := 0; l < q; l++ {
					c[i*p+k][j*q+l] = a[i][j] * b[k][l]
				}
			}
		}
	}
	return c
}

// endregion

// Vec stacks the columns of the m by n matrix x into one vector of
// length mn, the first column on top.
func Vec(x Matrix) []float64 {
	m, n := len(x), cols(x)
	v := make([]float64, 0, m*n)
	for j := 0; j < n; j++ {
		for i := 0; i < m; i++ {
			v = append(v, x[i][j])
		}
	}
	return v
}

// Unvec is the inverse of Vec: it cuts v into n columns of length m.
func Unvec(v []float64, m, n int) (Matrix, error) {
	if len(v) != m*n {
		return nil, ErrShape
	}
	x := Zero(m, n)
	for j := 0; j < n; j++ {
		for i := 0; i < m; i++ {
			x[i][j] = v[j*m+i]
		}
	}
	return x, nil
}

// Mul returns the product ab.
func Mul(a, b Matrix) (Matrix, error) {
	m, n, p := len(a), len(b), cols(b)
	if cols(a) != n {
		return nil, ErrShape
	}
	c := Zero(m, p)
	for i := 0; i < m; i++ {
		for k := 0; k < n; k++ {
			aik := a[i][k]
			for j := 0; j < p; j++ {
				c[i][j] += aik * b[k][j]
			}
		}
	}
	return c, nil
}

// MulVec returns the product a v of a matrix and a vector.
func MulVec(a Matrix, v []float64) ([]float64, error) {
	if cols(a) != len(v) {
		return nil, ErrShape
	}
	w := make([]float64, len(a))
	for i, row := range a {
		for j, x := range row {
			w[i] += x * v[j]
		}
	}
	return w, nil
}

// Transpose returns the transpose of a.
func Transpose(a Matrix) Matrix {
	t := Zero(cols(a), len(a))
	for i, row := range a {
		for j, x := range row {
			t[j][i] = x
		}
	}
	return t
}

// region vectrick
// KronMulVec returns (b^T ⊗ a) v for an m by n matrix a, a p by q
// matrix b and a vector v of length np, without forming the Kronecker
// product. It reads v as vec(x) for an n by p matrix x and returns
// vec(a x b). The two products cost about 2mnp + 2mpq operations,
// against 2mnpq for the product with the full Kronecker matrix.
func KronMulVec(a, b Matrix, v []float64) ([]float64, error) {
	x, err := Unvec(v, cols(a), len(b))
	if err != nil {
		return nil, err
	}
	ax, err := Mul(a, x)
	if err != nil {
		return nil, err
	}
	axb, err := Mul(ax, b)
	if err != nil {
		return nil, err
	}
	return Vec(axb), nil
}

// endregion
