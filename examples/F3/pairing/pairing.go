// Package pairing gives two bijections between ω × ω and ω (F3, Chapter 6).
//
// Cantor's pairing function lists the pairs diagonal by diagonal. The canonical
// order lists them square by square: first the pairs with max(x, y) = 0, then
// those with max(x, y) = 1, and so on. Inside one square shell it orders by the
// first coordinate and then by the second. This is the order that proves κ·κ = κ.
package pairing

// Cantor returns the place of (x, y) in Cantor's diagonal listing,
// (x+y)(x+y+1)/2 + y.
func Cantor(x, y uint64) uint64 {
	// region cantor
	d := x + y           // the diagonal of the pair
	return d*(d+1)/2 + y // the pairs of earlier diagonals, then y
	// endregion
}

// CantorInverse returns the pair at place z of Cantor's listing.
func CantorInverse(z uint64) (x, y uint64) {
	// region cantor-inverse
	d := isqrt(8*z+1) - 1
	d /= 2 // the largest d with d(d+1)/2 <= z
	y = z - d*(d+1)/2
	x = d - y
	// endregion
	return x, y
}

// Canonical returns the place of (x, y) in the canonical order of ω × ω.
func Canonical(x, y uint64) uint64 {
	// region canonical
	m := max(x, y) // the shell of the pair
	if x < m {
		return m*m + x // (0, m), (1, m), ..., (m-1, m)
	}
	return m*m + m + y // then (m, 0), (m, 1), ..., (m, m)
	// endregion
}

// CanonicalInverse returns the pair at place z of the canonical order.
func CanonicalInverse(z uint64) (x, y uint64) {
	// region canonical-inverse
	m := isqrt(z) // the shell: m*m <= z < (m+1)*(m+1)
	r := z - m*m
	if r < m {
		return r, m
	}
	return m, r - m
	// endregion
}

// Less reports whether (a, b) comes before (c, d) in the canonical order.
func Less(a, b, c, d uint64) bool {
	ma, mc := max(a, b), max(c, d)
	if ma != mc {
		return ma < mc
	}
	if a != c {
		return a < c
	}
	return b < d
}

// isqrt returns the largest r with r*r <= n.
func isqrt(n uint64) uint64 {
	r := uint64(0)
	for bit := uint64(1) << 31; bit > 0; bit >>= 1 {
		if t := r | bit; t*t <= n {
			r = t
		}
	}
	return r
}
