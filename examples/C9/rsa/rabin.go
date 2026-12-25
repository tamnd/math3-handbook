package rsa

import "math/big"

// SqrtPrime returns a square root of a square c modulo a prime p = 3 mod 4,
// namely c^((p+1)/4) mod p.
func SqrtPrime(c, p *big.Int) *big.Int {
	k := new(big.Int).Add(p, one)
	k.Rsh(k, 2)
	return new(big.Int).Exp(c, k, p)
}

// RabinRoots returns the four square roots of c modulo N = pq, for primes
// p, q = 3 mod 4 and c a square modulo N that is a unit. The roots are
// sorted.
func RabinRoots(c, p, q *big.Int) [4]*big.Int {
	N := new(big.Int).Mul(p, q)
	rp := SqrtPrime(new(big.Int).Mod(c, p), p)
	rq := SqrtPrime(new(big.Int).Mod(c, q), q)
	var out [4]*big.Int
	i := 0
	for _, a := range []*big.Int{rp, new(big.Int).Sub(p, rp)} {
		for _, b := range []*big.Int{rq, new(big.Int).Sub(q, rq)} {
			x, _ := CRT([]*big.Int{a, b}, []*big.Int{p, q})
			out[i] = x.Mod(x, N)
			i++
		}
	}
	// Sort the four roots.
	for a := 0; a < 4; a++ {
		for b := a + 1; b < 4; b++ {
			if out[b].Cmp(out[a]) < 0 {
				out[a], out[b] = out[b], out[a]
			}
		}
	}
	return out
}

// GMEncrypt encrypts the bit b in the Goldwasser-Micali scheme with the public
// key (N, z), where z is a nonsquare of Jacobi symbol 1, and the random unit
// x: it returns z^b x^2 mod N.
func GMEncrypt(N, z, x *big.Int, b uint) *big.Int {
	c := new(big.Int).Mul(x, x)
	if b == 1 {
		c.Mul(c, z)
	}
	return c.Mod(c, N)
}

// GMDecrypt returns 0 if c is a square modulo the prime p and 1 if not, by
// Euler's criterion c^((p-1)/2) mod p.
func GMDecrypt(c, p *big.Int) uint {
	k := new(big.Int).Sub(p, one)
	k.Rsh(k, 1)
	if new(big.Int).Exp(c, k, p).Cmp(one) == 0 {
		return 0
	}
	return 1
}
