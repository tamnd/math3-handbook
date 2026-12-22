// Package prng holds the programs of C9 Chapter 2: the prediction of a shift
// register by linear algebra, the decoder of Goldreich and Levin
// (alg:owfn-goldreich-levin), the Blum-Blum-Shub generator (alg:owfn-bbs), the
// tree of Goldreich, Goldwasser and Micali with SHA-256 as a model of a
// generator (alg:owfn-ggm), and Feistel networks with the attacks on two and
// three rounds (alg:owfn-feistel). The parameters here are toys. For real data
// use the package crypto and its subpackages of the Go standard library.
package prng

import (
	"crypto/sha256"
	"math/bits"
	"sort"
)

// Register returns the first count output bits of the shift register whose
// output satisfies z[k+n] = c[0]z[k] + ... + c[n-1]z[k+n-1] modulo 2, from the
// first n outputs start.
func Register(c, start []int, count int) []int {
	z := append([]int(nil), start...)
	for k := 0; len(z) < count; k++ {
		sum := 0
		for i, a := range c {
			sum ^= a & z[k+i]
		}
		z = append(z, sum)
	}
	return z[:count]
}

// Recover solves the n equations z[k+n] = c[0]z[k] + ... + c[n-1]z[k+n-1],
// for k = 0, ..., n-1, modulo 2. It returns one solution c, with 0 for each
// free unknown, and false when there is none.
func Recover(z []int, n int) ([]int, bool) {
	rows := make([][]int, n)
	for k := range rows {
		rows[k] = append([]int(nil), z[k:k+n+1]...)
	}
	c := make([]int, n)
	pivot := []int{} // pivot[r] is the column of the leading 1 of row r
	for col := 0; col < n; col++ {
		r := len(pivot)
		p := r
		for p < n && rows[p][col] == 0 {
			p++
		}
		if p == n {
			continue
		}
		rows[r], rows[p] = rows[p], rows[r]
		for i := range rows {
			if i != r && rows[i][col] == 1 {
				for j := range rows[i] {
					rows[i][j] ^= rows[r][j]
				}
			}
		}
		pivot = append(pivot, col)
	}
	for r := range rows {
		if r < len(pivot) {
			c[pivot[r]] = rows[r][n]
		} else if rows[r][n] == 1 {
			return nil, false
		}
	}
	return c, true
}

// Randu returns the states x[1], ..., x[count] of the generator RANDU,
// x[k+1] = 65539 x[k] modulo 2^31, from the odd seed x[0].
func Randu(seed uint64, count int) []uint64 {
	x := make([]uint64, count)
	for i := range x {
		seed = 65539 * seed % (1 << 31)
		x[i] = seed
	}
	return x
}

// Dot is the inner product of two words modulo 2.
func Dot(x, r uint32) int { return bits.OnesCount32(x&r) & 1 }

// region decode

// Decode looks for a word x of n bits that passes check. The oracle guesses
// Dot(x, r) for a word r, and it is right for more than half of the words r.
// sample holds l random words. It returns false when no candidate passes.
func Decode(n int, sample []uint32, oracle func(r uint32) int, check func(x uint32) bool) (uint32, bool) {
	l := len(sample)
	point := make([]uint32, 1<<l) // point[J] is the sum of the samples in J
	for J := 1; J < 1<<l; J++ {
		low := bits.TrailingZeros(uint(J))
		point[J] = point[J&(J-1)] ^ sample[low]
	}
	answer := make([]uint32, 1<<l) // bit i of answer[J]: the oracle at point[J] + e_i
	for J := 1; J < 1<<l; J++ {
		for i := 0; i < n; i++ {
			answer[J] |= uint32(oracle(point[J]^1<<i)) << i
		}
	}
	for s := uint32(0); s < 1<<l; s++ { // bit j of s: the guess for Dot(x, sample[j])
		x := uint32(0)
		for i := 0; i < n; i++ {
			ones := 0
			for J := 1; J < 1<<l; J++ {
				ones += Dot(s, uint32(J)) ^ int(answer[J]>>i&1)
			}
			if 2*ones > 1<<l-1 {
				x |= 1 << i
			}
		}
		if check(x) {
			return x, true
		}
	}
	return 0, false
}

// endregion

