// Package rsa holds the programs of C9 Chapter 5: textbook RSA with the
// running key, the factors from a pair of exponents (alg:rsac-factor-from-d),
// the cube root of a broadcast message, Wiener's attack (alg:rsac-wiener),
// square roots modulo pq and the Goldwasser-Micali scheme, the quadratic sieve
// (alg:rsac-quadratic-sieve), factoring with an order
// (alg:rsac-order-factoring) and Bleichenbacher's narrowing of an interval
// against a local oracle for PKCS #1 v1.5 padding
// (alg:rsac-bleichenbacher). Textbook RSA is not secure, and the keys here are
// toys. For real data use the package crypto/rsa of the Go standard library.
package rsa

import (
	"math/big"
	"math/rand"
)

var (
	zero = big.NewInt(0)
	one  = big.NewInt(1)
	two  = big.NewInt(2)
)

// Key is an RSA key: the public part (N, E) and the secret exponent D.
type Key struct {
	N, E, D *big.Int
}

// RunningKey returns the running key of the chapter: N = 1019 * 1013 =
// 1032247, e = 3 and d = 171703, the inverse of 3 modulo lambda_C(N) = 515108.
func RunningKey() Key {
	return Key{N: big.NewInt(1032247), E: big.NewInt(3), D: big.NewInt(171703)}
}

// Encrypt returns m^e mod N, the textbook encryption.
func (k Key) Encrypt(m *big.Int) *big.Int {
	return new(big.Int).Exp(m, k.E, k.N)
}

// Decrypt returns c^d mod N.
func (k Key) Decrypt(c *big.Int) *big.Int {
	return new(big.Int).Exp(c, k.D, k.N)
}

// DecryptCRT decrypts with two half-size powers, from the factors p and q.
func DecryptCRT(c, d, p, q *big.Int) *big.Int {
	pm1 := new(big.Int).Sub(p, one)
	qm1 := new(big.Int).Sub(q, one)
	dp := new(big.Int).Mod(d, pm1)
	dq := new(big.Int).Mod(d, qm1)
	qInv := new(big.Int).ModInverse(q, p)
	m1 := new(big.Int).Exp(c, dp, p)
	m2 := new(big.Int).Exp(c, dq, q)
	h := new(big.Int).Sub(m1, m2)
	h.Mul(h, qInv).Mod(h, p)
	return h.Mul(h, q).Add(h, m2)
}

// region factor-from-d

// FactorFromD returns the factors of N = pq from exponents e and d with
// ed = 1 modulo lambda_C(N). Each round draws a and looks for a square root of
// 1 other than 1 and N - 1 in the chain a^t, a^(2t), ..., a^(2^s t). A round
// fails with probability at most 1/2, so rounds bounds the failure probability.
func FactorFromD(N, e, d *big.Int, rng *rand.Rand, rounds int) (p, q *big.Int, ok bool) {
	t := new(big.Int).Mul(e, d)
	t.Sub(t, one)
	s := 0
	for t.Bit(0) == 0 {
		t.Rsh(t, 1)
		s++
	}
	nm1 := new(big.Int).Sub(N, one)
	span := new(big.Int).Sub(N, big.NewInt(3)) // a in {2, ..., N - 2}
	for r := 0; r < rounds; r++ {
		a := new(big.Int).Rand(rng, span)
		a.Add(a, two)
		g := new(big.Int).GCD(nil, nil, a, N)
		if g.Cmp(one) > 0 {
			return g, new(big.Int).Div(N, g), true
		}
		x := new(big.Int).Exp(a, t, N)
		for i := 1; i <= s; i++ {
			y := new(big.Int).Mul(x, x)
			y.Mod(y, N)
			if y.Cmp(one) == 0 && x.Cmp(one) != 0 && x.Cmp(nm1) != 0 {
				g.GCD(nil, nil, new(big.Int).Sub(x, one), N)
				return g, new(big.Int).Div(N, g), true
			}
			x = y
		}
	}
	return nil, nil, false
}

// endregion

// CRT returns the x with 0 <= x < M = N_1 ... N_k and x = c_i mod N_i, for
// pairwise coprime moduli, together with M.
func CRT(cs, ns []*big.Int) (x, M *big.Int) {
	x = new(big.Int).Set(cs[0])
	M = new(big.Int).Set(ns[0])
	for i := 1; i < len(cs); i++ {
		v := new(big.Int).Sub(cs[i], x)
		v.Mul(v, new(big.Int).ModInverse(M, ns[i]))
		v.Mod(v, ns[i])
		x.Add(x, v.Mul(v, M))
		M.Mul(M, ns[i])
	}
	return x, M
}

// Root returns the integer k-th root of x >= 0, rounded down.
func Root(x *big.Int, k int) *big.Int {
	if x.Sign() == 0 {
		return new(big.Int)
	}
	// Newton's method from a power of 2 above the root.
	kb := big.NewInt(int64(k))
	r := new(big.Int).Lsh(one, uint(x.BitLen()/k+1))
	for {
		// s = ((k-1) r + x / r^(k-1)) / k
		rk1 := new(big.Int).Exp(r, big.NewInt(int64(k-1)), nil)
		s := new(big.Int).Div(x, rk1)
		s.Add(s, new(big.Int).Mul(big.NewInt(int64(k-1)), r))
		s.Div(s, kb)
		if s.Cmp(r) >= 0 {
			return r
		}
		r = s
	}
}

// Broadcast recovers m from the ciphertexts c_i = m^e mod N_i of one message
// sent to e users with pairwise coprime moduli and m < min N_i. It returns
// false if the residue modulo the product is not an exact e-th power.
func Broadcast(cs, ns []*big.Int, e int) (*big.Int, bool) {
	x, _ := CRT(cs, ns)
	m := Root(x, e)
	if new(big.Int).Exp(m, big.NewInt(int64(e)), nil).Cmp(x) != 0 {
		return nil, false
	}
	return m, true
}
