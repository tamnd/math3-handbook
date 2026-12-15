// Package permutations lists the arrangements and selections of D1, Chapter 2, and computes their counts.
package permutations

// NextPermutation rearranges a into the next permutation in lexicographic order and reports true. When a is the
// last permutation, in decreasing order, it leaves a unchanged and reports false.
func NextPermutation(a []int) bool {
	// region next
	n := len(a)
	i := n - 2
	for i >= 0 && a[i] >= a[i+1] { // find the last ascent a[i] < a[i+1]
		i--
	}
	if i < 0 {
		return false // a is decreasing: the last permutation
	}
	j := n - 1
	for a[j] <= a[i] { // the rightmost entry larger than a[i]
		j--
	}
	a[i], a[j] = a[j], a[i]
	for l, r := i+1, n-1; l < r; l, r = l+1, r-1 { // reverse the tail
		a[l], a[r] = a[r], a[l]
	}
	return true
	// endregion
}

// Permutations returns the n! permutations of 1, ..., n in lexicographic order.
func Permutations(n int) [][]int {
	a := make([]int, n)
	for i := range a {
		a[i] = i + 1
	}
	var all [][]int
	for {
		all = append(all, append([]int(nil), a...))
		if !NextPermutation(a) {
			return all
		}
	}
}

// Heap returns the n! permutations of 1, ..., n in the order of Heap's method, in which each permutation comes from
// the one before by one swap.
func Heap(n int) [][]int {
	a := make([]int, n)
	for i := range a {
		a[i] = i + 1
	}
	all := [][]int{append([]int(nil), a...)}
	// region heap
	c := make([]int, n) // c[i] counts the swaps made at level i
	for i := 1; i < n; {
		if c[i] < i {
			if i%2 == 0 {
				a[0], a[i] = a[i], a[0]
			} else {
				a[c[i]], a[i] = a[i], a[c[i]]
			}
			all = append(all, append([]int(nil), a...))
			c[i]++
			i = 1
		} else {
			c[i] = 0
			i++
		}
	}
	// endregion
	return all
}

// Combinations returns the k-subsets of {1, ..., n} as increasing lists, in lexicographic order.
func Combinations(n, k int) [][]int {
	if k < 0 || k > n {
		return nil
	}
	s := make([]int, k)
	for i := range s {
		s[i] = i + 1
	}
	var all [][]int
	for {
		all = append(all, append([]int(nil), s...))
		i := k - 1
		for i >= 0 && s[i] == n-k+i+1 { // s[i] is at its largest value
			i--
		}
		if i < 0 {
			return all
		}
		s[i]++
		for j := i + 1; j < k; j++ {
			s[j] = s[j-1] + 1
		}
	}
}
