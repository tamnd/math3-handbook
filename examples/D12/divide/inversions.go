// Package divide holds the divide and conquer algorithms of D12, Chapter 3:
// counting inversions, the closest pair of points, Karatsuba's
// multiplication, the fast Fourier transform and the number theoretic
// transform modulo 998244353. Arrays are indexed from 0.
package divide

import "slices"

// CountInversions sorts a by merge sort and returns the number of pairs
// i < j with a[i] > a[j] in the input.
// region count-inversions
func CountInversions(a []int) int {
	if len(a) < 2 {
		return 0
	}
	m := len(a) / 2
	left, right := slices.Clone(a[:m]), slices.Clone(a[m:])
	c := CountInversions(left) + CountInversions(right)
	i, j := 0, 0
	for k := range a {
		if j == len(right) || (i < len(left) && left[i] <= right[j]) {
			a[k] = left[i]
			i++
		} else {
			// right[j] is less than the len(left)-i keys left[i:]
			a[k] = right[j]
			j++
			c += len(left) - i
		}
	}
	return c
}

// endregion
