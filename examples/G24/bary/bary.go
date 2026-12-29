// Package bary computes with barycentric coordinates in a triangle.
//
// G24, Chapter 9: Barycentric coordinates. A point is a triple of exact
// rational numbers. The triangle is given by its squared sides, so that
// every computation stays exact.
package bary

import (
	"errors"
	"math/big"
)

// Triple holds barycentric coordinates (x : y : z).
type Triple [3]*big.Rat

// Triangle holds the squared sides a², b², c² of a triangle ABC.
type Triangle struct {
	A2, B2, C2 *big.Rat
}

// ErrSingular reports three collinear points or a triple with sum 0.
var ErrSingular = errors.New("bary: the points are collinear or a sum is 0")

// R returns the rational number n/d.
func R(n, d int64) *big.Rat { return big.NewRat(n, d) }

// T returns the triple (x : y : z) of three rational numbers.
func T(x, y, z *big.Rat) Triple { return Triple{x, y, z} }

func mul(p, q *big.Rat) *big.Rat { return new(big.Rat).Mul(p, q) }
func add(p, q *big.Rat) *big.Rat { return new(big.Rat).Add(p, q) }
func sub(p, q *big.Rat) *big.Rat { return new(big.Rat).Sub(p, q) }

func minor(p, q, r, s *big.Rat) *big.Rat { return sub(mul(p, s), mul(q, r)) }

// region det

// Det returns the determinant of the rows p, q, r, expanded along p.
// Three points are collinear exactly when it is 0.
func Det(p, q, r Triple) *big.Rat {
	d := mul(p[0], minor(q[1], q[2], r[1], r[2]))
	d.Sub(d, mul(p[1], minor(q[0], q[2], r[0], r[2])))
	return d.Add(d, mul(p[2], minor(q[0], q[1], r[0], r[1])))
}

// Collinear reports whether the points p, q, r lie on one line.
func Collinear(p, q, r Triple) bool { return Det(p, q, r).Sign() == 0 }

// endregion

// Sum returns x + y + z.
func Sum(p Triple) *big.Rat { return add(add(p[0], p[1]), p[2]) }

// Normalize returns the triple with sum 1 of the point p.
func Normalize(p Triple) (Triple, error) {
	s := Sum(p)
	if s.Sign() == 0 {
		return Triple{}, ErrSingular
	}
	var n Triple
	for i := range p {
		n[i] = new(big.Rat).Quo(p[i], s)
	}
	return n, nil
}

// Equal reports whether p and q are the same point.
func Equal(p, q Triple) bool {
	for i := 0; i < 3; i++ {
		for j := i + 1; j < 3; j++ {
			if minor(p[i], p[j], q[i], q[j]).Sign() != 0 {
				return false
			}
		}
	}
	return true
}

// Cross returns the triple (q1r2 - q2r1, r1p2 - r2p1, p1q2 - p2q1).
// For two points it gives the coefficients of the line through them;
// for two lines it gives their common point or common direction.
func Cross(p, q Triple) Triple {
	return Triple{minor(p[1], p[2], q[1], q[2]), minor(p[2], p[0], q[2], q[0]), minor(p[0], p[1], q[0], q[1])}
}

// Conway returns S_A, S_B, S_C.
func (t Triangle) Conway() (sa, sb, sc *big.Rat) {
	half := R(1, 2)
	sa = mul(half, sub(add(t.B2, t.C2), t.A2))
	sb = mul(half, sub(add(t.C2, t.A2), t.B2))
	sc = mul(half, sub(add(t.A2, t.B2), t.C2))
	return sa, sb, sc
}

// Orthocentre returns S_B S_C : S_C S_A : S_A S_B.
func (t Triangle) Orthocentre() Triple {
	sa, sb, sc := t.Conway()
	return Triple{mul(sb, sc), mul(sc, sa), mul(sa, sb)}
}

// Circumcentre returns a² S_A : b² S_B : c² S_C.
func (t Triangle) Circumcentre() Triple {
	sa, sb, sc := t.Conway()
	return Triple{mul(t.A2, sa), mul(t.B2, sb), mul(t.C2, sc)}
}

// Symmedian returns a² : b² : c².
func (t Triangle) Symmedian() Triple { return Triple{t.A2, t.B2, t.C2} }

// form returns a² yz + b² zx + c² xy for the triples p and q, polarized:
// a²(y1z2 + z1y2) + b²(z1x2 + x1z2) + c²(x1y2 + y1x2), halved.
func (t Triangle) form(p, q Triple) *big.Rat {
	s := mul(t.A2, add(mul(p[1], q[2]), mul(p[2], q[1])))
	s.Add(s, mul(t.B2, add(mul(p[2], q[0]), mul(p[0], q[2]))))
	s.Add(s, mul(t.C2, add(mul(p[0], q[1]), mul(p[1], q[0]))))
	return s.Mul(s, R(1, 2))
}

// Dist2 returns the squared distance of the points p and q.
func (t Triangle) Dist2(p, q Triple) (*big.Rat, error) {
	np, err := Normalize(p)
	if err != nil {
		return nil, err
	}
	nq, err := Normalize(q)
	if err != nil {
		return nil, err
	}
	d := Triple{sub(nq[0], np[0]), sub(nq[1], np[1]), sub(nq[2], np[2])}
	return new(big.Rat).Neg(t.form(d, d)), nil
}

// Circle returns the powers u, v, w of A, B, C with respect to the
// circle through three points that are not collinear. A normalized point
// (x, y, z) is on that circle exactly when
// a² yz + b² zx + c² xy = ux + vy + wz.
func (t Triangle) Circle(p, q, r Triple) (u, v, w *big.Rat, err error) {
	var rows [3]Triple
	var rhs [3]*big.Rat
	for i, s := range []Triple{p, q, r} {
		n, err := Normalize(s)
		if err != nil {
			return nil, nil, nil, err
		}
		rows[i] = n
		rhs[i] = t.form(n, n)
	}
	d := Det(rows[0], rows[1], rows[2])
	if d.Sign() == 0 {
		return nil, nil, nil, ErrSingular
	}
	var sol [3]*big.Rat
	for j := 0; j < 3; j++ {
		var m [3]Triple
		for i := 0; i < 3; i++ {
			m[i] = rows[i]
			m[i][j] = rhs[i]
		}
		sol[j] = new(big.Rat).Quo(Det(m[0], m[1], m[2]), d)
	}
	return sol[0], sol[1], sol[2], nil
}

// Power returns the power of the point p with respect to the circle with
// the powers u, v, w of the vertices.
func (t Triangle) Power(u, v, w *big.Rat, p Triple) (*big.Rat, error) {
	n, err := Normalize(p)
	if err != nil {
		return nil, err
	}
	s := add(add(mul(u, n[0]), mul(v, n[1])), mul(w, n[2]))
	return s.Sub(s, t.form(n, n)), nil
}
