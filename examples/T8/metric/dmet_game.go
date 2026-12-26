package metric

import "math/big"

// Ball is the closed interval with center C and radius R.
type Ball struct{ C, R *big.Rat }

// Away is the move of Alice: she puts her ball inside b as far away from z as
// the rules allow.
func Away(b Ball, z, alpha *big.Rat) Ball {
	r := mul(alpha, b.R)
	step := sub(b.R, r)
	if z.Cmp(b.C) >= 0 {
		step.Neg(step)
	}
	return Ball{add(b.C, step), r}
}

// Danger returns the fractions p/q with from <= q < to for which the open
// interval of radius c/q^2 around p/q meets b.
func Danger(b Ball, from, to int64, c *big.Rat) (z []*big.Rat) {
	for q := from; q < to; q++ {
		p := nearest(mul(b.C, big.NewRat(q, 1)))
		f := new(big.Rat).SetFrac(p, big.NewInt(q))
		d := sub(b.C, f)
		if d.Abs(d).Cmp(add(b.R, mul(c, big.NewRat(1, q*q)))) < 0 && f.Denom().Int64() == q {
			z = append(z, f)
		}
	}
	return z
}

// region game

// Play lets Alice play for alpha = beta = 1/2 with c = 1/512. The first ball
// has the radius 1/64. A stage has two rounds and divides the radius by 16. In
// stage j the denominators are those with 4^(j-1) <= q < 4^j. It returns the
// last ball and the number of stages with a dangerous fraction.
func Play(b Ball, stages int, bob func(Ball) Ball) (last Ball, danger int) {
	half, c := big.NewRat(1, 2), big.NewRat(1, 512)
	for q := int64(1); stages > 0; stages, q = stages-1, 4*q {
		z := b.C
		if d := Danger(b, q, 4*q, c); len(d) > 0 {
			z, danger = d[0], danger+1
		}
		for range 2 {
			b = bob(Away(b, z, half))
		}
	}
	return b, danger
}

// endregion

func nearest(x *big.Rat) *big.Int {
	n := new(big.Int).Add(new(big.Int).Lsh(x.Num(), 1), x.Denom())
	return n.Div(n, new(big.Int).Lsh(x.Denom(), 1))
}

// Toward is a Bob with beta = 1/2 who puts his ball as near to z as he can.
func Toward(z *big.Rat) func(Ball) Ball {
	return func(a Ball) Ball {
		r := mul(a.R, big.NewRat(1, 2))
		lo, hi := sub(a.C, r), add(a.C, r)
		c := z
		if c.Cmp(lo) < 0 {
			c = lo
		}
		if c.Cmp(hi) > 0 {
			c = hi
		}
		return Ball{c, r}
	}
}

// Simplest returns the fraction with the smallest denominator in b.
func Simplest(b Ball) *big.Rat {
	for q := int64(1); ; q++ {
		p := nearest(mul(b.C, big.NewRat(q, 1)))
		f := new(big.Rat).SetFrac(p, big.NewInt(q))
		d := sub(b.C, f)
		if d.Abs(d).Cmp(b.R) <= 0 {
			return f
		}
	}
}

// CommonQuotients returns the partial quotients that all numbers of b share.
func CommonQuotients(b Ball) (a []int64) {
	x, y := sub(b.C, b.R), add(b.C, b.R)
	for {
		p, q := new(big.Int).Div(x.Num(), x.Denom()), new(big.Int).Div(y.Num(), y.Denom())
		if p.Cmp(q) != 0 {
			return a
		}
		a = append(a, p.Int64())
		x, y = sub(x, new(big.Rat).SetInt(p)), sub(y, new(big.Rat).SetInt(p))
		if x.Sign() == 0 || y.Sign() == 0 {
			return a
		}
		x, y = x.Inv(x), y.Inv(y)
	}
}
