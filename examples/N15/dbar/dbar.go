// Package dbar finds least solutions of the equation du/dz̄ = f in one
// variable, for polynomials f in z and z̄, on the unit disc without a weight
// and on the plane with the weight exp(-|z|²).
package dbar

import (
	"math"
	"math/big"
)

// region least

// Poly is a polynomial in z and z̄: the key {a, b} stands for z^a z̄^b.
type Poly map[[2]int]*big.Rat

func (p Poly) add(a, b int, c *big.Rat) {
	k := [2]int{a, b}
	if p[k] == nil {
		p[k] = new(big.Rat)
	}
	if p[k].Add(p[k], c); p[k].Sign() == 0 {
		delete(p, k)
	}
}

// Moment gives the integral of |z|^(2k) divided by π.
type Moment func(k int) *big.Rat

// Disc is the moment for the unit disc, Plane for the weight exp(-|z|²).
func Disc(k int) *big.Rat { return big.NewRat(1, int64(k)+1) }

func Plane(k int) *big.Rat {
	return new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(k)))
}

// Least returns the solution of du/dz̄ = f that is orthogonal to all powers
// of z. The powers of z are orthogonal to each other.
func Least(f Poly, mu Moment) Poly {
	u := Poly{}
	for k, c := range f {
		a, b := k[0], k[1]+1
		c = new(big.Rat).Mul(c, big.NewRat(1, int64(b)))
		u.add(a, b, c)
		if m := a - b; m >= 0 { // subtract the projection to z^m
			q := new(big.Rat).Quo(mu(a), mu(m))
			u.add(m, 0, q.Neg(q.Mul(q, c)))
		}
	}
	return u
}

// Norm2 returns the integral of |p|² divided by π.
func Norm2(p Poly, mu Moment) *big.Rat {
	s := new(big.Rat)
	for k, c := range p {
		for l, d := range p {
			if k[0]+l[1] == k[1]+l[0] {
				t := new(big.Rat).Mul(c, d)
				s.Add(s, t.Mul(t, mu(k[0]+l[1])))
			}
		}
	}
	return s
}

// endregion

// region bound

// Bound is the right side of the estimate for f = 1 on the disc.
func Bound(t float64) float64 { return math.Pi * math.Expm1(t) / (t * t) }

// BestT finds the zero of the derivative of Bound: t e^t = 2 (e^t - 1).
func BestT() float64 {
	lo, hi := 1.0, 2.0
	for range 60 {
		t := (lo + hi) / 2
		if t*math.Exp(t) < 2*math.Expm1(t) {
			lo = t
		} else {
			hi = t
		}
	}
	return lo
}

// Quotient returns the largest value of ∫|u|² / ∫|f|² on the disc for the
// least solutions u and f = Σ a_j |z|^(2j) with j <= m.
func Quotient(m int) float64 {
	x := make([]float64, m+1)
	x[0] = 1
	q := 0.0
	for range 200 { // power iteration for B⁻¹A
		y := make([]float64, m+1)
		rows := make([][]float64, m+1)
		for j := range rows {
			rows[j] = make([]float64, m+1)
			for k := range x {
				y[j] += x[k] / float64((j+k+2)*(j+1)*(k+1))
				rows[j][k] = 1 / float64(j+k+1)
			}
		}
		x = solve(rows, y)
		q = 0
		for _, v := range x {
			q = max(q, math.Abs(v))
		}
		for j := range x {
			x[j] /= q
		}
	}
	return q
}

// endregion

// solve returns the solution of b x = y for a positive definite matrix b.
func solve(b [][]float64, y []float64) []float64 {
	n := len(y)
	for i := range n {
		for j := i + 1; j < n; j++ {
			c := b[j][i] / b[i][i]
			for k := i; k < n; k++ {
				b[j][k] -= c * b[i][k]
			}
			y[j] -= c * y[i]
		}
	}
	for i := n - 1; i >= 0; i-- {
		for k := i + 1; k < n; k++ {
			y[i] -= b[i][k] * y[k]
		}
		y[i] /= b[i][i]
	}
	return y
}
