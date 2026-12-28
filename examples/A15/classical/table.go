package classical

import "math/big"

// Simple returns the number in the table of thm:liet-table for the group of a
// type such as "A", "2D" or "3D4". The rank m matters only for the types A, 2A,
// B, C, D and 2D. For the Suzuki and Ree types q is the number of elements of
// the field.
func Simple(kind string, m, q int) *big.Int {
	n := big.NewInt(1)
	// factor multiplies by q^d - sign
	factor := func(d, sign int) {
		x := new(big.Int).Exp(big.NewInt(int64(q)), big.NewInt(int64(d)), nil)
		n.Mul(n, x.Sub(x, big.NewInt(int64(sign))))
	}
	minus := func(degrees ...int) {
		for _, d := range degrees {
			factor(d, 1)
		}
	}
	even := func(k int) {
		for i := 1; i <= k; i++ {
			factor(2*i, 1)
		}
	}
	exponent, center := 0, 1
	switch kind {
	case "A":
		for i := 2; i <= m+1; i++ {
			factor(i, 1)
		}
		exponent, center = m*(m+1)/2, gcd(m+1, q-1)
	case "2A":
		for i := 2; i <= m+1; i++ {
			factor(i, parity(i))
		}
		exponent, center = m*(m+1)/2, gcd(m+1, q+1)
	case "B":
		even(m)
		exponent, center = m*m, 2
	case "C":
		even(m)
		exponent, center = m*m, gcd(2, q-1)
	case "D":
		factor(m, 1)
		even(m - 1)
		exponent, center = m*(m-1), gcd(4, power(q, m)-1)
	case "2D":
		factor(m, -1)
		even(m - 1)
		exponent, center = m*(m-1), gcd(4, power(q, m)+1)
	case "3D4":
		n.SetInt64(int64(power(q, 8) + power(q, 4) + 1))
		minus(6, 2)
		exponent = 12
	case "G2":
		minus(6, 2)
		exponent = 6
	case "F4":
		minus(12, 8, 6, 2)
		exponent = 24
	case "E6":
		minus(12, 9, 8, 6, 5, 2)
		exponent, center = 36, gcd(3, q-1)
	case "2E6":
		minus(12, 8, 6, 2)
		factor(9, -1)
		factor(5, -1)
		exponent, center = 36, gcd(3, q+1)
	case "E7":
		minus(2, 6, 8, 10, 12, 14, 18)
		exponent, center = 63, gcd(2, q-1)
	case "E8":
		minus(2, 8, 12, 14, 18, 20, 24, 30)
		exponent = 120
	case "2B2":
		factor(2, -1)
		factor(1, 1)
		exponent = 2
	case "2G2":
		factor(3, -1)
		factor(1, 1)
		exponent = 3
	case "2F4":
		factor(6, -1)
		factor(4, 1)
		factor(3, -1)
		factor(1, 1)
		exponent = 12
	default:
		panic("unknown type " + kind)
	}
	factor(exponent, 0)
	return n.Div(n, big.NewInt(int64(center)))
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
