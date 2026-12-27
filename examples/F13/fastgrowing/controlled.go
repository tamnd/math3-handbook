package fastgrowing

import "github.com/tamnd/math3-handbook/examples/F13/ordinals"

// region controlled

// Below returns the largest code b < a with a norm of at most m. The code a is not 0.
func Below(a Code, m int) Code {
	for k := len(a) - 1; ; k-- { // keep the first k terms, and make the next exponent smaller
		front := a[:k:k]
		r := m - ordinals.Norm(front)
		switch {
		case r < 0:
			continue
		case r == 0 || len(a[k]) == 0:
			return front
		}
		return append(front, fill(Below(a[k], r-1), r)...)
	}
}

// fill returns the largest code with the first exponent e and a norm of at most r, where N(e) < r.
func fill(e Code, r int) Code {
	c := Code{e}
	for r -= 1 + ordinals.Norm(e); r > 0; r -= 1 + ordinals.Norm(e) {
		if ordinals.Norm(e) >= r {
			e = Below(e, r-1)
		}
		c = append(c, e)
	}
	return c
}

// Longest returns the longest sequence a > a_1 > a_2 > ... > a_l such that the norm of a_i is at most g(g(...g(n))) with i
// signs g (def:ptot-controlled). Each member is the largest one that is allowed. It gives up with ErrTooLarge if l is
// more than limit.
func Longest(a Code, g func(int) int, n, limit int) ([]Code, error) {
	var s []Code
	for len(a) > 0 {
		if len(s) == limit {
			return s, ErrTooLarge
		}
		n = min(g(n), limit+1) // a larger bound for the norm changes nothing below the limit
		a = Below(a, n)
		s = append(s, a)
	}
	return s, nil
}

// endregion
