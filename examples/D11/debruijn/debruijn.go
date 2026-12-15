// Package debruijn holds the programs of D11, Chapter 11: the binary reflected Gray code, a de Bruijn sequence
// built from an Eulerian circuit, and the greedy method for Egyptian fractions. The text quotes the regions named
// reflect, in the function Gray, circuit, in the function DeBruijn, and greedy, in the function Egyptian.
package debruijn

import "math/big"

// Gray is the binary reflected Gray code of length d: a list of all 2^d words of d bits, each stored as an
// integer, in which two neighbours differ in one bit, and the last word differs from the first in one bit.
//
// The code of length d+1 is the code of length d, followed by the same list in reverse order with a 1 put in
// front (bit d) of each word. The two copies meet at a pair of words that differ only in bit d.
func Gray(d int) []uint64 {
	// region reflect
	code := []uint64{0}
	for i := 0; i < d; i++ {
		top := uint64(1) << i
		for j := len(code) - 1; j >= 0; j-- {
			code = append(code, code[j]|top)
		}
	}
	// endregion
	return code
}

// DeBruijn is a cyclic binary sequence of length 2^k in which each word of k bits appears exactly once as k
// cyclically consecutive bits. It needs k >= 1.
//
// The vertices of the graph are the words of k-1 bits. The word w has an arrow to the word made by dropping the
// first bit of w and adding a bit b at the end; the arrow carries the bit b. Each vertex has two arrows out and
// two arrows in, and the graph is connected, so it has an Eulerian circuit. Hierholzer's method finds one: walk
// along unused arrows until stuck, and when stuck, step back and put the arrow into the circuit. The bits on the
// arrows of the circuit, read in order, form the sequence.
func DeBruijn(k int) []byte {
	if k == 1 {
		return []byte{0, 1}
	}
	mask := uint64(1)<<(k-1) - 1
	// region circuit
	used := make([]int, mask+1) // used[v] is the number of arrows out of v already walked: 0, 1 or 2
	type step struct {
		v   uint64
		bit byte
	}
	stack := []step{{0, 0}}
	var out []byte
	for len(stack) > 0 {
		top := stack[len(stack)-1]
		if b := used[top.v]; b < 2 {
			used[top.v]++
			w := (top.v<<1 | uint64(b)) & mask
			stack = append(stack, step{w, byte(b)})
		} else {
			stack = stack[:len(stack)-1]
			if len(stack) > 0 {
				out = append(out, top.bit)
			}
		}
	}
	// endregion
	for i, j := 0, len(out)-1; i < j; i, j = i+1, j-1 {
		out[i], out[j] = out[j], out[i]
	}
	return out
}

// Egyptian writes the fraction p/q, with 0 < p/q < 1, as a sum of unit fractions with distinct denominators. It
// returns the denominators in increasing order.
//
// At each step take the largest unit fraction 1/n that is not more than the rest r, so n is the ceiling of 1/r,
// and subtract it. The numerator of the rest goes down at each step, so the method stops.
func Egyptian(p, q int64) []*big.Int {
	r := big.NewRat(p, q)
	var dens []*big.Int
	// region greedy
	for r.Sign() > 0 {
		a, b := r.Num(), r.Denom()
		n := new(big.Int).Add(b, new(big.Int).Sub(a, big.NewInt(1)))
		n.Quo(n, a) // n = ceil(b/a)
		dens = append(dens, n)
		r.Sub(r, new(big.Rat).SetFrac(big.NewInt(1), n))
	}
	// endregion
	return dens
}
