package identities

import "math/big"

// MultilinearIdentities returns a basis of the space of multilinear identities of degree m of M_n(Q). A polynomial
// f = sum over tau of c_tau x_tau(1) ... x_tau(m) is a coefficient vector c indexed by Perms(m). A multilinear f
// vanishes on M_n(Q) exactly when it vanishes on all m-tuples of matrix units, since the units span M_n(Q) and f is
// linear in each variable. Each tuple and each entry (i, j) gives one linear equation on c; the function solves the
// system over Q by row reduction and returns a basis of the solutions. The number of equations is n^(2m) n^2.
func MultilinearIdentities(n, m int) [][]*big.Rat {
	perms := Perms(m)
	units := Units(n)
	cols := len(perms)
	var rows [][]*big.Rat
	idx := make([]int, m)
	for {
		xs := make([]Mat, m)
		for l := range idx {
			xs[l] = units[idx[l]]
		}
		vals := make([]Mat, cols)
		for c, tau := range perms {
			vals[c] = Product(n, xs, tau)
		}
		for e := 0; e < n*n; e++ {
			row := make([]*big.Rat, cols)
			nonzero := false
			for c := range perms {
				row[c] = new(big.Rat).SetInt64(vals[c].A[e])
				if vals[c].A[e] != 0 {
					nonzero = true
				}
			}
			if nonzero {
				rows = append(rows, row)
			}
		}
		// next tuple of unit indices
		l := m - 1
		for l >= 0 && idx[l] == len(units)-1 {
			idx[l] = 0
			l--
		}
		if l < 0 {
			break
		}
		idx[l]++
	}
	return kernel(rows, cols)
}

// kernel returns a basis of the vectors c with r . c = 0 for every row r, by reduction to row echelon form over Q.
func kernel(rows [][]*big.Rat, cols int) [][]*big.Rat {
	pivotCol := []int{}
	r := 0
	for c := 0; c < cols && r < len(rows); c++ {
		p := -1
		for i := r; i < len(rows); i++ {
			if rows[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		rows[r], rows[p] = rows[p], rows[r]
		inv := new(big.Rat).Inv(rows[r][c])
		for j := c; j < cols; j++ {
			rows[r][j].Mul(rows[r][j], inv)
		}
		for i := range rows {
			if i == r || rows[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(rows[i][c])
			for j := c; j < cols; j++ {
				rows[i][j].Sub(rows[i][j], new(big.Rat).Mul(f, rows[r][j]))
			}
		}
		pivotCol = append(pivotCol, c)
		r++
	}
	isPivot := make([]bool, cols)
	for _, c := range pivotCol {
		isPivot[c] = true
	}
	var basis [][]*big.Rat
	for free := 0; free < cols; free++ {
		if isPivot[free] {
			continue
		}
		v := make([]*big.Rat, cols)
		for j := range v {
			v[j] = new(big.Rat)
		}
		v[free].SetInt64(1)
		for i, c := range pivotCol {
			v[c].Neg(rows[i][free])
		}
		basis = append(basis, v)
	}
	return basis
}
