package torus

import (
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/N5/elliptic"
)

// roots returns the real roots of 4X^3 - g2 X - g3: all three, in
// decreasing order, when disc > 0, and the single real root when disc < 0.
// Newton steps polish the closed forms.
func roots(g2, g3, disc float64) []float64 {
	f := func(x float64) float64 { return (4*x*x-g2)*x - g3 }
	df := func(x float64) float64 { return 12*x*x - g2 }
	polish := func(x float64) float64 {
		for range 4 {
			if d := df(x); d != 0 {
				x -= f(x) / d
			}
		}
		return x
	}
	// X^3 + pX + q with p = -g2/4, q = -g3/4.
	p, q := -g2/4, -g3/4
	if disc > 0 {
		r := 2 * math.Sqrt(-p/3)
		t := math.Acos(math.Max(-1, math.Min(1, 3*q/(2*p)*math.Sqrt(-3/p)))) / 3
		return []float64{polish(r * math.Cos(t)), polish(r * math.Cos(t-2*math.Pi/3)), polish(r * math.Cos(t-4*math.Pi/3))}
	}
	d := math.Sqrt(q*q/4 + p*p*p/27)
	return []float64{polish(math.Cbrt(-q/2+d) + math.Cbrt(-q/2-d))}
}

// region periods
// Periods returns a basis (w1, w2) of the lattice of c, with w1 > 0 the
// least positive real period. If disc > 0 the lattice is rectangular and
// w2 is purely imaginary. If disc < 0 it is rhombic, with Re w2 = w1/2.
func (c Curve) Periods() (w1, w2 complex128, err error) {
	g2, g3, disc := c.Invariants()
	if disc == 0 {
		return 0, 0, ErrSingular
	}
	e := roots(g2, g3, disc)
	if disc > 0 {
		e1, e2, e3 := e[0], e[1], e[2]
		m1, _ := elliptic.AGM(math.Sqrt(e1-e3), math.Sqrt(e1-e2))
		m2, _ := elliptic.AGM(math.Sqrt(e1-e3), math.Sqrt(e2-e3))
		return complex(math.Pi/m1, 0), complex(0, math.Pi/m2), nil
	}
	e1 := e[0]
	beta := math.Sqrt(3*e1*e1 - g2/4) // sqrt((e1 - e2)(e1 - e3))
	m1, _ := elliptic.AGM(2*math.Sqrt(beta), math.Sqrt(2*beta+3*e1))
	m2, _ := elliptic.AGM(2*math.Sqrt(beta), math.Sqrt(2*beta-3*e1))
	p := 2 * math.Pi / m1
	return complex(p, 0), complex(p/2, math.Pi/m2), nil
}

// RealPeriod returns the real period: w1 times the number of components
// of E(R), which is 2 when disc > 0 and 1 when disc < 0.
func (c Curve) RealPeriod() (float64, error) {
	w1, _, err := c.Periods()
	if err != nil {
		return 0, err
	}
	if _, _, disc := c.Invariants(); disc > 0 {
		return 2 * real(w1), nil
	}
	return real(w1), nil
}

// endregion

// bigAGM is the arithmetic-geometric mean of a, b > 0 at precision prec.
func bigAGM(a, b *big.Float, prec uint) *big.Float {
	a, b = new(big.Float).SetPrec(prec).Set(a), new(big.Float).SetPrec(prec).Set(b)
	eps := new(big.Float).SetMantExp(big.NewFloat(1), -int(prec)+4)
	for range 200 {
		d := new(big.Float).Sub(a, b)
		if new(big.Float).Abs(d).Cmp(new(big.Float).Mul(eps, a)) <= 0 {
			break
		}
		s := new(big.Float).SetPrec(prec).Add(a, b)
		s.Quo(s, big.NewFloat(2))
		b = new(big.Float).SetPrec(prec).Sqrt(new(big.Float).SetPrec(prec).Mul(a, b))
		a = s
	}
	return a
}

