package monodromy

import "fmt"

// Cycles returns the number of cycles of the permutation p of
// {0, ..., len(p)-1}, fixed points included.
func Cycles(p []int) (int, error) {
	if !IsPerm(p) {
		return 0, fmt.Errorf("monodromy: %v is not a permutation", p)
	}
	seen := make([]bool, len(p))
	c := 0
	for i := range p {
		if seen[i] {
			continue
		}
		c++
		for j := i; !seen[j]; j = p[j] {
			seen[j] = true
		}
	}
	return c, nil
}

// region genus

// Genus returns the genus g of a branched covering of degree n of a surface
// of genus h with the local monodromies sigmas, by the Riemann-Hurwitz
// formula 2g - 2 = n(2h - 2) + R with R = sum of n - cycles(sigma).
func Genus(n, h int, sigmas [][]int) (int, error) {
	if n < 1 || h < 0 {
		return 0, fmt.Errorf("monodromy: degree %d and genus %d", n, h)
	}
	R := 0
	for _, s := range sigmas {
		if len(s) != n {
			return 0, fmt.Errorf("monodromy: %v is not in S_%d", s, n)
		}
		c, err := Cycles(s)
		if err != nil {
			return 0, err
		}
		R += n - c
	}
	if R%2 != 0 {
		return 0, fmt.Errorf("monodromy: R = %d is odd", R)
	}
	return 1 + n*(h-1) + R/2, nil
}

// endregion

// IsPerm reports whether p is a permutation of {0, ..., len(p)-1}.
func IsPerm(p []int) bool {
	seen := make([]bool, len(p))
	for _, v := range p {
		if v < 0 || v >= len(p) || seen[v] {
			return false
		}
		seen[v] = true
	}
	return true
}

// Then returns the permutation "p, then q": j goes to q[p[j]]. It is the
// monodromy of a loop followed by a second loop.
func Then(p, q []int) []int {
	r := make([]int, len(p))
	for j := range p {
		r[j] = q[p[j]]
	}
	return r
}
