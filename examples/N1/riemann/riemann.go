// Package riemann holds lower, upper and Riemann sums in exact rational arithmetic, an example of N1 Chapter 10.
package riemann

import "math/big"

// Func is a function from rationals to rationals, such as x -> x*x.
type Func func(x *big.Rat) *big.Rat

// point returns a + k(b - a)/n, the k-th point of the partition of [a, b] into n equal pieces.
func point(a, b *big.Rat, n, k int) *big.Rat {
	x := new(big.Rat).Sub(b, a)
	x.Mul(x, big.NewRat(int64(k), int64(n)))
	return x.Add(x, a)
}

// MonotoneSums returns the lower and the upper sum of an increasing function f
// for the partition of [a, b] into n equal pieces. On each piece the infimum of
// an increasing function is its value at the left end, and the supremum its
// value at the right end.
func MonotoneSums(f Func, a, b *big.Rat, n int) (lower, upper *big.Rat) {
	// region sums
	h := new(big.Rat).Sub(b, a)
	h.Quo(h, big.NewRat(int64(n), 1)) // the width of each piece
	lower, upper = new(big.Rat), new(big.Rat)
	for k := 1; k <= n; k++ {
		lower.Add(lower, f(point(a, b, n, k-1))) // m_k = f(x_{k-1})
		upper.Add(upper, f(point(a, b, n, k)))   // M_k = f(x_k)
	}
	lower.Mul(lower, h)
	upper.Mul(upper, h)
	return lower, upper
	// endregion
}

// TaggedSum returns the Riemann sum of f for the partition of [a, b] into n
// equal pieces, with the tag of each piece at the fraction theta of the piece:
// theta = 0 gives the left ends, 1 the right ends and 1/2 the midpoints.
func TaggedSum(f Func, a, b *big.Rat, n int, theta *big.Rat) *big.Rat {
	h := new(big.Rat).Sub(b, a)
	h.Quo(h, big.NewRat(int64(n), 1))
	s := new(big.Rat)
	for k := 1; k <= n; k++ {
		t := new(big.Rat).Mul(theta, h)
		t.Add(t, point(a, b, n, k-1))
		s.Add(s, f(t))
	}
	return s.Mul(s, h)
}

// Square is the function x -> x*x.
func Square(x *big.Rat) *big.Rat {
	return new(big.Rat).Mul(x, x)
}
