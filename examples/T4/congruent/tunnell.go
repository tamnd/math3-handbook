package congruent

// isqrt returns the integer square root of m, for 0 <= m < 2^62.
func isqrt(m int64) int64 {
	r := int64(0)
	for b := int64(1) << 30; b > 0; b >>= 1 {
		if s := r + b; s*s <= m {
			r = s
		}
	}
	return r
}

// region tunnell
// Reps counts the triples (x, y, z) of integers with x^2 + b y^2 + c z^2 = m,
// for b, c >= 1. It runs over z and y and tests whether the rest is a square.
func Reps(m, b, c int64) int64 {
	var count int64
	for z := int64(0); c*z*z <= m; z++ {
		for y := int64(0); c*z*z+b*y*y <= m; y++ {
			r := m - c*z*z - b*y*y
			x := isqrt(r)
			if x*x != r {
				continue
			}
			k := int64(1) // the sign choices of the nonzero coordinates
			for _, v := range []int64{x, y, z} {
				if v != 0 {
					k *= 2
				}
			}
			count += k
		}
	}
	return count
}

// Counts returns the two counts of Tunnell's theorem for n >= 1: the
// representations of n by x^2 + 2y^2 + 8z^2 and x^2 + 2y^2 + 32z^2 when n is
// odd, and of n/2 by x^2 + 4y^2 + 8z^2 and x^2 + 4y^2 + 32z^2 when n is even.
func Counts(n int64) (first, second int64) {
	if n%2 == 1 {
		return Reps(n, 2, 8), Reps(n, 2, 32)
	}
	return Reps(n/2, 4, 8), Reps(n/2, 4, 32)
}

// Criterion reports whether the first count is twice the second. For
// squarefree n, Tunnell's theorem says that n is not congruent when it fails.
func Criterion(n int64) bool {
	first, second := Counts(n)
	return first == 2*second
}

// endregion

// Squarefree reports whether no square of a prime divides n.
func Squarefree(n int64) bool {
	for k := int64(2); k*k <= n; k++ {
		if n%(k*k) == 0 {
			return false
		}
	}
	return true
}
