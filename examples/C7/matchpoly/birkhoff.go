package matchpoly

import "math/big"

// Term is a permutation matrix with its weight: the 1 of row i is in the column Col[i].
type Term struct {
	Weight *big.Rat
	Col    []int
}

// Decompose writes a doubly stochastic matrix as a mixture of permutation matrices. It returns nil if some row or
// column sum is not 1 or some entry is negative.
func Decompose(a [][]*big.Rat) (terms []Term) {
	n := len(a)
	left := make([][]*big.Rat, n)
	one := big.NewRat(1, 1)
	for i := range a {
		row, col := new(big.Rat), new(big.Rat)
		for j := range a {
			if a[i][j].Sign() < 0 {
				return nil
			}
			row.Add(row, a[i][j])
			col.Add(col, a[j][i])
			left[i] = append(left[i], new(big.Rat).Set(a[i][j]))
		}
		if row.Cmp(one) != 0 || col.Cmp(one) != 0 {
			return nil
		}
	}
	// region decompose
	for rest := big.NewRat(1, 1); rest.Sign() > 0; { // rest is the sum of each row of left
		col := positive(left)
		w := new(big.Rat).Set(rest)
		for i, j := range col {
			if left[i][j].Cmp(w) < 0 {
				w.Set(left[i][j])
			}
		}
		for i, j := range col { // at least one entry becomes 0
			left[i][j].Sub(left[i][j], w)
		}
		rest.Sub(rest, w)
		terms = append(terms, Term{w, col})
	}
	// endregion
	return terms
}

// positive returns a permutation with positive entries, by augmenting paths.
func positive(a [][]*big.Rat) []int {
	n := len(a)
	row := make([]int, n) // the row that uses the column j, or −1
	for j := range row {
		row[j] = -1
	}
	var try func(i int, seen []bool) bool
	try = func(i int, seen []bool) bool {
		for j := range n {
			if a[i][j].Sign() > 0 && !seen[j] {
				seen[j] = true
				if row[j] < 0 || try(row[j], seen) {
					row[j] = i
					return true
				}
			}
		}
		return false
	}
	col := make([]int, n)
	for i := range n {
		if !try(i, make([]bool, n)) {
			panic("matchpoly: the row and column sums are not equal")
		}
	}
	for j, i := range row {
		col[i] = j
	}
	return col
}
