package arith

// Mertens returns M(n), the sum of mu(m) for m <= n.
func Mertens(n int) int {
	s := 0
	Blocks(n, 1<<16, func(b *Block) {
		for _, v := range b.Mu {
			s += v
		}
	})
	return s
}

// Squarefree returns the number of squarefree integers in 1..n, by the sum of
// mu(d) times the number of multiples of d^2.
func Squarefree(n int) int {
	s := 0
	Blocks(isqrt(n), 1<<16, func(b *Block) {
		for i, v := range b.Mu {
			d := b.Lo + i
			s += v * (n / (d * d))
		}
	})
	return s
}

// region hyperbola

// ConvolutionSum returns the sum of (f * g)(m) for m <= n by the hyperbola
// method with the cut at y, for 1 <= y <= n. The functions sumF and sumG
// return the sums of f and of g up to an integer.
func ConvolutionSum(n, y int, f, g, sumF, sumG func(int) int) int {
	z := n / y
	s := -sumF(y) * sumG(z)
	for a := 1; a <= y; a++ {
		s += f(a) * sumG(n/a)
	}
	for b := 1; b <= z; b++ {
		s += g(b) * sumF(n/b)
	}
	return s
}

// endregion

// DivisorSum returns the sum of tau(m) for m <= n.
func DivisorSum(n int) int {
	one := func(int) int { return 1 }
	id := func(m int) int { return m }
	return ConvolutionSum(n, isqrt(n), one, one, id, id)
}

// CirclePoints returns the number of pairs (a, b) of integers with
// a^2 + b^2 <= n. The pair (0, 0) counts.
func CirclePoints(n int) int {
	r := isqrt(n)
	s := 0
	for a := -r; a <= r; a++ {
		s += 2*isqrt(n-a*a) + 1
	}
	return s
}
