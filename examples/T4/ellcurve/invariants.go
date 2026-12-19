package ellcurve

// Invariants holds the quantities of a Weierstrass equation that T4,
// Chapter 2 defines from its coefficients:
//
//	b2 = a1^2 + 4a2, b4 = 2a4 + a1 a3, b6 = a3^2 + 4a6,
//	b8 = a1^2 a6 + 4a2 a6 - a1 a3 a4 + a2 a3^2 - a4^2,
//	c4 = b2^2 - 24b4, c6 = -b2^3 + 36 b2 b4 - 216 b6,
//	Delta = -b2^2 b8 - 8 b4^3 - 27 b6^2 + 9 b2 b4 b6.
type Invariants[E any] struct {
	B2, B4, B6, B8, C4, C6, Delta E
}

// Invariants computes b2, b4, b6, b8, c4, c6 and the discriminant of c.
func (c *Curve[E]) Invariants() Invariants[E] {
	f := c.F
	n := f.Int
	// region invariants
	a1, a2, a3, a4, a6 := c.A1, c.A2, c.A3, c.A4, c.A6
	b2 := f.Add(f.Mul(a1, a1), f.Mul(n(4), a2)) // a1^2 + 4a2
	b4 := f.Add(f.Mul(n(2), a4), f.Mul(a1, a3)) // 2a4 + a1 a3
	b6 := f.Add(f.Mul(a3, a3), f.Mul(n(4), a6)) // a3^2 + 4a6
	b8 := f.Add(f.Mul(f.Mul(a1, a1), a6), f.Mul(n(4), f.Mul(a2, a6)))
	b8 = f.Sub(b8, f.Mul(a1, f.Mul(a3, a4)))
	b8 = f.Sub(f.Add(b8, f.Mul(a2, f.Mul(a3, a3))), f.Mul(a4, a4))
	c4 := f.Sub(f.Mul(b2, b2), f.Mul(n(24), b4)) // b2^2 - 24b4
	c6 := f.Sub(f.Mul(n(36), f.Mul(b2, b4)), f.Mul(b2, f.Mul(b2, b2)))
	c6 = f.Sub(c6, f.Mul(n(216), b6)) // -b2^3 + 36b2 b4 - 216b6
	delta := f.Neg(f.Add(f.Mul(f.Mul(b2, b2), b8), f.Mul(n(8), f.Mul(b4, f.Mul(b4, b4)))))
	delta = f.Sub(delta, f.Mul(n(27), f.Mul(b6, b6)))
	delta = f.Add(delta, f.Mul(n(9), f.Mul(b2, f.Mul(b4, b6))))
	// endregion
	return Invariants[E]{B2: b2, B4: b4, B6: b6, B8: b8, C4: c4, C6: c6, Delta: delta}
}

// Discriminant is the discriminant Delta of the equation.
func (c *Curve[E]) Discriminant() E { return c.Invariants().Delta }

// IsElliptic reports whether the discriminant is not zero, that is, whether
// the equation is nonsingular.
func (c *Curve[E]) IsElliptic() bool { return !c.isZero(c.Discriminant()) }

// J is the j-invariant c4^3/Delta. It returns ErrSingular when Delta = 0.
func (c *Curve[E]) J() (E, error) {
	f := c.F
	iv := c.Invariants()
	inv, err := f.Inv(iv.Delta)
	if err != nil {
		return f.Zero(), ErrSingular
	}
	return f.Mul(f.Mul(iv.C4, f.Mul(iv.C4, iv.C4)), inv), nil
}

// Change is the admissible change of variables
//
//	x = u^2 x' + r,  y = u^3 y' + s u^2 x' + t,
//
// with u not zero. It takes the curve c to the curve c' of Apply, and a point
// (x, y) of c to the point (x', y') of c'.
type Change[E any] struct {
	U, R, S, T E
}