// bigPi is pi at precision prec, by the Gauss-Legendre algorithm, which is
// the arithmetic-geometric mean of 1 and 1/sqrt(2) with a correction.
func bigPi(prec uint) *big.Float {
	nf := func() *big.Float { return new(big.Float).SetPrec(prec) }
	a := nf().SetInt64(1)
	b := nf().Sqrt(nf().SetFloat64(0.5))
	t := nf().SetFloat64(0.25)
	p := nf().SetInt64(1)
	for range 40 {
		an := nf().Add(a, b)
		an.Quo(an, nf().SetInt64(2))
		b = nf().Sqrt(nf().Mul(a, b))
		d := nf().Sub(a, an)
		t.Sub(t, nf().Mul(p, nf().Mul(d, d)))
		p.Mul(p, nf().SetInt64(2))
		a = an
		if d.Sign() == 0 || d.MantExp(nil) < -int(prec) {
			break
		}
	}
	s := nf().Add(a, b)
	s.Mul(s, s)
	return s.Quo(s, nf().Mul(nf().SetInt64(4), t))
}

// PeriodsBig returns w1, Re w2 and Im w2 at precision prec (bits) for a
// curve with integer coefficients, by the formulas of Periods in big.Float
// arithmetic. It serves the computation of the periods to 20 digits.
func PeriodsBig(a1, a2, a3, a4, a6 int64, prec uint) (w1, w2re, w2im *big.Float, err error) {
	nf := func() *big.Float { return new(big.Float).SetPrec(prec) }
	b2, b4, b6 := a1*a1+4*a2, 2*a4+a1*a3, a3*a3+4*a6
	c4 := b2*b2 - 24*b4
	c6 := -b2*b2*b2 + 36*b2*b4 - 216*b6
	if c4*c4*c4 == c6*c6 {
		return nil, nil, nil, ErrSingular
	}
	g2 := nf().Quo(nf().SetInt64(c4), nf().SetInt64(12))
	g3 := nf().Quo(nf().SetInt64(c6), nf().SetInt64(216))
	g2f, _ := g2.Float64()
	g3f, _ := g3.Float64()
	disc := float64(c4*c4*c4 - c6*c6)
	// Newton's method in big.Float from the float64 roots.
	newton := func(x0 float64) *big.Float {
		x := nf().SetFloat64(x0)
		for range 8 {
			x2 := nf().Mul(x, x)
			f := nf().Sub(nf().Mul(nf().Sub(nf().Mul(nf().SetInt64(4), x2), g2), x), g3)
			df := nf().Sub(nf().Mul(nf().SetInt64(12), x2), g2)
			x.Sub(x, f.Quo(f, df))
		}
		return x
	}
	pi := bigPi(prec)
	sqrt := func(x *big.Float) *big.Float { return nf().Sqrt(x) }
	e := roots(g2f, g3f, disc)
	if disc > 0 {
		e1, e2, e3 := newton(e[0]), newton(e[1]), newton(e[2])
		m1 := bigAGM(sqrt(nf().Sub(e1, e3)), sqrt(nf().Sub(e1, e2)), prec)
		m2 := bigAGM(sqrt(nf().Sub(e1, e3)), sqrt(nf().Sub(e2, e3)), prec)
		return nf().Quo(pi, m1), nf(), nf().Quo(pi, m2), nil
	}
	e1 := newton(e[0])
	three := nf().Mul(nf().SetInt64(3), e1)
	beta := sqrt(nf().Sub(nf().Mul(three, e1), nf().Quo(g2, nf().SetInt64(4))))
	twoBeta := nf().Mul(nf().SetInt64(2), beta)
	m1 := bigAGM(nf().Mul(nf().SetInt64(2), sqrt(beta)), sqrt(nf().Add(twoBeta, three)), prec)
	m2 := bigAGM(nf().Mul(nf().SetInt64(2), sqrt(beta)), sqrt(nf().Sub(twoBeta, three)), prec)
	w1 = nf().Quo(nf().Mul(nf().SetInt64(2), pi), m1)
	return w1, nf().Quo(w1, nf().SetInt64(2)), nf().Quo(pi, m2), nil
}
