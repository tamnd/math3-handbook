// Package rsa is a toy version of RSA with small numbers, for Section 9.7 of
// F1 Proofs.
//
// Warning: this package is for learning only. Real RSA uses primes with
// hundreds of digits, adds random padding to each message, and needs care
// against attacks on the code itself. Never use this package to protect data.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package rsa

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/F1/modpow"
)

// Key is a toy RSA key: the public part is (N, E), and D is the secret.
type Key struct {
	N, E, D uint64
}

// inverse returns the d with 0 <= d < n and e*d = 1 mod n, if gcd(e, n) = 1.
func inverse(e, n uint64) (uint64, bool) {
	a, b := int64(e%n), int64(n)
	x0, x1 := int64(1), int64(0)
	for b != 0 {
		q := a / b
		a, b = b, a-q*b
		x0, x1 = x1, x0-q*x1
	}
	if a != 1 {
		return 0, false
	}
	d := x0 % int64(n)
	if d < 0 {
		d += int64(n)
	}
	return uint64(d), true
}

// region keygen

// NewKey makes a key from two different primes p and q and an exponent e. The
// secret exponent d is the inverse of e modulo (p-1)(q-1), so e must be
// coprime to (p-1)(q-1). NewKey does not check that p and q are prime.
func NewKey(p, q, e uint64) (Key, error) {
	phi := (p - 1) * (q - 1)
	d, ok := inverse(e, phi)
	if !ok {
		return Key{}, errors.New("rsa: e has no inverse modulo (p-1)(q-1)")
	}
	return Key{N: p * q, E: e, D: d}, nil
}

// endregion

// region crypt

// Encrypt turns a message 0 <= m < N into m^E mod N. Anyone can do this.
func (k Key) Encrypt(m uint64) uint64 { return modpow.Pow(m, k.E, k.N) }

// Decrypt turns c back into c^D mod N. Only the owner of D can do this.
func (k Key) Decrypt(c uint64) uint64 { return modpow.Pow(c, k.D, k.N) }

// endregion
