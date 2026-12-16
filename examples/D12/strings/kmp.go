package strings

// PrefixFunction returns pi, where pi[q] is the length of the longest proper border of
// p[:q], for q = 1, ..., m; pi[0] is 0 and unused.
func PrefixFunction(p string) []int {
	m := len(p)
	pi := make([]int, m+1)
	// region prefix-function
	k := 0 // k = pi[q-1]
	for q := 2; q <= m; q++ {
		for k > 0 && p[k] != p[q-1] {
			k = pi[k] // the next border in the chain
		}
		if p[k] == p[q-1] {
			k++
		}
		pi[q] = k
	}
	// endregion prefix-function
	return pi
}

// KMP returns the shifts at which p occurs in t, and the number of letter comparisons.
func KMP(t, p string) ([]int, int) {
	m := len(p)
	if m == 0 {
		occ := make([]int, len(t)+1)
		for i := range occ {
			occ[i] = i
		}
		return occ, 0
	}
	pi := PrefixFunction(p)
	var occ []int
	cmp := 0
	// region kmp
	q := 0 // the number of letters of p matched so far
	for i := 0; i < len(t); i++ {
		for {
			cmp++
			if p[q] == t[i] {
				q++
				break
			}
			if q == 0 {
				break
			}
			q = pi[q] // shift p by q - pi[q]
		}
		if q == m {
			occ = append(occ, i-m+1)
			q = pi[q]
		}
	}
	// endregion kmp
	return occ, cmp
}

// Periods returns all periods 1 <= r <= m of p, in increasing order.
func Periods(p string) []int {
	m := len(p)
	pi := PrefixFunction(p)
	var per []int
	for b := pi[m]; b > 0; b = pi[b] { // the borders, longest first
		per = append(per, m-b)
	}
	return append(per, m)
}
