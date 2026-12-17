// Package conic computes with the conics of G2, Chapter 6: the matrix of a conic, its affine type, the conic through
// five points and the meeting of a line with a conic. All arithmetic is exact, with rational numbers.
package conic

import (
	"errors"
	"math/big"
)

// A Conic holds the coefficients a, b, c, d, e, f of F(x, y) = a x^2 + 2b xy + c y^2 + 2d x + 2e y + f.
type Conic [6]*big.Rat

// New builds a conic from integer coefficients a, b, c, d, e, f.
func New(a, b, c, d, e, f int64) Conic {
	return Conic{big.NewRat(a, 1), big.NewRat(b, 1), big.NewRat(c, 1), big.NewRat(d, 1), big.NewRat(e, 1),
		big.NewRat(f, 1)}
}

func add(x, y *big.Rat) *big.Rat { return new(big.Rat).Add(x, y) }
func sub(x, y *big.Rat) *big.Rat { return new(big.Rat).Sub(x, y) }
func mul(x, y *big.Rat) *big.Rat { return new(big.Rat).Mul(x, y) }

// minor returns the determinant of the 2 by 2 matrix with rows (p, q) and (r, s).
func minor(p, q, r, s *big.Rat) *big.Rat { return sub(mul(p, s), mul(q, r)) }

// Matrix returns the symmetric 3 by 3 matrix of the conic, with F(x, y) = (x, y, 1) M (x, y, 1)^T.
func (q Conic) Matrix() [3][3]*big.Rat {
	a, b, c, d, e, f := q[0], q[1], q[2], q[3], q[4], q[5]
	return [3][3]*big.Rat{{a, b, d}, {b, c, e}, {d, e, f}}
}

// Value returns F(x, y).
func (q Conic) Value(x, y *big.Rat) *big.Rat {
	two := big.NewRat(2, 1)
	v := add(mul(q[0], mul(x, x)), mul(two, mul(q[1], mul(x, y))))
	v = add(v, mul(q[2], mul(y, y)))
	v = add(v, mul(two, add(mul(q[3], x), mul(q[4], y))))
	return add(v, q[5])
}

// Det returns the determinant of the 3 by 3 matrix of the conic.
func (q Conic) Det() *big.Rat {
	m := q.Matrix()
	t := mul(m[0][0], minor(m[1][1], m[1][2], m[2][1], m[2][2]))
	t = sub(t, mul(m[0][1], minor(m[1][0], m[1][2], m[2][0], m[2][2])))
	return add(t, mul(m[0][2], minor(m[1][0], m[1][1], m[2][0], m[2][1])))
}

// The nine affine types of a conic.
const (
	Ellipse            = "ellipse"
	ImaginaryEllipse   = "imaginary ellipse"
	Hyperbola          = "hyperbola"
	Parabola           = "parabola"
	Point              = "one point"
	CrossingLines      = "two crossing lines"
	ParallelLines      = "two parallel lines"
	ImaginaryParallels = "imaginary parallel lines"
	DoubleLine         = "double line"
)

// region classify
// Classify returns the affine type of a conic. It uses the determinant D of the
// 3 by 3 matrix, the determinant d and the trace t of the quadratic part, and
// K, the sum of the two principal 2 by 2 minors that use the last row.
func Classify(q Conic) (string, error) {
	a, b, c, d, e, f := q[0], q[1], q[2], q[3], q[4], q[5]
	if a.Sign() == 0 && b.Sign() == 0 && c.Sign() == 0 {
		return "", errors.New("the quadratic part is zero")
	}
	D := q.Det().Sign()
	dq := minor(a, b, b, c).Sign()
	switch {
	case D != 0 && dq > 0:
		if add(a, c).Sign()*D < 0 {
			return Ellipse, nil
		}
		return ImaginaryEllipse, nil
	case D != 0 && dq < 0:
		return Hyperbola, nil
	case D != 0:
		return Parabola, nil
	case dq > 0:
		return Point, nil
	case dq < 0:
		return CrossingLines, nil
	}
	switch K := add(minor(a, d, d, f), minor(c, e, e, f)).Sign(); {
	case K < 0:
		return ParallelLines, nil
	case K > 0:
		return ImaginaryParallels, nil
	}
	return DoubleLine, nil
}

// endregion classify

// region five-points
// Through returns the conic through five points (x, y). It reduces the 5 by 6
// system for a, b, c, d, e, f to echelon form, and fails when the solutions
// are not the multiples of one conic.
func Through(p [5][2]*big.Rat) (Conic, error) {
	two := big.NewRat(2, 1)
	var m [5][6]*big.Rat
	for i, pt := range p {
		x, y := pt[0], pt[1]
		m[i] = [6]*big.Rat{mul(x, x), mul(two, mul(x, y)), mul(y, y),
			mul(two, x), mul(two, y), big.NewRat(1, 1)}
	}
	var pivots []int
	row := 0
	for col := 0; col < 6 && row < 5; col++ {
		r := row
		for r < 5 && m[r][col].Sign() == 0 {
			r++
		}
		if r == 5 {
			continue
		}
		m[row], m[r] = m[r], m[row]
		inv := new(big.Rat).Inv(m[row][col])
		for j := col; j < 6; j++ {
			m[row][j] = mul(m[row][j], inv)
		}
		for i := 0; i < 5; i++ {
			if i != row && m[i][col].Sign() != 0 {
				g := new(big.Rat).Set(m[i][col])
				for j := col; j < 6; j++ {
					m[i][j] = sub(m[i][j], mul(g, m[row][j]))
				}
			}
		}
		pivots = append(pivots, col)
		row++
	}
	if row < 5 {
		return Conic{}, errors.New("the conic through the points is not unique")
	}
	free := 0
	for k, col := range pivots {
		if col == free {
			free = k + 1
		}
	}
	var q Conic
	for j := range q {
		q[j] = new(big.Rat)
	}
	q[free].SetInt64(1)
	for i, col := range pivots {
		q[col] = new(big.Rat).Neg(m[i][free])
	}
	return q, nil
}

// endregion five-points

// region line
// OnLine returns the coefficients (u, w, z) of F(p + t v) = u t^2 + 2w t + z,
// for the line through the point p with the direction v.
func OnLine(q Conic, p, v [2]*big.Rat) (u, w, z *big.Rat) {
	m := q.Matrix()
	P := [3]*big.Rat{p[0], p[1], big.NewRat(1, 1)}
	V := [3]*big.Rat{v[0], v[1], new(big.Rat)}
	form := func(x, y [3]*big.Rat) *big.Rat {
		s := new(big.Rat)
		for i := range 3 {
			for j := range 3 {
				s = add(s, mul(x[i], mul(m[i][j], y[j])))
			}
		}
		return s
	}
	return form(V, V), form(P, V), form(P, P)
}

// endregion line

// Proportional reports whether two conics differ by a nonzero factor.
func Proportional(q, r Conic) bool {
	for i := range q {
		for j := range r {
			if mul(q[i], r[j]).Cmp(mul(q[j], r[i])) != 0 {
				return false
			}
		}
	}
	nz := func(c Conic) bool {
		for _, x := range c {
			if x.Sign() != 0 {
				return true
			}
		}
		return false
	}
	return nz(q) && nz(r)
}
