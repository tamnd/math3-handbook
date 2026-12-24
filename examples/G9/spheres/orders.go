package spheres

import "math/big"

// region bernoulli

// Bernoulli returns the numbers B_0, B_1, ..., B_top with B_1 = -1/2. They
// come from the rule that binom(m+1, 0) B_0 + ... + binom(m+1, m) B_m = 0 for
// all m >= 1.
func Bernoulli(top int) []*big.Rat {
	b := []*big.Rat{big.NewRat(1, 1)}
	for m := 1; m <= top; m++ {
		sum := new(big.Rat)
		for i, bi := range b {
			c := new(big.Int).Binomial(int64(m+1), int64(i))
			sum.Add(sum, new(big.Rat).Mul(new(big.Rat).SetInt(c), bi))
		}
		b = append(b, sum.Mul(sum, big.NewRat(-1, int64(m+1))))
	}
	return b
}

// endregion

// region orders

// BoundaryOrder returns the order of the group of homotopy spheres of
// dimension 4k-1 that bound a parallelizable manifold, for k >= 2. The
// argument b2k is the Bernoulli number B_2k.
func BoundaryOrder(k int, b2k *big.Rat) *big.Int {
	c := new(big.Rat).Mul(big.NewRat(4, int64(k)), new(big.Rat).Abs(b2k))
	one := big.NewInt(1)
	order := new(big.Int).Lsh(one, uint(2*k-1))
	order.Sub(order, one)
	order.Lsh(order, uint(2*k-2))
	return order.Mul(order, c.Num())
}

// BoundaryOrders returns the orders for k = 2, ..., top. Entry i belongs to
// k = i + 2, and so to the dimension 4i + 7.
func BoundaryOrders(top int) []*big.Int {
	b := Bernoulli(2 * top)
	var list []*big.Int
	for k := 2; k <= top; k++ {
		list = append(list, BoundaryOrder(k, b[2*k]))
	}
	return list
}

// endregion
