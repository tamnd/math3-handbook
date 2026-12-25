package roth

import "math/big"

// region count

// Weights returns L, the least common multiple of d_1, ..., d_m, and the
// numbers c[s] of the integer points with 0 <= i_h <= d_h and
// i_1/d_1 + ... + i_m/d_m = s/L. One variable at a time is added to the table.
func Weights(d []int) (int, []*big.Int) {
	L := 1
	for _, x := range d {
		L = L / gcd(L, x) * x
	}
	c := []*big.Int{big.NewInt(1)}
	for _, x := range d {
		step := L / x
		next := make([]*big.Int, len(c)+L)
		for s := range next {
			next[s] = new(big.Int)
		}
		for s, n := range c {
			for i := 0; i <= x; i++ {
				next[s+i*step].Add(next[s+i*step], n)
			}
		}
		c = next
	}
	return L, c
}

// Count returns the number of the integer points with 0 <= i_h <= d_h and
// i_1/d_1 + ... + i_m/d_m <= t, or < t if strict is true.
func Count(d []int, t *big.Rat, strict bool) *big.Int {
	L, c := Weights(d)
	n := new(big.Int)
	for s, k := range c {
		r := new(big.Rat).SetFrac64(int64(s), int64(L))
		if cmp := r.Cmp(t); cmp < 0 || (cmp == 0 && !strict) {
			n.Add(n, k)
		}
	}
	return n
}

// endregion

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
