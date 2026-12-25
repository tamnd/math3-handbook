package lattices

import (
	"math/big"
	"math/rand/v2"
)

// Point is a point of an elliptic curve. Inf marks the point at infinity.
type Point struct {
	X, Y int64
	Inf  bool
}

// Curve is the curve y^2 = x^3 + A x + B over the field with P elements,
// with a point G of prime order N.
type Curve struct {
	P, A, B, N int64
	G          Point
}

// Toy is the running curve of the volume: y^2 = x^3 - 3x + 41 over F_1019.
// It has 1021 points, a prime number, so every point but infinity has
// order 1021.
var Toy = Curve{P: 1019, A: -3, B: 41, N: 1021, G: Point{X: 2, Y: 166}}

// inv returns the inverse of a modulo the prime p.
func inv(a, p int64) int64 {
	return new(big.Int).ModInverse(big.NewInt(mod(a, p)), big.NewInt(p)).Int64()
}

// Add returns the sum of two points by the chord and tangent rule.
func (c Curve) Add(p, q Point) Point {
	switch {
	case p.Inf:
		return q
	case q.Inf:
		return p
	case p.X == q.X && mod(p.Y+q.Y, c.P) == 0:
		return Point{Inf: true}
	}
	var l int64
	if p == q {
		l = mod((3*p.X*p.X+c.A)*inv(2*p.Y, c.P), c.P)
	} else {
		l = mod((q.Y-p.Y)*inv(q.X-p.X, c.P), c.P)
	}
	x := mod(l*l-p.X-q.X, c.P)
	return Point{X: x, Y: mod(l*(p.X-x)-p.Y, c.P)}
}

// Mul returns k p by doubling and adding.
func (c Curve) Mul(k int64, p Point) Point {
	r := Point{Inf: true}
	for ; k > 0; k >>= 1 {
		if k&1 == 1 {
			r = c.Add(r, p)
		}
		p = c.Add(p, p)
	}
	return r
}

// Sign returns the ECDSA signature (r, s) on the hash h with the secret d
// and the nonce k: r = x(kG) mod N and s = (h + r d)/k mod N. It reports
// false when r or s is 0, and then the signer must draw a new nonce.
func (c Curve) Sign(d, h, k int64) (r, s int64, ok bool) {
	r = mod(c.Mul(k, c.G).X, c.N)
	s = mod(inv(k, c.N)*mod(h+r*d, c.N), c.N)
	return r, s, r != 0 && s != 0
}

// Signature is a hash h with its signature (r, s).
type Signature struct{ H, R, S int64 }

// region nonce
// NonceLattice returns the basis of the lattice of the attack, for
// signatures whose nonces satisfy 0 <= k < K. Row i < m is W N e_i, row m is
// (W t_1, ..., W t_m, 1, 0) and row m+1 is (W u_1, ..., W u_m, 0, M), where
// t_i = r_i/s_i, u_i = h_i/s_i + c t_i - K/2 mod N and c = (N-1)/2. The
// vector (W(k_1 - K/2), ..., W(k_m - K/2), d - c, M) lies in the lattice.
func (c Curve) NonceLattice(sigs []Signature, K int64) (basis [][]int64, M int64) {
	m := len(sigs)
	w := 2 * ((c.N + K - 1) / K) // W = 2 ceil(N/K), so that W K/2 is about N
	M = w * K / 2
	half := (c.N - 1) / 2
	rowT := make([]int64, m+2)
	rowU := make([]int64, m+2)
	for i, sg := range sigs {
		e := make([]int64, m+2)
		e[i] = w * c.N
		basis = append(basis, e)
		t := mod(inv(sg.S, c.N)*sg.R, c.N)
		u := mod(inv(sg.S, c.N)*sg.H+half*t-K/2, c.N)
		rowT[i], rowU[i] = w*t, w*u
	}
	rowT[m], rowU[m+1] = 1, M
	return append(basis, rowT, rowU), M
}

// NonceAttack reduces the lattice with LLL and looks for a row that ends
// with M or -M. Its second last entry, plus c, is a candidate for the
// secret d, which the public key Q = dG confirms. It returns 0 on failure.
func (c Curve) NonceAttack(sigs []Signature, K int64, Q Point) int64 {
	basis, M := c.NonceLattice(sigs, K)
	reduced, _ := LLL(basis, big.NewRat(3, 4))
	m := len(sigs)
	for _, row := range reduced {
		if row[m+1] != M && row[m+1] != -M {
			continue
		}
		d := row[m]
		if row[m+1] == -M {
			d = -d
		}
		d = mod(d+(c.N-1)/2, c.N)
		if d != 0 && c.Mul(d, c.G) == Q {
			return d
		}
	}
	return 0
}

// endregion

// NonceTrial draws a secret d and m signatures with nonces 1 <= k < K, runs
// the attack and reports whether it finds d.
func (c Curve) NonceTrial(rng *rand.Rand, m int, K int64) bool {
	d := 1 + rng.Int64N(c.N-1)
	var sigs []Signature
	for len(sigs) < m {
		h := rng.Int64N(c.N)
		k := 1 + rng.Int64N(K-1)
		if r, s, ok := c.Sign(d, h, k); ok {
			sigs = append(sigs, Signature{H: h, R: r, S: s})
		}
	}
	return c.NonceAttack(sigs, K, c.Mul(d, c.G)) == d
}

// NonceRate runs the attack runs times with m signatures and returns the
// number of successes. The seed fixes all random choices.
func (c Curve) NonceRate(seed uint64, m, runs int, K int64) int {
	rng := rand.New(rand.NewPCG(seed, uint64(m)))
	wins := 0
	for range runs {
		if c.NonceTrial(rng, m, K) {
			wins++
		}
	}
	return wins
}
