// Package amortized holds the algorithms of D12, Chapter 1. Each one counts its steps
// in the word RAM, so that the tests can compare the counted cost with the proved bounds.
package amortized

// Flag sorts a slice of colours 0 (red), 1 (white) and 2 (blue) in one pass,
// as the three-way partition of the Dutch national flag. It returns the number of passes.
func Flag(a []int) (steps int) {
	// region flag
	// Invariant: a[:lo] is red, a[lo:mid] is white, a[mid:hi] is unknown, a[hi:] is blue.
	lo, mid, hi := 0, 0, len(a)
	for mid < hi { // variant: hi - mid, the size of the unknown region
		steps++
		switch a[mid] {
		case 0:
			a[lo], a[mid] = a[mid], a[lo]
			lo++
			mid++
		case 1:
			mid++
		default:
			hi--
			a[mid], a[hi] = a[hi], a[mid]
		}
	}
	// endregion flag
	return steps
}
