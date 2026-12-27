package counting

import (
	"math/big"
	"math/rand/v2"
)

// region equations

// Equations draws k random linear equations modulo 2 for n bits. Each one is a pair of a mask and
// a bit: the sum of the bits of y under the mask must be equal to the bit.
func Equations(n, k int, rng *rand.Rand) [][2]uint64 {
	eq := make([][2]uint64, k)
	for i := range eq {
		eq[i] = [2]uint64{rng.Uint64() & (1<<n - 1), rng.Uint64() & 1}
	}
	return eq
}

// Survivors returns the words of the set that fulfil all equations.
func Survivors(set []uint64, eq [][2]uint64) []uint64 {
	var left []uint64
	for _, y := range set {
		if fulfils(y, eq) {
			left = append(left, y)
		}
	}
	return left
}

// endregion equations

func fulfils(y uint64, eq [][2]uint64) bool {
	for _, e := range eq {
		if parity(y&e[0]) != e[1] {
			return false
		}
	}
	return true
}

func parity(x uint64) uint64 {
	var p uint64
	for ; x > 0; x &= x - 1 {
		p ^= 1
	}
	return p
}

// OneSurvivor is the exact probability that k random equations for n bits leave exactly one word of
// the set. For each set of solutions, a coset of a linear space with 2^d points, it counts the ways
// to get it: 2^(-k) for the right sides, times the number of k x (n-d) matrices of rank n-d.
func OneSurvivor(n, k int, set []uint64) *big.Rat {
	in := make([]bool, 1<<n)
	for _, y := range set {
		in[y] = true
	}
	sum := new(big.Rat)
	spaces(n, func(basis []uint64) {
		d := len(basis)
		if n-d > k {
			return
		}
		ways := big.NewInt(1)
		for i := range n - d {
			ways.Mul(ways, big.NewInt(1<<k-1<<i))
		}
		p := new(big.Rat).SetFrac(ways, new(big.Int).Lsh(big.NewInt(1), uint(k*n+k)))
		seen := make([]bool, 1<<n)
		for y := range uint64(1 << n) {
			if seen[y] {
				continue
			}
			count := 0
			for c := range uint64(1 << d) {
				z := y
				for i, b := range basis {
					if c>>i&1 == 1 {
						z ^= b
					}
				}
				seen[z] = true
				if in[z] {
					count++
				}
			}
			if count == 1 {
				sum.Add(sum, p)
			}
		}
	})
	return sum
}

// spaces calls f with a basis in reduced form of each linear subspace of the words of n bits.
func spaces(n int, f func(basis []uint64)) {
	var grow func(top int, basis []uint64)
	grow = func(top int, basis []uint64) {
		// The leading bits fall. All vectors have the bit 0 at the leading bits of the others.
		if top < 0 {
			f(basis)
			return
		}
		grow(top-1, basis) // no vector has the leading bit top, so it is free below a higher one
		for low := range uint64(1 << top) {
			v := uint64(1)<<top | low
			next := make([]uint64, 0, len(basis)+1)
			ok := true
			for _, b := range basis {
				if b>>top&1 == 1 {
					ok = false
				}
				next = append(next, b)
			}
			if ok {
				grow(top-1, append(next, v))
			}
		}
	}
	grow(n-1, nil)
}
