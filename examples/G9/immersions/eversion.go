package immersions

import "math"

// Real is a ring with square roots and inverses: numbers for the pictures
// and Jets for the proof. The receiver of Const plays no role.
type Real[T any] interface {
	Add(T) T
	Sub(T) T
	Mul(T) T
	Sq() T
	Scale(float64) T
	Inv() T
	Sqrt() T
	Const(float64) T
}

// Bend is the first part of the eversion for t >= 0: the image of the point
// (a, b, s) of the sphere under the map with the parameters t and p.
//
// region bend
func Bend[T Real[T]](a, b, s, t, p T) [3]T {
	r := a.Sq().Add(b.Sq())
	c, d := a.Sq().Sub(b.Sq()), a.Mul(b).Scale(2) // zeta^2 = c + id
	x := t.Mul(r).Add(p.Mul(d))                   // A = x + iy
	y := s.Scale(2).Add(p.Mul(c))
	z := s.Mul(d).Scale(2).Sub(t.Mul(r).Mul(c).Scale(0.5)).
		Sub(t.Const(1).Sub(p).Mul(s).Mul(r).Scale(2))
	n := x.Sq().Add(y.Sq())
	S := p.Mul(r.Sq()).Add(n)
	root := S.Sqrt()
	e := p.Mul(r).Mul(root).Scale(0.25)
	g := e.Mul(p).Scale(0.25)
	h, i := z.Mul(S.Inv()), g.Add(n).Inv()
	k := i.Mul(root.Sqrt()).Mul(t.Const(1).Add(p.Mul(h).Scale(0.5)))
	return [3]T{
		k.Mul(x.Mul(a).Sub(y.Mul(b))),
		k.Mul(x.Mul(b).Add(y.Mul(a))),
		i.Mul(h.Mul(g.Sub(n)).Add(e)),
	}
}

// endregion

// Unwind is the last part, from the map with t = 3/2, p = 0 to a round
// sphere, for m = 1 - lambda.
//
// region unwind
func Unwind[T Real[T]](a, b, s, m T) [3]T {
	const t = 1.5
	r := a.Sq().Add(b.Sq())
	c, d := a.Sq().Sub(b.Sq()), a.Mul(b).Scale(2)
	l := m.Const(1).Sub(m)
	x := m.Mul(r).Add(l).Scale(t)
	y := m.Mul(s).Scale(2)
	z := s.Mul(d).Scale(2).Sub(r.Mul(c).Scale(t / 2)).Sub(s.Mul(r).Scale(2))
	n := x.Sq().Add(y.Sq())
	n1 := r.Sq().Scale(t * t).Add(s.Sq().Scale(4))
	k := n.Mul(n.Sqrt()).Sqrt().Inv()
	return [3]T{
		k.Mul(x.Mul(a).Sub(y.Mul(b))),
		k.Mul(x.Mul(b).Add(y.Mul(a))),
		l.Mul(s).Mul(m.Const(t).Sqrt().Inv()).Sub(m.Mul(z).Mul(n1.Inv())),
	}
}

// endregion

// Float is a number as an element of a Real.
type Float float64

func (a Float) Add(b Float) Float     { return a + b }
func (a Float) Sub(b Float) Float     { return a - b }
func (a Float) Mul(b Float) Float     { return a * b }
func (a Float) Sq() Float             { return a * a }
func (a Float) Scale(x float64) Float { return a * Float(x) }
func (a Float) Inv() Float            { return 1 / a }
func (a Float) Sqrt() Float           { return Float(math.Sqrt(float64(a))) }
func (a Float) Const(x float64) Float { return Float(x) }
