// Package curves holds the algorithms of G6 Chapter 8. Relations finds the
// polynomial relations of two functions with poles at one point only, from
// their Laurent series (alg:acrv-relation). Genus gives the genus of an
// irreducible plane curve from its degree and the numbers delta of its singular
// points (alg:acrv-genus). All arithmetic is exact.
package curves

import (
	"errors"
	"math/big"
)

// Series is z^-Pole (C[0] + C[1] z + C[2] z^2 + ...) with C[0] != 0.
type Series struct {
	Pole int
	C    []*big.Rat
}

// Monomial is the function f^I g^J.
type Monomial struct{ I, J int }

// Monomials lists the f^i g^j with a i + b j <= n, by increasing pole order.
func Monomials(a, b, n int) []Monomial {
	var ms []Monomial
	for m := 0; m <= n; m++ {
		for j := 0; b*j <= m; j++ {
			if (m-b*j)%a == 0 {
				ms = append(ms, Monomial{(m - b*j) / a, j})
			}
		}
	}
	return ms
}

// region relation

// Relations returns the monomials of pole order at most n and a basis of the
// linear relations between them. Each series needs n + 1 coefficients.
func Relations(f, g Series, n int) ([]Monomial, [][]*big.Rat, error) {
	if f.Pole < 1 || g.Pole < 1 || len(f.C) <= n || len(g.C) <= n {
		return nil, nil, errors.New("curves: no pole or too few coefficients")
	}
	ms := Monomials(f.Pole, g.Pole, n)
	rows := make([][]*big.Rat, n+1) // rows[k] holds the coefficients of z^(k-n)
	for k := range rows {
		rows[k] = make([]*big.Rat, len(ms))
	}
	for c, m := range ms {
		s := power(f.C, m.I, power(g.C, m.J, one(n)))
		shift := n - f.Pole*m.I - g.Pole*m.J
		for k := range rows {
			rows[k][c] = new(big.Rat)
			if k >= shift {
				rows[k][c].Set(s[k-shift])
			}
		}
	}
	return ms, kernel(rows, len(ms)), nil
}

// endregion

// one returns the series 1 with n + 1 coefficients.
func one(n int) []*big.Rat {
	s := make([]*big.Rat, n+1)
	for k := range s {
		s[k] = new(big.Rat)
	}
	s[0].SetInt64(1)
	return s
}

// power returns s c^e, up to the length of s.
func power(c []*big.Rat, e int, s []*big.Rat) []*big.Rat {
	for ; e > 0; e-- {
		p := make([]*big.Rat, len(s))
		for k := range p {
			p[k] = new(big.Rat)
			for i := 0; i <= k; i++ {
				p[k].Add(p[k], new(big.Rat).Mul(c[i], s[k-i]))
			}
		}
		s = p
	}
	return s
}

// kernel returns a basis of the solutions of rows * x = 0 in n unknowns. In
// each basis vector the last nonzero entry is 1.
func kernel(rows [][]*big.Rat, n int) [][]*big.Rat {
	var pivots []int
	r := 0
	var basis [][]*big.Rat
	for c := 0; c < n; c++ {
		p := r
		for p < len(rows) && rows[p][c].Sign() == 0 {
			p++
		}
		if p == len(rows) {
			v := make([]*big.Rat, n)
			for k := range v {
				v[k] = new(big.Rat)
			}
			v[c].SetInt64(1)
			for i, q := range pivots {
				v[q].Neg(rows[i][c])
			}
			basis = append(basis, v)
			continue
		}
		rows[r], rows[p] = rows[p], rows[r]
		inv := new(big.Rat).Inv(rows[r][c])
		for k := range rows[r] {
			rows[r][k] = new(big.Rat).Mul(rows[r][k], inv)
		}
		for i := range rows {
			if i == r || rows[i][c].Sign() == 0 {
				continue
			}
			t := new(big.Rat).Set(rows[i][c])
			for k := range rows[i] {
				rows[i][k] = new(big.Rat).Sub(rows[i][k], new(big.Rat).Mul(t, rows[r][k]))
			}
		}
		pivots = append(pivots, c)
		r++
	}
	return basis
}

// region genus

// Genus returns (d - 1)(d - 2)/2 minus the sum of the numbers delta.
func Genus(d int, deltas ...int) (int, error) {
	if d < 1 {
		return 0, errors.New("curves: the degree must be positive")
	}
	g := (d - 1) * (d - 2) / 2
	for _, x := range deltas {
		if x < 0 {
			return 0, errors.New("curves: a negative delta")
		}
		g -= x
	}
	if g < 0 {
		return 0, errors.New("curves: no irreducible curve has these data")
	}
	return g, nil
}

// endregion

// Gaps returns the positive integers that are not of the form a i + b j with
// i, j >= 0, for coprime a, b >= 1. Their number is delta for a point with one
// branch on which the affine coordinates have the orders a and b and generate
// all orders.
func Gaps(a, b int) []int {
	var gaps []int
	for m := 1; m < a*b; m++ {
		ok := false
		for j := 0; b*j <= m; j++ {
			ok = ok || (m-b*j)%a == 0
		}
		if !ok {
			gaps = append(gaps, m)
		}
	}
	return gaps
}
