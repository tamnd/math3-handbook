// Package types has the programs of F8 Chapter 8. It counts the complete
// n-types of a theory from the number of the types of k distinct elements,
// and it counts these pieces for dense orders, infinite sets, graphs,
// graphs without triangles and vector spaces over a finite field.
package types

import "math/big"

// Stirling returns the Stirling number S(n, k) of the second kind: the
// number of partitions of the set {1, ..., n} into k blocks.
func Stirling(n, k int) *big.Int {
	if n < 0 || k < 0 {
		return new(big.Int)
	}
	// row[j] is S(m, j) for the current m.
	row := make([]*big.Int, k+1)
	for j := range row {
		row[j] = new(big.Int)
	}
	row[0].SetInt64(1)
	for m := 1; m <= n; m++ {
		for j := k; j >= 1; j-- {
			// S(m, j) = j S(m-1, j) + S(m-1, j-1)
			t := new(big.Int).Mul(big.NewInt(int64(j)), row[j])
			row[j] = t.Add(t, row[j-1])
		}
		row[0].SetInt64(0)
	}
	return row[k]
}

// CountTypes returns the number of the n-types of a theory in which the type
// of an n-tuple is fixed by its pattern of equalities together with the type
// of its distinct elements, and in which pieces(k) is the number of the types
// of k distinct elements.
func CountTypes(n int, pieces func(k int) *big.Int) *big.Int {
	// region count
	total := new(big.Int)
	for k := 1; k <= n; k++ {
		term := new(big.Int).Mul(Stirling(n, k), pieces(k))
		total.Add(total, term)
	}
	return total
	// endregion
}
