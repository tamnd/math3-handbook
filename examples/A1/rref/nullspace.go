package rref

import "math/big"

// SpecialSolutions returns one special solution of a x = 0 for each free
// column, from r, the reduced row echelon form of a, and its pivot columns.
// The special solution of free column f has x_f = 1, the other free
// variables 0, and the pivot variables that the rows of r force.
func SpecialSolutions(r Matrix, pivots []int) [][]float64 {
	n := 0
	if len(r) > 0 {
		n = len(r[0])
	}
	// region special
	isPivot := make([]bool, n)
	for _, p := range pivots {
		isPivot[p] = true
	}
	var out [][]float64
	for f := 0; f < n; f++ {
		if isPivot[f] {
			continue
		}
		s := make([]float64, n)
		s[f] = 1
		for i, p := range pivots {
			s[p] = -r[i][f] // row i reads x_p + r[i][f] x_f = 0
		}
		out = append(out, s)
	}
	return out
	// endregion
}

// SpecialSolutionsRat is SpecialSolutions in exact arithmetic.
func SpecialSolutionsRat(r RatMatrix, pivots []int) [][]*big.Rat {
	n := 0
	if len(r) > 0 {
		n = len(r[0])
	}
	isPivot := make([]bool, n)
	for _, p := range pivots {
		isPivot[p] = true
	}
	var out [][]*big.Rat
	for f := 0; f < n; f++ {
		if isPivot[f] {
			continue
		}
		s := make([]*big.Rat, n)
		for j := range s {
			s[j] = new(big.Rat)
		}
		s[f].SetInt64(1)
		for i, p := range pivots {
			s[p].Neg(r[i][f])
		}
		out = append(out, s)
	}
	return out
}
