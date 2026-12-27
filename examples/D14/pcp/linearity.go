package pcp

import (
	"math/bits"
	"math/rand/v2"
)

// region linearity

// A function f from F_2^n to F_2 is a table with 2^n bits. The point x is the number with the binary
// digits x_1, x_2, ..., the lowest digit first. So the sum of two points is x ^ y.

// Rejections counts the pairs (x, y) for which the linearity test rejects f.
func Rejections(f []uint8) int {
	count := 0
	for x := range f {
		for y := range f {
			if f[x]^f[y] != f[x^y] {
				count++
			}
		}
	}
	return count
}

// Coefficients returns the sums of (-1)^(f(x) + alpha.x) over all x, one for each alpha. The sum for
// alpha is 2^n times the Fourier coefficient.
func Coefficients(f []uint8) []int {
	c := make([]int, len(f))
	for alpha := range c {
		for x, v := range f {
			c[alpha] += 1 - 2*(int(v)^bits.OnesCount(uint(alpha&x))&1)
		}
	}
	return c
}

// endregion linearity

// Distance is the least number of points at which f differs from a linear function.
func Distance(f []uint8) int {
	most := -len(f)
	for _, c := range Coefficients(f) {
		most = max(most, c)
	}
	return (len(f) - most) / 2
}

// Table is the table of the function f of n bits.
func Table(n int, f func(x int) int) []uint8 {
	t := make([]uint8, 1<<n)
	for x := range t {
		t[x] = uint8(f(x) & 1)
	}
	return t
}

// RandomTable has 2^n independent fair bits.
func RandomTable(n int, rng *rand.Rand) []uint8 {
	return Table(n, func(int) int { return rng.IntN(2) })
}
