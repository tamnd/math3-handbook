package cyclic

import "math/big"

// NewMat is an r by c matrix of zeros.
func NewMat(r, c int) [][]*big.Rat {
	m := make([][]*big.Rat, r)
	for i := range m {
		m[i] = make([]*big.Rat, c)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

func copyMat(m [][]*big.Rat) [][]*big.Rat {
	out := NewMat(len(m), len(m[0]))
	for i := range m {
		for j := range m[i] {
			out[i][j].Set(m[i][j])
		}
	}
	return out
}

// echelon brings a copy of m to row echelon form and returns it with the rank and the determinant (for square m).
func echelon(m [][]*big.Rat) ([][]*big.Rat, int, *big.Rat) {
	a := copyMat(m)
	rows, cols := len(a), len(a[0])
	det := big.NewRat(1, 1)
	r := 0
	t := new(big.Rat)
	for c := 0; c < cols && r < rows; c++ {
		p := -1
		for i := r; i < rows; i++ {
			if a[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			det.SetInt64(0)
			continue
		}
		if p != r {
			a[p], a[r] = a[r], a[p]
			det.Neg(det)
		}
		det.Mul(det, a[r][c])
		inv := new(big.Rat).Inv(a[r][c])
		for i := r + 1; i < rows; i++ {
			if a[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Mul(a[i][c], inv)
			for j := c; j < cols; j++ {
				a[i][j].Sub(a[i][j], t.Mul(f, a[r][j]))
			}
		}
		r++
	}
	if r < rows {
		det.SetInt64(0)
	}
	return a, r, det
}

// Rank is the rank of m over Q.
func Rank(m [][]*big.Rat) int {
	if len(m) == 0 {
		return 0
	}
	_, r, _ := echelon(m)
	return r
}

// Det is the determinant of the square matrix m.
func Det(m [][]*big.Rat) *big.Rat {
	_, _, d := echelon(m)
	return d
}

// Solve finds x with m x = v for an invertible square m. The flag is false when m is singular.
func Solve(m [][]*big.Rat, v []*big.Rat) ([]*big.Rat, bool) {
	n := len(m)
	aug := NewMat(n, n+1)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			aug[i][j].Set(m[i][j])
		}
		aug[i][n].Set(v[i])
	}
	a, r, _ := echelon(aug)
	if r < n || a[n-1][n-1].Sign() == 0 {
		return nil, false
	}
	x := make([]*big.Rat, n)
	t := new(big.Rat)
	for i := n - 1; i >= 0; i-- {
		s := new(big.Rat).Set(a[i][n])
		for j := i + 1; j < n; j++ {
			s.Sub(s, t.Mul(a[i][j], x[j]))
		}
		x[i] = s.Quo(s, a[i][i])
	}
	return x, true
}