// Votes counts, for the right guess of the l bits, how many of the 2^l - 1
// votes for bit i of x are right.
func Votes(n int, sample []uint32, oracle func(r uint32) int, x uint32) []int {
	right := make([]int, n)
	for J := uint32(1); J < 1<<len(sample); J++ {
		p := uint32(0)
		for j, r := range sample {
			if J>>j&1 == 1 {
				p ^= r
			}
		}
		for i := range right {
			if oracle(p^1<<i)^Dot(x, p) == int(x>>i&1) {
				right[i]++
			}
		}
	}
	return right
}

// Liar returns an oracle for the hidden word x of 8 bits that is wrong for
// exactly wrong of the 256 words r: those whose SHA-256 value comes first.
func Liar(x uint32, wrong int) func(r uint32) int {
	key := make([]string, 256)
	for r := range key {
		h := sha256.Sum256([]byte{byte(r)})
		key[r] = string(h[:])
	}
	order := make([]int, 256)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(a, b int) bool { return key[order[a]] < key[order[b]] })
	var lies [256]int
	for _, r := range order[:wrong] {
		lies[r] = 1
	}
	return func(r uint32) int { return Dot(x, r) ^ lies[r] }
}

// region bbs

// BBS returns the first count bits of the Blum-Blum-Shub generator
// modulo n: the low bits of s, s^2, s^4, ..., where s is the square of
// the seed.
func BBS(n, seed uint64, count int) []int {
	s := seed * seed % n
	out := make([]int, count)
	for i := range out {
		out[i] = int(s & 1)
		s = s * s % n
	}
	return out
}

// endregion

// StatePeriod returns the least p >= 1 with s[p] = s[0] for the states of BBS.
func StatePeriod(n, seed uint64) int {
	first := seed * seed % n
	s := first * first % n
	p := 1
	for ; s != first; p++ {
		s = s * s % n
	}
	return p
}

// BitPeriod returns the least period of the bits, given that the states have
// the period p: the least divisor d of p with out[i+d] = out[i] for all i.
func BitPeriod(n, seed uint64, p int) int {
	out := BBS(n, seed, 2*p)
	for d := 1; d < p; d++ {
		if p%d != 0 {
			continue
		}
		ok := true
		for i := 0; i < p && ok; i++ {
			ok = out[i] == out[i+d]
		}
		if ok {
			return d
		}
	}
	return p
}

// region ggm

// Double is a model of a generator: 32 bytes in, 64 bytes out.
func Double(s [32]byte) (left, right [32]byte) {
	left = sha256.Sum256(append([]byte{0}, s[:]...))
	right = sha256.Sum256(append([]byte{1}, s[:]...))
	return left, right
}

// GGM walks down the tree from the root k: left for a bit 0 of x and
// right for a bit 1. All words x of one key must have the same length.
func GGM(k [32]byte, x []int) [32]byte {
	for _, b := range x {
		left, right := Double(k)
		if k = left; b == 1 {
			k = right
		}
	}
	return k
}

// endregion

// Small is a toy generator for the example with the tree: one byte in, the
// first two bytes of its SHA-256 value out.
func Small(s byte) (left, right byte) {
	h := sha256.Sum256([]byte{s})
	return h[0], h[1]
}

// region feistel

// Round is a function on half blocks. It need not be a bijection.
type Round func(uint64) uint64

// Feistel sends the block (l, r) through the rounds in order.
func Feistel(f []Round, l, r uint64) (uint64, uint64) {
	for _, g := range f {
		l, r = r, l^g(r)
	}
	return l, r
}

// Unfeistel undoes Feistel: the same rounds, from the last to the first.
func Unfeistel(f []Round, l, r uint64) (uint64, uint64) {
	for i := len(f) - 1; i >= 0; i-- {
		l, r = r^f[i](l), l
	}
	return l, r
}

// endregion

// Blocks is a permutation of blocks with two halves, as an oracle.
type Blocks func(l, r uint64) (uint64, uint64)

// TwoRounds asks two queries and reports whether the oracle looks like two
// Feistel rounds.
func TwoRounds(e Blocks) bool {
	a, _ := e(0, 0)
	b, _ := e(1, 0)
	return a^b == 1
}

// ThreeRounds asks two queries and one inverse query, and reports whether the
// oracle looks like three Feistel rounds.
func ThreeRounds(e, inv Blocks) bool {
	y, _ := e(0, 0)
	y1, z1 := e(1, 0)
	_, r := inv(y1, z1^1)
	return r == y^y1
}
