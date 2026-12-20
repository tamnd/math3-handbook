package cm

import "math/big"

// Complex is a complex number with big float parts.
type Complex struct {
	Re, Im *big.Float
}

func newF(prec uint) *big.Float { return new(big.Float).SetPrec(prec) }

func cAdd(x, y Complex, prec uint) Complex {
	return Complex{newF(prec).Add(x.Re, y.Re), newF(prec).Add(x.Im, y.Im)}
}

func cMul(x, y Complex, prec uint) Complex {
	re := newF(prec).Sub(newF(prec).Mul(x.Re, y.Re), newF(prec).Mul(x.Im, y.Im))
	im := newF(prec).Add(newF(prec).Mul(x.Re, y.Im), newF(prec).Mul(x.Im, y.Re))
	return Complex{re, im}
}

func cScale(x Complex, s *big.Float, prec uint) Complex {
	return Complex{newF(prec).Mul(x.Re, s), newF(prec).Mul(x.Im, s)}
}

// cInv returns 1/x = conj(x)/|x|^2.
func cInv(x Complex, prec uint) Complex {
	n := newF(prec).Add(newF(prec).Mul(x.Re, x.Re), newF(prec).Mul(x.Im, x.Im))
	return Complex{newF(prec).Quo(x.Re, n), newF(prec).Quo(newF(prec).Neg(x.Im), n)}
}

// cAbs2 returns |x|^2.
func cAbs2(x Complex, prec uint) *big.Float {
	return newF(prec).Add(newF(prec).Mul(x.Re, x.Re), newF(prec).Mul(x.Im, x.Im))
}

// pi returns pi by Machin's formula pi = 16 atan(1/5) - 4 atan(1/239).
func pi(prec uint) *big.Float {
	atanInv := func(n int64) *big.Float {
		x := newF(prec).SetInt64(n)
		x2 := newF(prec).Mul(x, x)
		t := newF(prec).Quo(newF(prec).SetInt64(1), x) // 1/n^(2k+1)
		s := newF(prec)
		eps := newF(prec).SetMantExp(big.NewFloat(1), -int(prec)-8)
		for k := int64(0); t.Cmp(eps) > 0; k++ {
			term := newF(prec).Quo(t, newF(prec).SetInt64(2*k+1))
			if k%2 == 0 {
				s.Add(s, term)
			} else {
				s.Sub(s, term)
			}
			t.Quo(t, x2)
		}
		return s
	}
	p := newF(prec).Mul(newF(prec).SetInt64(16), atanInv(5))
	return p.Sub(p, newF(prec).Mul(newF(prec).SetInt64(4), atanInv(239)))
}

// expPos returns e^x for x >= 0 by the Taylor series, whose terms are positive.
func expPos(x *big.Float, prec uint) *big.Float {
	s, t := newF(prec).SetInt64(1), newF(prec).SetInt64(1)
	for n := int64(1); ; n++ {
		t.Quo(newF(prec).Mul(t, x), newF(prec).SetInt64(n))
		s.Add(s, t)
		if t.MantExp(nil) < s.MantExp(nil)-int(prec)-8 {
			return s
		}
	}
}

// cosSin returns cos y and sin y by the Taylor series of e^(iy), for |y| <= 4.
func cosSin(y *big.Float, prec uint) (*big.Float, *big.Float) {
	c, s := newF(prec).SetInt64(1), newF(prec)
	t := newF(prec).SetInt64(1)
	for n := int64(1); n < 4*int64(prec); n++ {
		t.Quo(newF(prec).Mul(t, y), newF(prec).SetInt64(n))
		switch n % 4 {
		case 1:
			s.Add(s, t)
		case 2:
			c.Sub(c, t)
		case 3:
			s.Sub(s, t)
		case 0:
			c.Add(c, t)
		}
		if t.Sign() == 0 || t.MantExp(nil) < -int(prec)-8 {
			break
		}
	}
	return c, s
}
