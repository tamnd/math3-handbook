package counting

import (
	"math/big"
	"math/bits"
	"math/rand/v2"
)

// Term is a conjunction of literals: the bits of Pos are the variables that must be 1, the bits of
// Neg those that must be 0.
type Term struct{ Pos, Neg uint64 }

func (t Term) holds(a uint64) bool { return a&t.Pos == t.Pos && a&t.Neg == 0 }

// region karp-luby

// KarpLuby estimates the number of assignments of n <= 50 bits that fulfil at least one term. It
// takes 8 m e^2 samples for m terms, and the error is at most 1/e with probability at least 3/4.
func KarpLuby(n int, terms []Term, e int, rng *rand.Rand) float64 {
	var good []Term // the terms without a contradiction
	var size []uint64
	var all uint64 // the number of pairs (term, assignment that fulfils it)
	for _, t := range terms {
		if t.Pos&t.Neg == 0 {
			free := n - bits.OnesCount64(t.Pos|t.Neg)
			good, size = append(good, t), append(size, 1<<free)
			all += 1 << free
		}
	}
	if len(good) == 0 {
		return 0
	}
	box := uint64(1) << bits.Len64(all-1) // the least power of 2 that is at least all
	samples, hits := 8*len(good)*e*e, 0
	for range samples {
		z := rng.Uint64() & (box - 1)
		i := 0
		for i < len(good) && z >= size[i] {
			z -= size[i]
			i++
		}
		if i < len(good) && first(good, good[i].assignment(z)) == i {
			hits++
		}
	}
	return float64(box) * float64(hits) / float64(samples)
}

// endregion karp-luby

// assignment puts the bits of z on the variables that do not occur in the term.
func (t Term) assignment(z uint64) uint64 {
	a := t.Pos
	for j := range 64 {
		if (t.Pos|t.Neg)>>j&1 == 0 {
			a |= z & 1 << j
			z >>= 1
		}
	}
	return a
}

// first is the least index of a term that holds for a, or -1.
func first(terms []Term, a uint64) int {
	for i, t := range terms {
		if t.holds(a) {
			return i
		}
	}
	return -1
}

// CountDNF counts the assignments with inclusion and exclusion over the sets of terms.
func CountDNF(n int, terms []Term) *big.Int {
	total := new(big.Int)
	for s := uint64(1); s < 1<<len(terms); s++ {
		var all Term
		for i, t := range terms {
			if s>>i&1 == 1 {
				all.Pos |= t.Pos
				all.Neg |= t.Neg
			}
		}
		if all.Pos&all.Neg != 0 {
			continue
		}
		free := new(big.Int).Lsh(big.NewInt(1), uint(n-bits.OnesCount64(all.Pos|all.Neg)))
		if bits.OnesCount64(s)%2 == 0 {
			free.Neg(free)
		}
		total.Add(total, free)
	}
	return total
}
