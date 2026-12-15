// Package binsearch implements binary search in a sorted slice with a counter of rounds, for D1, Chapter 16.
package binsearch

// Search returns an index i with a[i] == x, or -1 if x is not in a, for a slice a in increasing order. It also
// returns the number of rounds; each round compares x with one element of a.
func Search(a []int, x int) (int, int) {
	rounds := 0
	// region search
	lo, hi := 0, len(a) // invariant: if x is in a, then x is in a[lo:hi]
	for lo < hi {
		rounds++
		mid := lo + (hi-lo)/2
		switch {
		case a[mid] == x:
			return mid, rounds
		case a[mid] < x:
			lo = mid + 1 // x is not in a[lo:mid+1]
		default:
			hi = mid // x is not in a[mid:hi]
		}
	}
	// endregion
	return -1, rounds
}

// Linear returns an index i with a[i] == x, or -1, by looking at the elements in order, and the number of
// elements it looked at.
func Linear(a []int, x int) (int, int) {
	for i, y := range a {
		if y == x {
			return i, i + 1
		}
	}
	return -1, len(a)
}
