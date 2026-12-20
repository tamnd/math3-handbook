package height

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// ErrNotIntegral is returned for a curve whose coefficients a1, ..., a6 are
// not all integers, or for a point that is not on the curve.
var ErrNotIntegral = errors.New("height: the curve needs integer coefficients and the point must lie on it")

// Forms are the quartic forms Phi and Psi with x(2P) = Phi(X, Z)/Psi(X, Z)
// when x(P) = X/Z: their coefficients of X^4, X^3 Z, ..., Z^4.
type Forms struct {
	Phi, Psi [5]*big.Int
}

// Duplication is the pair of forms of a Weierstrass equation, from its
// quantities b2, b4, b6, b8:
//
//	Phi = X^4 - b4 X^2 Z^2 - 2 b6 X Z^3 - b8 Z^4
//	Psi = 4 X^3 Z + b2 X^2 Z^2 + 2 b4 X Z^3 + b6 Z^4
func Duplication(E *ellcurve.Curve[*big.Rat]) (Forms, error) {
	inv := E.Invariants()
	b := [4]*big.Int{}
	for i, r := range []*big.Rat{inv.B2, inv.B4, inv.B6, inv.B8} {
		if !r.IsInt() {
			return Forms{}, ErrNotIntegral
		}
		b[i] = new(big.Int).Set(r.Num())
	}
	n := func(k int64) *big.Int { return big.NewInt(k) }
	m := func(k int64, x *big.Int) *big.Int { return new(big.Int).Mul(n(k), x) }
	return Forms{
		Phi: [5]*big.Int{n(1), n(0), m(-1, b[1]), m(-2, b[2]), m(-1, b[3])},
		Psi: [5]*big.Int{n(0), n(4), b[0], m(2, b[1]), b[2]},
	}, nil
}

// Resultant is the determinant R of the 8 x 8 Sylvester matrix of Phi and Psi.
// Every common divisor of Phi(X, Z) and Psi(X, Z) with X, Z coprime divides R.
func (f Forms) Resultant() *big.Int {
	M := make([][]*big.Rat, 8)
	for r := range 8 {
		M[r] = make([]*big.Rat, 8)
		for c := range 8 {
			M[r][c] = new(big.Rat)
		}
		row, s := f.Phi, r
		if r >= 4 {
			row, s = f.Psi, r-4
		}
		for k, a := range row {
			M[r][s+k].SetInt(a)
		}
	}
	det := big.NewRat(1, 1)
	for c := range 8 { // Gaussian elimination over Q
		p := c
		for p < 8 && M[p][c].Sign() == 0 {
			p++
		}
		if p == 8 {
			return new(big.Int)
		}
		if p != c {
			M[p], M[c] = M[c], M[p]
			det.Neg(det)
		}
		det.Mul(det, M[c][c])
		for r := c + 1; r < 8; r++ {
			t := new(big.Rat).Quo(M[r][c], M[c][c])
			for k := c; k < 8; k++ {
				M[r][k].Sub(M[r][k], new(big.Rat).Mul(t, M[c][k]))
			}
		}
	}
	return det.Num()
}

func eval(a [5]*big.Int, X, Z *big.Int) *big.Int {
	s, xp := new(big.Int), big.NewInt(1)
	zp := make([]*big.Int, 5)
	zp[0] = big.NewInt(1)
	for k := 1; k < 5; k++ {
		zp[k] = new(big.Int).Mul(zp[k-1], Z)
	}
	for k := 4; k >= 0; k-- { // the term a[k] X^(4-k) Z^k
		t := new(big.Int).Mul(a[k], xp)
		s.Add(s, t.Mul(t, zp[k]))
		xp = new(big.Int).Mul(xp, X)
	}
	return s
}

// region double
// DoubleX takes x(P) = X/Z in lowest terms to x(2P) = X2/Z2 in lowest terms,
// with Z2 >= 0 and Z2 = 0 when 2P = O. The common factor of Phi and Psi
// divides R, so the gcd is taken with R and never with the large values.
func (f Forms) DoubleX(X, Z, R *big.Int) (X2, Z2 *big.Int) {
	X2, Z2 = eval(f.Phi, X, Z), eval(f.Psi, X, Z)
	g := new(big.Int).GCD(nil, nil, new(big.Int).Abs(R), new(big.Int).Abs(X2))
	g.GCD(nil, nil, g, new(big.Int).Abs(Z2))
	if g.Sign() > 0 && g.Cmp(big.NewInt(1)) != 0 {
		X2.Quo(X2, g)
		Z2.Quo(Z2, g)
	}
	if Z2.Sign() < 0 {
		X2.Neg(X2)
		Z2.Neg(Z2)
	}
	return X2, Z2
}

// endregion

// region canonical
// Canonical lists h(2^k P)/4^k for k = 0, ..., n. These tend to the
// canonical height of P, and the error at step k is at most c_E/(3 * 4^k).
func Canonical(E *ellcurve.Curve[*big.Rat], P ellcurve.Point[*big.Rat], n int) ([]float64, error) {
	f, err := Duplication(E)
	if err != nil || !E.OnCurve(P) {
		return nil, ErrNotIntegral
	}
	out := make([]float64, 0, n+1)
	if P.Inf {
		return append(out, make([]float64, n+1)...), nil
	}
	R := f.Resultant()
	X, Z := new(big.Int).Set(P.X.Num()), new(big.Int).Set(P.X.Denom())
	scale := 1.0
	for k := 0; k <= n; k++ {
		if Z.Sign() == 0 { // 2^k P = O, so P has finite order
			out = append(out, 0)
			continue
		}
		h := LogAbs(Z)
		if X.Sign() != 0 && X.CmpAbs(Z) > 0 {
			h = LogAbs(X)
		}
		out = append(out, h/scale)
		X, Z = f.DoubleX(X, Z, R)
		scale *= 4
	}
	return out, nil
}

// endregion
