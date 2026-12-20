// Package ecc is the package of T4, Chapter 7: scalar multiplication by
// doubling and adding and by the Montgomery ladder, Lenstra's elliptic curve
// method of factoring, and toy versions of the elliptic curve Diffie-Hellman
// exchange and of ECDSA.
//
// The toy exchange and the toy signatures are NOT SECURE. Their curve has a
// 61-bit prime field, so a discrete logarithm takes about 2^31 steps, and the
// code makes no attempt to run in constant time. They are here to check the
// formulas of the chapter, never to protect data.
//
// Points and curves are those of the package ellcurve, over F_p or Z/nZ:
//
//	E := ellcurve.NewFp(101, 0, 0, 0, 1, 1)         // y^2 = x^3 + x + 1 over F_101
//	G := E.PointInt(8, 4)                           // a point of order 105
//	A, _, _, _ := ecc.DoubleAdd(E, big.NewInt(6), G) // (11, 38)
package ecc

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// Curve is a Weierstrass curve over F_p or Z/nZ, and Point is a point on it.
type (
	Curve = ellcurve.Curve[*big.Int]
	Point = ellcurve.Point[*big.Int]
)

// Add is P + Q by the rule of the chapter for Z/nZ. When x1 = x2 and
// y1 != y2 it does not use the tangent: then y1 + y2 is 0, and the sum is
// O, or y1 + y2 is not a unit, and its gcd with n is a factor of n. Over a
// field this is the group law, as in ellcurve.Add.
func Add(E *Curve, P, Q Point) (Point, error) {
	if !P.Inf && !Q.Inf && E.F.Equal(P.X, Q.X) && !E.F.Equal(P.Y, Q.Y) {
		s := E.F.Add(P.Y, Q.Y)
		if E.F.Equal(s, E.F.Zero()) {
			return E.O(), nil
		}
		if _, err := E.F.Inv(s); err != nil {
			return E.O(), err
		}
	}
	return E.Add(P, Q)
}

// region double-add
// DoubleAdd is nP for n >= 0, by doubling and adding along the binary
// digits of n from the left. It also returns the number of doublings and
// the number of additions it made.
func DoubleAdd(E *Curve, n *big.Int, P Point) (Point, int, int, error) {
	if n.Sign() == 0 {
		return E.O(), 0, 0, nil
	}
	R, dbl, add := P, 0, 0 // the leading digit 1 gives R = P
	for i := n.BitLen() - 2; i >= 0; i-- {
		var err error
		if R, err = Add(E, R, R); err != nil {
			return R, dbl, add, err
		}
		dbl++
		if n.Bit(i) == 1 {
			if R, err = Add(E, R, P); err != nil {
				return R, dbl, add, err
			}
			add++
		}
	}
	return R, dbl, add, nil
}

// endregion

// region ladder
// Ladder is nP for n >= 0 by the Montgomery ladder. Every digit of n costs
// one addition and one doubling, whatever its value, and R1 - R0 = P
// before and after each step.
func Ladder(E *Curve, n *big.Int, P Point) (Point, error) {
	R0, R1 := E.O(), P
	for i := n.BitLen() - 1; i >= 0; i-- {
		var err error
		if n.Bit(i) == 0 {
			if R1, err = Add(E, R0, R1); err == nil {
				R0, err = Add(E, R0, R0)
			}
		} else {
			if R0, err = Add(E, R0, R1); err == nil {
				R1, err = Add(E, R1, R1)
			}
		}
		if err != nil {
			return R0, err
		}
	}
	return R0, nil
}

// endregion
