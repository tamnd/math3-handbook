package quantum

import (
	"math/bits"
	"math/rand/v2"
)

// region simon

// Round is one round of Simon's algorithm for f on words of n bits: a random word y with an even
// number of common ones with the hidden word s.
func Round(n int, f func(uint64) uint64, rng *rand.Rand) uint64 {
	psi := Basis(2*n, 0)
	for q := range n {
		psi.Hadamard(q)
	}
	psi.Query(n, f)
	for q := range n {
		psi.Hadamard(q)
	}
	return psi.Measure(rng) & (1<<n - 1)
}

// Simon runs k rounds. It returns the only nonzero word that fulfils all equations y.s = 0 if the
// rank is n-1, and 0 otherwise. The second value is the rank.
func Simon(n, k int, f func(uint64) uint64, rng *rand.Rand) (s uint64, rank int) {
	row := make([]uint64, n) // row[i] is 0 or has its highest bit at the place i
	for range k {
		y := Round(n, f, rng)
		for i := n - 1; i >= 0 && y != 0; i-- {
			if y>>i&1 == 1 {
				if row[i] == 0 {
					row[i] = y
					rank++
				}
				y ^= row[i]
			}
		}
	}
	if rank != n-1 {
		return 0, rank
	}
	for i := range n { // the place without a row is the free bit of s
		if row[i] == 0 || bits.OnesCount64(row[i]&s)%2 == 1 {
			s |= 1 << i
		}
	}
	return s, rank
}

// endregion simon

// Hidden returns a function on words of n bits with f(x) = f(x') exactly if x' is x or x xor s.
func Hidden(n int, s uint64, rng *rand.Rand) func(uint64) uint64 {
	p := rng.Perm(1 << n)
	return func(x uint64) uint64 { return uint64(p[min(x, x^s)]) }
}

// Birthday is the probability that q different random questions find two words with the same value,
// if f is as in Simon's problem with a hidden word that is not 0.
func Birthday(n, q int) float64 {
	miss := 1.0
	for i := range q {
		miss *= 1 - float64(i)/(float64(int(1)<<n)-float64(i))
	}
	return 1 - miss
}
