package ecc

import (
	"crypto/sha256"
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// Group is a curve with a base point G of prime order N: the data of an
// exchange or of a signature scheme.
type Group struct {
	E *Curve
	G Point
	N *big.Int
}

// Toy is y^2 = x^3 - 3x + 111 over F_p with p = 2^61 - 1. Its group of
// points has the prime order N = 2305843010818082053, and G is a point of
// it. THE TOY GROUP IS NOT SECURE: the rho method of the chapter finds a
// discrete logarithm in about 2^31 steps.
var Toy = Group{
	E: ellcurve.NewFp(1<<61-1, 0, 0, 0, -3, 111),
	G: Point{X: big.NewInt(0), Y: big.NewInt(488874939006886363)},
	N: big.NewInt(2305843010818082053),
}

// Small is the curve y^2 = x^3 + x + 4 over F_97, with 89 points, and the
// point G = (0, 2). The chapter signs with it by hand.
var Small = Group{
	E: ellcurve.NewFp(97, 0, 0, 0, 1, 4),
	G: Point{X: big.NewInt(0), Y: big.NewInt(2)},
	N: big.NewInt(89),
}

// Mul is nG in the group.
func (g Group) Mul(n *big.Int, P Point) Point {
	R, _, _, err := DoubleAdd(g.E, new(big.Int).Mod(n, g.N), P)
	if err != nil {
		panic(err) // impossible over a field
	}
	return R
}

// region ecdh
// Public is the public key dG of the secret d.
func (g Group) Public(d *big.Int) Point { return g.Mul(d, g.G) }

// Shared is the x-coordinate of dQ, the key that the owner of d shares
// with the owner of the public key Q. It is not secure in the toy group.
func (g Group) Shared(d *big.Int, Q Point) *big.Int { return g.Mul(d, Q).X }

// endregion

// Hash is SHA-256 of the message, read as an integer and reduced modulo N.
func (g Group) Hash(msg []byte) *big.Int {
	h := sha256.Sum256(msg)
	return new(big.Int).Mod(new(big.Int).SetBytes(h[:]), g.N)
}

// Signature is an ECDSA signature (r, s).
type Signature struct{ R, S *big.Int }

// ErrBadNonce says that the nonce gave r = 0 or s = 0; sign again with
// another nonce.
var ErrBadNonce = errors.New("ecc: the nonce gives r = 0 or s = 0")

// region ecdsa
// Sign signs the hash h with the secret d and the nonce k, which must be
// random in [1, N - 1] and never used twice: r = x(kG) mod N and
// s = (h + rd)/k mod N.
func (g Group) Sign(d, h, k *big.Int) (Signature, error) {
	r := new(big.Int).Mod(g.Mul(k, g.G).X, g.N)
	s := new(big.Int).Mul(r, d)
	s.Add(s, h).Mul(s, new(big.Int).ModInverse(k, g.N)).Mod(s, g.N)
	if r.Sign() == 0 || s.Sign() == 0 {
		return Signature{}, ErrBadNonce
	}
	return Signature{r, s}, nil
}

// Verify checks a signature of h for the public key Q: with w = 1/s,
// the point (hw)G + (rw)Q must have x-coordinate r modulo N.
func (g Group) Verify(Q Point, h *big.Int, sig Signature) bool {
	if sig.R.Sign() <= 0 || sig.R.Cmp(g.N) >= 0 || sig.S.Sign() <= 0 || sig.S.Cmp(g.N) >= 0 {
		return false
	}
	w := new(big.Int).ModInverse(sig.S, g.N)
	u1 := new(big.Int).Mul(h, w)
	u2 := new(big.Int).Mul(sig.R, w)
	X, err := g.E.Add(g.Mul(u1, g.G), g.Mul(u2, Q))
	if err != nil || X.Inf {
		return false
	}
	return new(big.Int).Mod(X.X, g.N).Cmp(sig.R) == 0
}

// endregion

// RecoverKey finds the nonce k and the secret d from two signatures of
// different hashes h1 and h2 made with the same nonce, so with the same r:
// k = (h1 - h2)/(s1 - s2) and d = (s1 k - h1)/r modulo N.
func (g Group) RecoverKey(h1, h2 *big.Int, sig1, sig2 Signature) (k, d *big.Int, err error) {
	if sig1.R.Cmp(sig2.R) != 0 {
		return nil, nil, errors.New("ecc: the two signatures have different r")
	}
	ds := new(big.Int).Sub(sig1.S, sig2.S)
	inv := new(big.Int).ModInverse(ds.Mod(ds, g.N), g.N)
	if inv == nil {
		return nil, nil, errors.New("ecc: s1 = s2, so h1 = h2")
	}
	k = new(big.Int).Sub(h1, h2)
	k.Mul(k, inv).Mod(k, g.N)
	d = new(big.Int).Mul(sig1.S, k)
	d.Sub(d, h1).Mul(d, new(big.Int).ModInverse(sig1.R, g.N)).Mod(d, g.N)
	return k, d, nil
}
