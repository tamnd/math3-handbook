// Package editdist computes the edit distance of two strings by the dynamic
// program of Wagner and Fischer, as in N3 Chapter 1 (alg:ms-edit-distance).
package editdist

// Distance returns the least number of insertions, deletions and
// substitutions of one letter that turn s into t. The letters are runes.
func Distance(s, t string) int {
	a, b := []rune(s), []rune(t)
	m, n := len(a), len(b)
	// region table
	// D[i][j] is the distance from the first i letters of a
	// to the first j letters of b.
	D := make([][]int, m+1)
	for i := range D {
		D[i] = make([]int, n+1)
		D[i][0] = i // delete i letters
	}
	for j := 0; j <= n; j++ {
		D[0][j] = j // insert j letters
	}
	for i := 1; i <= m; i++ {
		for j := 1; j <= n; j++ {
			sub := D[i-1][j-1]
			if a[i-1] != b[j-1] {
				sub++ // substitute the last letter
			}
			del := D[i-1][j] + 1 // delete the last letter of a
			ins := D[i][j-1] + 1 // insert the last letter of b
			D[i][j] = min(sub, del, ins)
		}
	}
	return D[m][n]
	// endregion
}

// Hamming returns the number of places where two strings of the same length
// differ, and false when the lengths differ.
func Hamming(s, t string) (int, bool) {
	a, b := []rune(s), []rune(t)
	if len(a) != len(b) {
		return 0, false
	}
	d := 0
	for i := range a {
		if a[i] != b[i] {
			d++
		}
	}
	return d, true
}
