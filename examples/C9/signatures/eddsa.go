package signatures

import (
	"crypto/sha512"
	"math/big"
)

// The curve Ed25519 of RFC 8032: -x^2 + y^2 = 1 + d x^2 y^2 over the field
// with p = 2^255 - 19 elements, with d = -121665/121666, the base point B of
// prime order L, and the cofactor 8. The code follows the RFC with math/big
// and affine points. It is slow, and its time depends on the secret; use
// crypto/ed25519 for real signatures.
var (
	edP = new(big.Int).Sub(new(big.Int).Lsh(big.NewInt(1), 255), big.NewInt(19))
	edD = mustInt("37095705934669439343138083508754565189542113879843219016388785533085940283555")
	edL = new(big.Int).Add(new(big.Int).Lsh(big.NewInt(1), 252),
		mustInt("27742317777372353535851937790883648493"))
	edB = EdPoint{
		mustInt("15112221349535400772501151409588531511454012693041857206046113283949847762202"),
		mustInt("46316835694926478169428394003475163141307993866256225615783033603165251855960"),
	}
)

func mustInt(s string) *big.Int {
	v, ok := new(big.Int).SetString(s, 10)
	if !ok {
		panic("bad constant " + s)
	}
	return v
}

// EdPoint is an affine point (X, Y) of Ed25519. The neutral element is (0, 1).
type EdPoint struct{ X, Y *big.Int }

// region edadd
// EdAdd is the Edwards sum for a = -1:
// x3 = (x1 y2 + y1 x2)/(1 + t), y3 = (y1 y2 + x1 x2)/(1 - t), t = d x1 x2 y1 y2.
// Since d is not a square and -1 is a square modulo p, the denominators are
// never zero, so one formula adds all pairs, doubles included.
func EdAdd(a, b EdPoint) EdPoint {
	p := edP
	t := new(big.Int).Mul(edD, a.X)
	t.Mul(t, b.X).Mul(t, a.Y).Mul(t, b.Y).Mod(t, p)
	x := new(big.Int).Mul(a.X, b.Y)
	x.Add(x, new(big.Int).Mul(a.Y, b.X))
	den := new(big.Int).Add(big.NewInt(1), t)
	x.Mul(x, den.ModInverse(den, p)).Mod(x, p)
	y := new(big.Int).Mul(a.Y, b.Y)
	y.Add(y, new(big.Int).Mul(a.X, b.X))
	den = new(big.Int).Sub(big.NewInt(1), t)
	den.Mod(den, p)
	y.Mul(y, den.ModInverse(den, p)).Mod(y, p)
	return EdPoint{x, y}
}

// endregion

// EdMul returns [k]P by doubling and adding.
func EdMul(k *big.Int, pt EdPoint) EdPoint {
	r := EdPoint{big.NewInt(0), big.NewInt(1)}
	for i := k.BitLen() - 1; i >= 0; i-- {
		r = EdAdd(r, r)
		if k.Bit(i) == 1 {
			r = EdAdd(r, pt)
		}
	}
	return r
}

func (a EdPoint) equal(b EdPoint) bool { return a.X.Cmp(b.X) == 0 && a.Y.Cmp(b.Y) == 0 }

// leInt reads b as a little-endian integer.
func leInt(b []byte) *big.Int {
	r := make([]byte, len(b))
	for i := range b {
		r[len(b)-1-i] = b[i]
	}
	return new(big.Int).SetBytes(r)
}

// leBytes writes v as 32 little-endian bytes.
func leBytes(v *big.Int) []byte {
	b := v.FillBytes(make([]byte, 32))
	for i, j := 0, 31; i < j; i, j = i+1, j-1 {
		b[i], b[j] = b[j], b[i]
	}
	return b
}

// EdEncode writes y in 32 little-endian bytes and puts the low bit of x in
// the top bit (RFC 8032, Section 5.1.2).
func EdEncode(pt EdPoint) []byte {
	b := leBytes(pt.Y)
	b[31] |= byte(pt.X.Bit(0)) << 7
	return b
}