// Apply is the curve in the new variables x', y' of the change ch. Its
// coefficients are
//
//	u a1' = a1 + 2s
//	u^2 a2' = a2 - s a1 + 3r - s^2
//	u^3 a3' = a3 + r a1 + 2t
//	u^4 a4' = a4 - s a3 + 2r a2 - (t + rs) a1 + 3r^2 - 2st
//	u^6 a6' = a6 + r a4 + r^2 a2 + r^3 - t a3 - t^2 - rt a1.
func (c *Curve[E]) Apply(ch Change[E]) (*Curve[E], error) {
	f := c.F
	ui, err := f.Inv(ch.U)
	if err != nil {
		return nil, err
	}
	pow := func(k int) E {
		p := f.One()
		for range k {
			p = f.Mul(p, ui)
		}
		return p
	}
	r, s, t := ch.R, ch.S, ch.T
	n := f.Int
	a1, a2, a3, a4, a6 := c.A1, c.A2, c.A3, c.A4, c.A6
	b1 := f.Add(a1, f.Mul(n(2), s))
	b2 := f.Sub(f.Add(f.Sub(a2, f.Mul(s, a1)), f.Mul(n(3), r)), f.Mul(s, s))
	b3 := f.Add(f.Add(a3, f.Mul(r, a1)), f.Mul(n(2), t))
	b4 := f.Sub(f.Add(f.Sub(f.Add(f.Sub(a4, f.Mul(s, a3)), f.Mul(n(2), f.Mul(r, a2))),
		f.Mul(f.Add(t, f.Mul(r, s)), a1)), f.Mul(n(3), f.Mul(r, r))), f.Mul(n(2), f.Mul(s, t)))
	b6 := f.Sub(f.Sub(f.Sub(f.Add(f.Add(f.Add(a6, f.Mul(r, a4)), f.Mul(f.Mul(r, r), a2)), f.Mul(r, f.Mul(r, r))),
		f.Mul(t, a3)), f.Mul(t, t)), f.Mul(f.Mul(r, t), a1))
	return New(f, f.Mul(b1, pow(1)), f.Mul(b2, pow(2)), f.Mul(b3, pow(3)), f.Mul(b4, pow(4)),
		f.Mul(b6, pow(6))), nil
}

// MapPoint sends a point (x, y) of c to the point (x', y') of the curve
// Apply(ch): x' = (x - r)/u^2 and y' = (y - s(x - r) - t)/u^3.
func (c *Curve[E]) MapPoint(ch Change[E], P Point[E]) (Point[E], error) {
	if P.Inf {
		return P, nil
	}
	f := c.F
	ui, err := f.Inv(ch.U)
	if err != nil {
		return P, err
	}
	u2 := f.Mul(ui, ui)
	dx := f.Sub(P.X, ch.R)
	x := f.Mul(dx, u2)
	y := f.Mul(f.Sub(f.Sub(P.Y, f.Mul(ch.S, dx)), ch.T), f.Mul(u2, ui))
	return Point[E]{X: x, Y: y}, nil
}

// ShortForm brings c to the form y^2 = x^3 + ax + b by the change with u = 1,
// s = -a1/2, r = -b2/12 and t = -(a3 + r a1)/2: completing the square in y and
// the cube in x. The result is y^2 = x^3 - (c4/48) x - c6/864. It needs 2 and 3
// to be invertible, and returns ErrCharacteristic otherwise.
func (c *Curve[E]) ShortForm() (*Curve[E], Change[E], error) {
	f := c.F
	var ch Change[E]
	// region short
	half, err2 := f.Inv(f.Int(2))
	third, err3 := f.Inv(f.Int(3))
	if err2 != nil || err3 != nil {
		return nil, ch, ErrCharacteristic
	}
	b2 := c.Invariants().B2
	// complete the square in y, then the cube in x, then remove the term in y
	s := f.Neg(f.Mul(c.A1, half))
	r := f.Neg(f.Mul(b2, f.Mul(f.Mul(half, half), third)))
	t := f.Neg(f.Mul(f.Add(c.A3, f.Mul(r, c.A1)), half))
	ch = Change[E]{U: f.One(), R: r, S: s, T: t}
	// endregion
	short, err := c.Apply(ch)
	return short, ch, err
}
