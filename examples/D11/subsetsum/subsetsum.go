// Package subsetsum holds the program of D11, Chapter 5: two disjoint subsets with the same sum, found by the
// pigeonhole argument of IMO 1972, Problem 1. The program runs through the nonempty subsets of the numbers, one
// at a time, and keeps the sum of each subset in a table. The first sum that is already in the table gives two
// different subsets with the same sum. Removing their common elements gives two disjoint subsets with the same
// sum. The text quotes the part between the line "// region equalsums" and the line "// endregion".
package subsetsum

// Sum is the sum of the numbers nums[i] for the bits i of mask.
func Sum(nums []int, mask uint) int {
	s := 0
	for i, x := range nums {
		if mask&(1<<i) != 0 {
			s += x
		}
	}
	return s
}

// Members lists the numbers nums[i] for the bits i of mask.
func Members(nums []int, mask uint) []int {
	var out []int
	for i, x := range nums {
		if mask&(1<<i) != 0 {
			out = append(out, x)
		}
	}
	return out
}

// EqualSums looks for two disjoint nonempty subsets of nums with the same sum. It returns them as bit masks,
// with the number of subsets it looked at. The numbers must be positive and at most 62 in count. If all subset
// sums differ, ok is false and looked is 2^n - 1.
func EqualSums(nums []int) (a, b uint, looked int, ok bool) {
	// region equalsums
	seen := map[int]uint{} // a sum, and the first subset with that sum
	for mask := uint(1); mask < 1<<len(nums); mask++ {
		looked++
		s := Sum(nums, mask)
		if old, found := seen[s]; found {
			common := old & mask
			return old &^ common, mask &^ common, looked, true
		}
		seen[s] = mask
	}
	return 0, 0, looked, false
	// endregion
}