// EdDecode inverts EdEncode, or reports false (RFC 8032, Section 5.1.3).
func EdDecode(b []byte) (EdPoint, bool) {
	if len(b) != 32 {
		return EdPoint{}, false
	}
	c := append([]byte(nil), b...)
	sign := uint(c[31] >> 7)
	c[31] &= 0x7f
	p := edP
	y := leInt(c)
	if y.Cmp(p) >= 0 {
		return EdPoint{}, false
	}
	y2 := new(big.Int).Mul(y, y)
	u := new(big.Int).Sub(y2, big.NewInt(1))
	u.Mod(u, p)
	v := new(big.Int).Mul(edD, y2)
	v.Add(v, big.NewInt(1)).Mod(v, p)
	// x = u v^3 (u v^7)^((p-5)/8)
	v3 := new(big.Int).Exp(v, big.NewInt(3), p)
	v7 := new(big.Int).Exp(v, big.NewInt(7), p)
	e := new(big.Int).Sub(p, big.NewInt(5))
	e.Rsh(e, 3)
	w := new(big.Int).Mul(u, v7)
	w.Exp(w.Mod(w, p), e, p)
	x := new(big.Int).Mul(u, v3)
	x.Mul(x, w).Mod(x, p)
	vx2 := new(big.Int).Mul(x, x)
	vx2.Mul(vx2, v).Mod(vx2, p)
	negU := new(big.Int).Sub(p, u)
	negU.Mod(negU, p)
	switch {
	case vx2.Cmp(u) == 0:
	case vx2.Cmp(negU) == 0:
		e := new(big.Int).Sub(p, big.NewInt(1))
		e.Rsh(e, 2)
		x.Mul(x, new(big.Int).Exp(big.NewInt(2), e, p)).Mod(x, p)
	default:
		return EdPoint{}, false
	}
	if x.Sign() == 0 && sign == 1 {
		return EdPoint{}, false
	}
	if x.Bit(0) != sign {
		x.Sub(p, x)
	}
	return EdPoint{x, y}, true
}

// region eddsa
// edExpand hashes the 32-byte private key: the pruned first half is the
// secret scalar s, and the second half is the prefix for the nonces.
func edExpand(priv []byte) (s *big.Int, prefix []byte) {
	h := sha512.Sum512(priv)
	a := h[:32]
	a[0] &= 248
	a[31] &= 127
	a[31] |= 64
	return leInt(a), h[32:]
}

// EdPublic returns the encoding of A = [s]B.
func EdPublic(priv []byte) []byte {
	s, _ := edExpand(priv)
	return EdEncode(EdMul(s, edB))
}

// edHash returns SHA-512 of the parts, read little-endian, modulo L.
func edHash(parts ...[]byte) *big.Int {
	h := sha512.New()
	for _, b := range parts {
		h.Write(b)
	}
	return new(big.Int).Mod(leInt(h.Sum(nil)), edL)
}

// EdSign returns the 64-byte signature R || S on msg. The nonce
// r = H(prefix || M) depends on the message and a secret, not on a
// random source.
func EdSign(priv, msg []byte) []byte {
	s, prefix := edExpand(priv)
	A := EdEncode(EdMul(s, edB))
	r := edHash(prefix, msg)
	R := EdEncode(EdMul(r, edB))
	k := edHash(R, A, msg)
	S := new(big.Int).Mul(k, s)
	S.Add(S, r).Mod(S, edL)
	return append(R, leBytes(S)...)
}

// EdVerify checks [8][S]B = [8]R + [8][k]A with k = H(R || A || M).
func EdVerify(pub, msg, sig []byte) bool {
	if len(sig) != 64 {
		return false
	}
	A, ok1 := EdDecode(pub)
	R, ok2 := EdDecode(sig[:32])
	S := leInt(sig[32:])
	if !ok1 || !ok2 || S.Cmp(edL) >= 0 {
		return false
	}
	k := edHash(sig[:32], pub, msg)
	eight := big.NewInt(8)
	left := EdMul(eight, EdMul(S, edB))
	right := EdMul(eight, EdAdd(R, EdMul(k, A)))
	return left.equal(right)
}

// endregion
