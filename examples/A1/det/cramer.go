package det

import "errors"

// ErrSingular reports a matrix with determinant zero.
var ErrSingular = errors.New("det: the matrix is singular")

// Cramer solves ax = b by Cramer's rule: x_i = det(B_i) / det(a), where
// B_i is a with column i replaced by b. It computes n + 1 determinants by
// elimination, about 2n^4/3 operations. It does not change a or b.
func Cramer(a Matrix, b []float64) ([]float64, error) {
	// region cramer
	n := len(a)
	d := Det(a)
	if d == 0 {
		return nil, ErrSingular
	}
	x := make([]float64, n)
	for i := 0; i < n; i++ {
		bi := clone(a)
		for r := 0; r < n; r++ {
			bi[r][i] = b[r] // column i of a becomes b
		}
		x[i] = Det(bi) / d
	}
	return x, nil
	// endregion
}

// Solve solves ax = b by elimination with partial pivoting and back
// substitution, about 2n^3/3 operations. It does not change a or b.
func Solve(a Matrix, b []float64) ([]float64, error) {
	n := len(a)
	u := clone(a)
	c := append([]float64(nil), b...)
	for k := 0; k < n; k++ {
		p := k
		for i := k + 1; i < n; i++ {
			if abs(u[i][k]) > abs(u[p][k]) {
				p = i
			}
		}
		if u[p][k] == 0 {
			return nil, ErrSingular
		}
		u[k], u[p] = u[p], u[k]
		c[k], c[p] = c[p], c[k]
		for i := k + 1; i < n; i++ {
			f := u[i][k] / u[k][k]
			for j := k + 1; j < n; j++ {
				u[i][j] -= f * u[k][j]
			}
			c[i] -= f * c[k]
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := c[i]
		for j := i + 1; j < n; j++ {
			s -= u[i][j] * x[j]
		}
		x[i] = s / u[i][i]
	}
	return x, nil
}

func abs(v float64) float64 {
	if v < 0 {
		return -v
	}
	return v
}
