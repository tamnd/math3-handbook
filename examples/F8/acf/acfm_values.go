package acf

import "math/big"

// Resultant returns R(a, b, c, d) = (b - d)^2 - (a - c)(bc - ad) for the
// polynomials x^2 + a x + b and x^2 + c x + d of Section 5.1.
func Resultant(a, b, c, d *big.Int) *big.Int {
	s := new(big.Int).Sub(b, d)
	s.Mul(s, s)
	t := new(big.Int).Sub(a, c)
	u := new(big.Int).Sub(new(big.Int).Mul(b, c), new(big.Int).Mul(a, d))
	return s.Sub(s, t.Mul(t, u))
}

// Values returns the table f(0), f(1), ..., f(p - 1) modulo p for the
// polynomial f with the integer coefficients c[0], c[1], ...
func Values(c []int64, p int64) []int64 {
	m := big.NewInt(p)
	out := make([]int64, p)
	for a := range p {
		v, x := new(big.Int), big.NewInt(a)
		for k := len(c) - 1; k >= 0; k-- { // Horner
			v.Mul(v, x)
			v.Add(v, big.NewInt(c[k]))
			v.Mod(v, m)
		}
		out[a] = v.Int64()
	}
	return out
}

// IsBijection reports whether the polynomial with the coefficients c is a
// bijection of the finite field F_p, for p prime.
func IsBijection(c []int64, p int64) bool {
	seen := make([]bool, p)
	for _, v := range Values(c, p) {
		if seen[v] {
			return false
		}
		seen[v] = true
	}
	return true
}
