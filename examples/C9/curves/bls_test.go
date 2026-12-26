package curves

import (
	"math/big"
	"testing"
)

// The numbers of BLS12-381 from draft-irtf-cfrg-pairing-friendly-curves-16,
// Section 4.2.1.
var (
	blsP = hexInt("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab")
	blsR = hexInt("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001")
	blsX = hexInt("17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb")
	blsY = hexInt("08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3edd03cc744a2888ae40caa232946c5e7e1")
	blsH = hexInt("396c8c005555e1568c00aaab0000aaab")
)

type bigPt struct {
	x, y *big.Int
	inf  bool
}

// bigAdd is the sum on y^2 = x^3 + 4 over F_p.
func bigAdd(P, Q bigPt, p *big.Int) bigPt {
	if P.inf {
		return Q
	}
	if Q.inf {
		return P
	}
	l := new(big.Int)
	if P.x.Cmp(Q.x) == 0 {
		s := new(big.Int).Add(P.y, Q.y)
		if s.Mod(s, p).Sign() == 0 {
			return bigPt{inf: true}
		}
		num := new(big.Int).Mul(P.x, P.x)
		num.Mul(num, big.NewInt(3))
		den := new(big.Int).Lsh(P.y, 1)
		l.Mul(num, den.ModInverse(den, p))
	} else {
		num := new(big.Int).Sub(Q.y, P.y)
		den := new(big.Int).Sub(Q.x, P.x)
		den.Mod(den, p)
		l.Mul(num, den.ModInverse(den, p))
	}
	l.Mod(l, p)
	x := new(big.Int).Mul(l, l)
	x.Sub(x, P.x).Sub(x, Q.x).Mod(x, p)
	y := new(big.Int).Sub(P.x, x)
	y.Mul(y, l).Sub(y, P.y).Mod(y, p)
	return bigPt{x: x, y: y}
}

func bigMul(k *big.Int, P bigPt, p *big.Int) bigPt {
	R := bigPt{inf: true}
	for i := k.BitLen() - 1; i >= 0; i-- {
		R = bigAdd(R, R, p)
		if k.Bit(i) == 1 {
			R = bigAdd(R, P, p)
		}
	}
	return R
}

func TestBLS12381(t *testing.T) {
	// chi = -2^63 - 2^62 - 2^60 - 2^57 - 2^48 - 2^16
	chi := new(big.Int)
	for _, e := range []uint{63, 62, 60, 57, 48, 16} {
		chi.Sub(chi, new(big.Int).Lsh(big.NewInt(1), e))
	}
	one := big.NewInt(1)
	c2 := new(big.Int).Mul(chi, chi)
	r := new(big.Int).Mul(c2, c2)
	r.Sub(r, c2).Add(r, one)
	cm1 := new(big.Int).Sub(chi, one)
	h := new(big.Int).Mul(cm1, cm1)
	if new(big.Int).Mod(h, big.NewInt(3)).Sign() != 0 {
		t.Fatal("3 does not divide (chi - 1)^2")
	}
	h.Div(h, big.NewInt(3))
	p := new(big.Int).Mul(h, r)
	p.Add(p, chi)
	if p.Cmp(blsP) != 0 || r.Cmp(blsR) != 0 || h.Cmp(blsH) != 0 {
		t.Fatal("p, r or h does not match chi")
	}
	if !p.ProbablyPrime(40) || !r.ProbablyPrime(40) {
		t.Fatal("p or r is not prime")
	}
	t.Logf("p has %d bits, r has %d bits, h has %d bits, p mod 4 = %d, chi = %v", p.BitLen(), r.BitLen(), h.BitLen(), new(big.Int).Mod(p, big.NewInt(4)), chi)
	if p.BitLen() != 381 || r.BitLen() != 255 {
		t.Fatal("bit lengths")
	}
	// The embedding degree is 12: r divides p^12 - 1 and no p^k - 1 for k < 12.
	pk := new(big.Int).Set(one)
	for k := 1; k <= 12; k++ {
		pk.Mul(pk, p).Mod(pk, r)
		if (pk.Cmp(one) == 0) != (k == 12) {
			t.Fatalf("p^%d = 1 mod r is %v", k, pk.Cmp(one) == 0)
		}
	}
	// #E(F_p) = p + 1 - t with t = chi + 1 is h r.
	if new(big.Int).Sub(p, chi).Cmp(new(big.Int).Mul(h, r)) != 0 {
		t.Fatal("p - chi != h r")
	}
	// The base point lies on y^2 = x^3 + 4 and has order r.
	lhs := new(big.Int).Mul(blsY, blsY)
	rhs := new(big.Int).Mul(blsX, blsX)
	rhs.Mul(rhs, blsX).Add(rhs, big.NewInt(4))
	if lhs.Sub(lhs, rhs).Mod(lhs, p).Sign() != 0 {
		t.Fatal("BP is not on E")
	}
	BP := bigPt{x: blsX, y: blsY}
	if !bigMul(r, BP, p).inf {
		t.Fatal("r BP != O")
	}
}
