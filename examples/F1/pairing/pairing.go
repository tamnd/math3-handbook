// Package pairing computes the Cantor pairing of two natural numbers and its
// inverse, as in Section 10.3 of F1 Proofs.
//
// The pairing lists the pairs (m, n) of natural numbers along the diagonals
// m + n = 0, 1, 2, ..., and on each diagonal in the order of n. The pair (m, n)
// gets the place (m+n)(m+n+1)/2 + n. The text prints the regions between a line
// "// region <name>" and the next line "// endregion".
package pairing

// Pair gives the place of the pair (m, n) in the list of all pairs.
func Pair(m, n uint64) uint64 {
	// region pair
	d := m + n           // the diagonal of (m, n)
	return d*(d+1)/2 + n // the places of the earlier diagonals, then n
	// endregion
}

// Unpair gives the pair (m, n) at the place p of the list.
func Unpair(p uint64) (m, n uint64) {
	// region unpair
	d := uint64(0)
	for (d+1)*(d+2)/2 <= p { // the diagonal d+1 starts at or before p
		d++
	}
	n = p - d*(d+1)/2 // the place of p on its diagonal
	m = d - n
	return m, n
	// endregion
}
