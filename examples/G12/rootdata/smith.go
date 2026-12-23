// Package rootdata computes with root data of compact Lie groups and with
// the octonions.
package rootdata

// Smith returns the nonzero diagonal entries of the Smith normal form of an
// integer matrix, each a divisor of the next one. The matrix is not changed.
func Smith(m [][]int) []int {
	a := make([][]int, len(m))
	for i := range m {
		a[i] = append([]int(nil), m[i]...)
	}
	var d []int
	for k := 0; k < len(a) && k < len(a[0]); k++ {
		for {
			p, q := smallest(a, k)
			if p < 0 {
				return d
			}
			a[k], a[p] = a[p], a[k]
			for i := range a {
				a[i][k], a[i][q] = a[i][q], a[i][k]
			}
			if eliminate(a, k) {
				break
			}
		}
		d = append(d, abs(a[k][k]))
	}
	return d
}

// smallest finds the nonzero entry with the smallest absolute value in the
// rows and columns from k on. It returns -1, -1 if there is none.
func smallest(a [][]int, k int) (int, int) {
	p, q := -1, -1
	for i := k; i < len(a); i++ {
		for j := k; j < len(a[i]); j++ {
			if a[i][j] != 0 && (p < 0 || abs(a[i][j]) < abs(a[p][q])) {
				p, q = i, j
			}
		}
	}
	return p, q
}

// eliminate subtracts multiples of row k and column k from the others. It returns
// true if the pivot is then the only entry of its row and column, and divides
// all entries of the rest. If a remainder is left, it returns false.
func eliminate(a [][]int, k int) bool {
	done := true
	for i := k + 1; i < len(a); i++ {
		c := a[i][k] / a[k][k]
		for j := range a[i] {
			a[i][j] -= c * a[k][j]
		}
		done = done && a[i][k] == 0
	}
	for j := k + 1; j < len(a[k]); j++ {
		c := a[k][j] / a[k][k]
		for i := range a {
			a[i][j] -= c * a[i][k]
		}
		done = done && a[k][j] == 0
	}
	if !done {
		return false
	}
	for i := k + 1; i < len(a); i++ {
		for j := k + 1; j < len(a[i]); j++ {
			if a[i][j]%a[k][k] != 0 {
				for l := range a[k] {
					a[k][l] += a[i][l]
				}
				return false
			}
		}
	}
	return true
}

func abs(x int) int {
	if x < 0 {
		return -x
	}
	return x
}
