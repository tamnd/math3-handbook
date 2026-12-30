package goldie

// C2 is the element A + B g of the group ring Z[C_2], with g^2 = 1.
type C2 struct{ A, B int64 }

// Mul is the product in Z[C_2].
func (x C2) Mul(y C2) C2 { return C2{x.A*y.A + x.B*y.B, x.A*y.B + x.B*y.A} }

// Image is the map to Q x Q of the chapter, A + B g to (A + B, A - B). It is an injective ring homomorphism.
func (x C2) Image() (int64, int64) { return x.A + x.B, x.A - x.B }

// Regular reports whether x is regular, that is, whether both coordinates of its image are nonzero.
func (x C2) Regular() bool {
	u, v := x.Image()
	return u != 0 && v != 0
}

// Preimage returns the element with the image (u, v), which exists when u and v have the same parity.
func Preimage(u, v int64) (C2, bool) {
	if (u-v)%2 != 0 {
		return C2{}, false
	}
	return C2{(u + v) / 2, (u - v) / 2}, true
}

// Fraction writes the pair (p1/q1, p2/q2) of rational numbers, with q1, q2 > 0, as a left fraction s^{-1} r with
// s, r in Z[C_2] and s regular. It takes s = 2n with n = lcm(q1, q2).
func Fraction(p1, q1, p2, q2 int64) (s, r C2) {
	n := q1 / gcd(q1, q2) * q2
	s = C2{2 * n, 0}
	r, _ = Preimage(2*n/q1*p1, 2*n/q2*p2)
	return s, r
}
