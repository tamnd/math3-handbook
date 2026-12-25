package curves

import "math/big"

// WNAF is the signed expansion of k >= 0 with window w >= 2, digits from the
// right: an odd k gets the digit d = k mods 2^w, with |d| < 2^(w-1), and an
// even k gets 0. After each nonzero digit come at least w-1 zeros.
func WNAF(k int64, w uint) []int64 {
	var ds []int64
	for k > 0 {
		var d int64
		if k&1 == 1 {
			d = k & (1<<w - 1)
			if d >= 1<<(w-1) {
				d -= 1 << w
			}
			k -= d
		}
		ds = append(ds, d)
		k >>= 1
	}
	return ds
}

// BigCurve is y^2 = x^3 + B over F_P with P = 1 mod 3, a curve with the
// endomorphism (x, y) -> (Beta x, y) of order 3. N is the prime order of the
// group and Lambda the scalar by which the endomorphism acts on it.
type BigCurve struct {
	P, B, N, Beta, Lambda *big.Int
	V1, V2                [2]*big.Int // a short basis of {(a, b) : a + b Lambda = 0 mod N}
}

// BigPoint is an affine point, or O when Inf is true.
type BigPoint struct {
	X, Y *big.Int
	Inf  bool
}

func hexInt(s string) *big.Int {
	z, ok := new(big.Int).SetString(s, 16)
	if !ok {
		panic("bad hex " + s)
	}
	return z
}

// Secp256k1 holds p, b and n from SEC 2, Section 2.4.1. Beta, Lambda and
// the basis were computed by the program of the chapter and are checked by
// the tests.
var (
	Secp256k1 = BigCurve{
		P:      hexInt("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F"),
		B:      big.NewInt(7),
		N:      hexInt("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141"),
		Beta:   hexInt("7AE96A2B657C07106E64479EAC3434E99CF0497512F58995C1396C28719501EE"),
		Lambda: hexInt("5363AD4CC05C30E0A5261C028812645A122E22EA20816678DF02967C1B23BD72"),
		V1: [2]*big.Int{hexInt("3086D221A7D46BCDE86C90E49284EB15"),
			new(big.Int).Neg(hexInt("E4437ED6010E88286F547FA90ABFE4C3"))},
		V2: [2]*big.Int{hexInt("114CA50F7A8E2F3F657C1108D9D44CFD8"),
			hexInt("3086D221A7D46BCDE86C90E49284EB15")},
	}
	Secp256k1G = BigPoint{
		X: hexInt("79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798"),
		Y: hexInt("483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8"),
	}
)

func (E BigCurve) mod(z *big.Int) *big.Int { return z.Mod(z, E.P) }

// On reports whether Q lies on E.
func (E BigCurve) On(Q BigPoint) bool {
	if Q.Inf {
		return true
	}
	l := new(big.Int).Mul(Q.Y, Q.Y)
	r := new(big.Int).Mul(Q.X, Q.X)
	r.Mul(r, Q.X).Add(r, E.B)
	return E.mod(l).Cmp(E.mod(r)) == 0
}

// Add is the chord and tangent sum on E.
func (E BigCurve) Add(Q, R BigPoint) BigPoint {
	if Q.Inf {
		return R
	}
	if R.Inf {
		return Q
	}
	var lam *big.Int
	if Q.X.Cmp(R.X) == 0 {
		s := new(big.Int).Add(Q.Y, R.Y)
		if E.mod(s).Sign() == 0 {
			return BigPoint{Inf: true}
		}
		num := new(big.Int).Mul(Q.X, Q.X)
		num.Mul(num, big.NewInt(3))
		den := new(big.Int).Lsh(Q.Y, 1)
		lam = num.Mul(num, den.ModInverse(E.mod(den), E.P))
	} else {
		num := new(big.Int).Sub(R.Y, Q.Y)
		den := new(big.Int).Sub(R.X, Q.X)
		lam = num.Mul(num, den.ModInverse(E.mod(den), E.P))
	}
	E.mod(lam)
	x := new(big.Int).Mul(lam, lam)
	x.Sub(x, Q.X).Sub(x, R.X)
	E.mod(x)
	y := new(big.Int).Sub(Q.X, x)
	y.Mul(y, lam).Sub(y, Q.Y)
	return BigPoint{X: x, Y: E.mod(y)}
}

// Neg is -Q.
func (E BigCurve) Neg(Q BigPoint) BigPoint {
	if Q.Inf {
		return Q
	}
	return BigPoint{X: Q.X, Y: E.mod(new(big.Int).Neg(Q.Y))}
}

// Mul is kQ for any integer k, by double and add.
func (E BigCurve) Mul(k *big.Int, Q BigPoint) BigPoint {
	if k.Sign() < 0 {
		return E.Mul(new(big.Int).Neg(k), E.Neg(Q))
	}
	R := BigPoint{Inf: true}
	for i := k.BitLen() - 1; i >= 0; i-- {
		R = E.Add(R, R)
		if k.Bit(i) == 1 {
			R = E.Add(R, Q)
		}
	}
	return R
}

// Phi is the endomorphism (x, y) -> (Beta x, y).
func (E BigCurve) Phi(Q BigPoint) BigPoint {
	if Q.Inf {
		return Q
	}
	return BigPoint{X: E.mod(new(big.Int).Mul(E.Beta, Q.X)), Y: Q.Y}
}

// region decompose

// roundDiv is the integer nearest to a/b, for b > 0.
func roundDiv(a, b *big.Int) *big.Int {
	t := new(big.Int).Lsh(a, 1)
	t.Add(t, b)
	return t.Div(t, new(big.Int).Lsh(b, 1)) // floor((2a + b) / 2b)
}

// Decompose writes k = k1 + k2 Lambda mod N with short k1, k2: it solves
// (k, 0) = c1 V1 + c2 V2 over the rationals, rounds c1 and c2, and returns
// (k, 0) - c1 V1 - c2 V2, a lattice translate of (k, 0).
func (E BigCurve) Decompose(k *big.Int) (k1, k2 *big.Int) {
	v1, v2 := E.V1, E.V2
	det := new(big.Int).Mul(v1[0], v2[1])
	det.Sub(det, new(big.Int).Mul(v1[1], v2[0])) // det = N
	c1 := roundDiv(new(big.Int).Mul(k, v2[1]), det)
	c2 := roundDiv(new(big.Int).Neg(new(big.Int).Mul(k, v1[1])), det)
	k1 = new(big.Int).Sub(k, new(big.Int).Mul(c1, v1[0]))
	k1.Sub(k1, new(big.Int).Mul(c2, v2[0]))
	k2 = new(big.Int).Neg(new(big.Int).Mul(c1, v1[1]))
	k2.Sub(k2, new(big.Int).Mul(c2, v2[1]))
	return k1, k2
}

// endregion decompose
