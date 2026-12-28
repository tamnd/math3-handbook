package classical

import "math/big"

// Zeros returns the number of isotropic vectors of f by the formulas of
// lem:liet-isotropic-count. The sign matters for a quadratic form on a space
// of even dimension.
func (f *Form) Zeros(sign int) int {
	n, q := f.N, f.Root()
	switch m := n / 2; {
	case f.Kind == Hermitian:
		return (power(q, n) - parity(n)) * (power(q, n-1) - parity(n-1))
	case f.Kind == Quadratic && n%2 == 0:
		return (power(q, m) - sign) * (power(q, m-1) + sign)
	case f.Kind == Quadratic:
		return power(q, n-1) - 1
	default:
		return power(q, n) - 1
	}
}

// Order returns the order of the group of all isometries of f by the formulas
// of thm:liet-orders.
func (f *Form) Order(sign int) *big.Int {
	n, q := f.N, f.Root()
	m, order := n/2, big.NewInt(1)
	times := func(a int) { order.Mul(order, big.NewInt(int64(a))) }
	switch {
	case f.Kind == Hermitian:
		for i := 1; i <= n; i++ {
			times(power(q, i-1) * (power(q, i) - parity(i)))
		}
		return order
	case f.Kind == Quadratic && n%2 == 0:
		times(2 * (power(q, m) - sign))
		for i := 1; i < m; i++ {
			times(power(q, 2*i) * (power(q, 2*i) - 1))
		}
		return order
	case f.Kind == Quadratic && q%2 == 1:
		times(2)
	}
	for i := 1; i <= m; i++ {
		times(power(q, 2*i-1) * (power(q, 2*i) - 1))
	}
	return order
}

func power(q, k int) int {
	x := 1
	for range k {
		x *= q
	}
	return x
}

// parity returns (-1)^k.
func parity(k int) int { return 1 - 2*(k%2) }
