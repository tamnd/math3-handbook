// Package zkproofs holds the programs of C9 Chapter 9: the proof for graph
// isomorphism and its simulator (alg:zkpf-isomorphism), the proof for
// 3-colorings with boxes (alg:zkpf-coloring), the split challenge of a proof
// for one of two statements (alg:zkpf-or) with a vote as example, and the
// folding argument for an inner product (alg:zkpf-inner-product).
//
// The group is the running group of the book: the squares modulo P = 2039,
// of prime order Q = 1019, with generator G = 4. Its discrete logarithms take
// a moment to compute, so nothing here protects anything. For real proofs use
// a library that was written and reviewed for that purpose.
package zkproofs

import (
	"crypto/sha256"
	"encoding/binary"
	"math/rand/v2"
)

// The running group: P = 2Q + 1, and G = 4 has prime order Q.
const (
	P int64 = 2039
	Q int64 = 1019
	G int64 = 4
)

// Mod returns x modulo m in the range 0 to m - 1.
func Mod(x, m int64) int64 {
	x %= m
	if x < 0 {
		x += m
	}
	return x
}

// Exp returns b^e modulo P, for any integer e; a negative e uses the order Q.
func Exp(b, e int64) int64 {
	e = Mod(e, Q)
	r, b := int64(1), Mod(b, P)
	for e > 0 {
		if e&1 == 1 {
			r = r * b % P
		}
		b = b * b % P
		e >>= 1
	}
	return r
}

// Mul returns the product of the arguments modulo P.
func Mul(xs ...int64) int64 {
	r := int64(1)
	for _, x := range xs {
		r = r * Mod(x, P) % P
	}
	return r
}

// Inv returns the inverse of x modulo m, for a prime m.
func Inv(x, m int64) int64 {
	r, b, e := int64(1), Mod(x, m), m-2
	for e > 0 {
		if e&1 == 1 {
			r = r * b % m
		}
		b = b * b % m
		e >>= 1
	}
	return r
}

// Log returns the discrete logarithm of y to the base G by search. Only a
// group this small allows it.
func Log(y int64) int64 {
	x := int64(1)
	for k := int64(0); k < Q; k++ {
		if x == y {
			return k
		}
		x = x * G % P
	}
	return -1
}

// Hash maps a list of numbers to a number modulo Q with SHA-256. It plays
// the random oracle of Section 9.6 in the toy examples.
func Hash(xs ...int64) int64 {
	h := sha256.New()
	var buf [8]byte
	for _, x := range xs {
		binary.BigEndian.PutUint64(buf[:], uint64(x))
		h.Write(buf[:])
	}
	s := h.Sum(nil)
	return int64(binary.BigEndian.Uint64(s[:8]) % uint64(Q))
}

// NewRand returns a generator of random numbers with a fixed seed, so that
// every run prints the same numbers.
func NewRand(seed uint64) *rand.Rand {
	return rand.New(rand.NewPCG(seed, 9))
}
