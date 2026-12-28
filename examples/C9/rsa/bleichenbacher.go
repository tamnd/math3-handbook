package rsa

import (
	"math"
	"math/big"
	"math/rand"
)

// PadPKCS1 returns the block 00 02 PS 00 m of k bytes, read as a number.
// PS has k - len(m) - 3 bytes, none of them 0. PKCS #1 v1.5 asks for at least
// 8 of them, so m has at most k - 11 bytes.
func PadPKCS1(m []byte, k int, rng *rand.Rand) *big.Int {
	if len(m) > k-11 {
		panic("rsa: the message is too long")
	}
	block := make([]byte, k)
	block[1] = 2
	for i := 2; i < k-len(m)-1; i++ {
		block[i] = byte(1 + rng.Intn(255))
	}
	copy(block[k-len(m):], m)
	return new(big.Int).SetBytes(block)
}

// Conforming reports whether c^d mod N, as a block of as many bytes as N, has
// the form 00 02 PS 00 m with at least 8 nonzero bytes in PS. It is the local
// oracle of the toy run: a decryptor that tells this one bit.
func (k Key) Conforming(c *big.Int) bool {
	block := k.Decrypt(c).FillBytes(make([]byte, (k.N.BitLen()+7)/8))
	if block[0] != 0 || block[1] != 2 {
		return false
	}
	for i := 2; i < len(block); i++ {
		if block[i] == 0 {
			return i >= 10
		}
	}
	return false
}

// Interval is the set of the integers a, a + 1, ..., b.
type Interval struct {
	A, B *big.Int
}

// Log2Size returns log2 of the number of integers in the disjoint intervals.
func Log2Size(M []Interval) float64 {
	n := new(big.Int)
	for _, v := range M {
		n.Add(n, new(big.Int).Sub(v.B, v.A))
		n.Add(n, one)
	}
	x := new(big.Float)
	exp := new(big.Float).SetInt(n).MantExp(x) // n = x * 2^exp
	f, _ := x.Float64()
	return float64(exp) + math.Log2(f)
}

// region bleichenbacher

// floorDiv and ceilDiv divide by y > 0 and round down and up.
func floorDiv(x, y *big.Int) *big.Int { return new(big.Int).Div(x, y) }

func ceilDiv(x, y *big.Int) *big.Int {
	q := new(big.Int).Add(x, y)
	return q.Div(q.Sub(q, one), y)
}

// narrow is step 3: the parts of the intervals of M that are still possible
// when m s mod N lies in {2B, ..., 3B - 1}. The result is a list of disjoint
// intervals in increasing order.
func narrow(M []Interval, s, N, B2, B3 *big.Int) []Interval {
	top := new(big.Int).Sub(B3, one)
	var out []Interval
	for _, v := range M {
		rlo := ceilDiv(new(big.Int).Sub(new(big.Int).Mul(v.A, s), top), N)
		rhi := floorDiv(new(big.Int).Sub(new(big.Int).Mul(v.B, s), B2), N)
		for r := rlo; r.Cmp(rhi) <= 0; r.Add(r, one) {
			rN := new(big.Int).Mul(r, N)
			a := ceilDiv(new(big.Int).Add(B2, rN), s)
			b := floorDiv(new(big.Int).Add(top, rN), s)
			if a.Cmp(v.A) < 0 {
				a = v.A
			}
			if b.Cmp(v.B) > 0 {
				b = v.B
			}
			// For r in increasing order the new intervals do not overlap.
			if a.Cmp(b) <= 0 {
				out = append(out, Interval{a, b})
			}
		}
	}
	return out
}

// Bleichenbacher runs alg:rsac-bleichenbacher on the public key (N, e) and a
// ciphertext c. It returns c^d mod N and learns about the secret key only the
// answers of the oracle. After each step 3 it calls trace with the number i,
// the factor s_i and the set M_i.
func Bleichenbacher(N, e, c *big.Int, oracle func(*big.Int) bool, rng *rand.Rand,
	trace func(i int, s *big.Int, M []Interval)) *big.Int {
	k := (N.BitLen() + 7) / 8
	B := new(big.Int).Lsh(one, uint(8*(k-2)))
	B2 := new(big.Int).Lsh(B, 1)
	B3 := new(big.Int).Add(B2, B)

	// try asks the oracle about x s^e.
	try := func(x, s *big.Int) bool {
		y := new(big.Int).Exp(s, e, N)
		return oracle(y.Mul(y, x).Mod(y, N))
	}

	// Step 1: find s0 so that c0 = c s0^e is conforming.
	s0 := big.NewInt(1)
	for !try(c, s0) {
		s0.Rand(rng, N)
	}
	c0 := new(big.Int).Exp(s0, e, N)
	c0.Mul(c0, c).Mod(c0, N)
	M := []Interval{{B2, new(big.Int).Sub(B3, one)}}

	s := ceilDiv(N, B3)
	for i := 1; ; i++ {
		switch {
		case i == 1: // step 2a: the least s >= N/(3B)
			for !try(c0, s) {
				s.Add(s, one)
			}
		case len(M) > 1: // step 2b: the next s after s_(i-1)
			s.Add(s, one)
			for !try(c0, s) {
				s.Add(s, one)
			}
		default: // step 2c: one interval [a, b]
			a, b := M[0].A, M[0].B
			t := new(big.Int).Sub(new(big.Int).Mul(b, s), B2)
			r := ceilDiv(t.Lsh(t, 1), N)
		search:
			for ; ; r.Add(r, one) {
				rN := new(big.Int).Mul(r, N)
				lo := ceilDiv(new(big.Int).Add(B2, rN), b)
				hi := floorDiv(new(big.Int).Add(new(big.Int).Sub(B3, one), rN), a)
				for u := lo; u.Cmp(hi) <= 0; u.Add(u, one) {
					if try(c0, u) {
						s = u
						break search
					}
				}
			}
		}
		M = narrow(M, s, N, B2, B3)
		if trace != nil {
			trace(i, s, M)
		}
		// Step 4: one number is left.
		if len(M) == 1 && M[0].A.Cmp(M[0].B) == 0 {
			m := new(big.Int).ModInverse(s0, N)
			return m.Mul(m, M[0].A).Mod(m, N)
		}
	}
}

// endregion
