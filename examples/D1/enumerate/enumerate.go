// Package enumerate lists the subsets of {1, ..., n} and the words of length k over an alphabet,
// for D1 Chapter 1 (alg:enumerate-subsets and alg:cnt-enumerate-words).
package enumerate

// Subsets returns the 2^n subsets of {1, ..., n}. The subset number mask holds the element i + 1
// exactly when bit i of mask is 1, so the list follows the binary numbers 0, 1, ..., 2^n - 1.
func Subsets(n int) [][]int {
	all := make([][]int, 0, 1<<n)
	// region subsets
	for mask := 0; mask < 1<<n; mask++ {
		s := []int{}
		for i := 0; i < n; i++ {
			if mask&(1<<i) != 0 { // bit i stands for the element i + 1
				s = append(s, i+1)
			}
		}
		all = append(all, s)
	}
	// endregion
	return all
}

// Words returns the words of length k over the alphabet, in dictionary order when the alphabet is
// sorted. There are len(alphabet)^k of them.
func Words(alphabet []rune, k int) []string {
	m := len(alphabet)
	if k > 0 && m == 0 {
		return nil
	}
	var all []string
	idx := make([]int, k) // the word as positions in the alphabet, like the wheels of an odometer
	w := make([]rune, k)
	// region words
	for {
		for i, j := range idx {
			w[i] = alphabet[j]
		}
		all = append(all, string(w))
		i := k - 1
		for i >= 0 && idx[i] == m-1 {
			idx[i] = 0 // this wheel turns over to the first letter
			i--
		}
		if i < 0 {
			return all // every wheel turned over: the list is complete
		}
		idx[i]++
	}
	// endregion
}

// Functions returns the functions from {1, ..., m} to {1, ..., n}, each as the list of its values
// f(1), ..., f(m). There are n^m of them.
func Functions(m, n int) [][]int {
	letters := make([]rune, n)
	for j := range letters {
		letters[j] = rune(j)
	}
	var all [][]int
	for _, w := range Words(letters, m) {
		f := make([]int, 0, m)
		for _, r := range w {
			f = append(f, int(r)+1)
		}
		all = append(all, f)
	}
	return all
}
