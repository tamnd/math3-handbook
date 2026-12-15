// Package rsa is a toy RSA, for Chapter 11 of T1: keys from primes found by
// the Miller-Rabin test, encryption, and decryption with one power modulo N
// or with two half-size powers and the Chinese remainder theorem. It has no
// padding, so it is not safe for real use; use crypto/rsa for that.
package rsa

import (
	"math/big"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/T1/primality"
)

// Key is an RSA key. The public key is (N, E). The private key is D, with
// the primes P, Q and the numbers for decryption by the Chinese remainder
// theorem: DP = D mod (P - 1), DQ = D mod (Q - 1) and QInv = Q^(-1) mod P.
type Key struct {
	N, E, D, P, Q, DP, DQ, QInv *big.Int
}

// region keys

// randomPrime returns a random prime of exactly bits bits that is not
// ≡ 1 (mod e), found by the Miller-Rabin test with 32 random bases.
func randomPrime(bits int, e *big.Int, rnd *rand.Rand) *big.Int {
	top := new(big.Int).Lsh(big.NewInt(1), uint(bits-1))
	r := new(big.Int)
	for {
		p := new(big.Int).Rand(rnd, top)
		p.Add(p, top).SetBit(p, 0, 1) // 2^(bits-1) <= p < 2^bits, p odd
		if r.Mod(p, e).Cmp(big.NewInt(1)) != 0 && primality.ProbablyPrime(p, 32, rnd) {
			return p
		}
	}
}

// GenerateKey returns a key with N = PQ of about bits bits and E = 65537.
func GenerateKey(bits int, rnd *rand.Rand) *Key {
	one := big.NewInt(1)
	e := big.NewInt(65537)
	p := randomPrime(bits/2, e, rnd)
	q := randomPrime(bits-bits/2, e, rnd)
	for p.Cmp(q) == 0 {
		q = randomPrime(bits-bits/2, e, rnd)
	}
	p1 := new(big.Int).Sub(p, one)
	q1 := new(big.Int).Sub(q, one)
	phi := new(big.Int).Mul(p1, q1)
	return &Key{
		N:    new(big.Int).Mul(p, q),
		E:    e,
		D:    new(big.Int).ModInverse(e, phi), // gcd(e, phi) = 1, since e is prime
		P:    p,
		Q:    q,
		DP:   new(big.Int).ModInverse(e, p1),
		DQ:   new(big.Int).ModInverse(e, q1),
		QInv: new(big.Int).ModInverse(q, p),
	}
}

// endregion

// Encrypt returns m^E mod N, for 0 <= m < N.
func (k *Key) Encrypt(m *big.Int) *big.Int {
	return new(big.Int).Exp(m, k.E, k.N)
}

// Decrypt returns c^D mod N, with one power modulo N.
func (k *Key) Decrypt(c *big.Int) *big.Int {
	return new(big.Int).Exp(c, k.D, k.N)
}

// region crt

// DecryptCRT returns c^D mod N with two powers of half the size:
// m1 = c^DP mod P and m2 = c^DQ mod Q. Garner's form of the Chinese
// remainder theorem joins them: m = m2 + Q h with h = QInv (m1 - m2) mod P.
func (k *Key) DecryptCRT(c *big.Int) *big.Int {
	m1 := new(big.Int).Exp(c, k.DP, k.P)
	m2 := new(big.Int).Exp(c, k.DQ, k.Q)
	h := new(big.Int).Sub(m1, m2)
	h.Mul(h, k.QInv).Mod(h, k.P)
	return h.Mul(h, k.Q).Add(h, m2)
}

// endregion
