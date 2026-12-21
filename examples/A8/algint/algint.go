// Package algint checks that the values of the central characters of a character table are algebraic integers,
// with the polynomial of their companions, and finds the cells of a table where the class lemma of Burnside applies.
package algint

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A8/characters"
)

// This file serves A8, Chapter 7, "Algebraic integers and Burnside's p^a q^b theorem".

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Companion is c(z^j) for the number a = c(z) of Q(z), z = exp(2 pi i / m): each power z^k becomes z^(jk).
func Companion(a characters.Cyc, j int) characters.Cyc {
	b := characters.Int(a.M, 0)
	for k, c := range a.C {
		i := (j * k) % a.M
		b.C[i].Add(b.C[i], c)
	}
	return b
}

// CompanionPoly is the product of x - c(z^j) over the j from 1 to m that are prime to m, for a = c(z), as a list of
// rational coefficients, lowest first. It fails when a coefficient is not rational.
func CompanionPoly(a characters.Cyc) ([]*big.Rat, error) {
	// region companion-poly
	m := a.M
	p := []characters.Cyc{characters.Int(m, 1)}
	for j := 1; j <= m; j++ {
		if gcd(j, m) != 1 {
			continue
		}
		aj := Companion(a, j)
		q := make([]characters.Cyc, len(p)+1)
		for i := range q {
			q[i] = characters.Int(m, 0)
		}
		for i, c := range p {
			q[i+1] = q[i+1].Add(c)
			q[i] = q[i].Sub(aj.Mul(c))
		}
		p = q
	}
	out := make([]*big.Rat, len(p))
	for i, c := range p {
		r, ok := c.Rational()
		if !ok {
			return nil, fmt.Errorf("the coefficient of x^%d is not rational", i)
		}
		out[i] = r
	}
	return out, nil
	// endregion
}

// Integral tells whether the polynomial of the companions of a has integer coefficients. Then a is an algebraic
// integer. A rational number is one exactly when it is an integer, and the polynomial is not needed.
func Integral(a characters.Cyc) (bool, error) {
	if r, ok := a.Rational(); ok {
		return r.IsInt(), nil
	}
	p, err := CompanionPoly(a)
	if err != nil {
		return false, err
	}
	for _, c := range p {
		if !c.IsInt() {
			return false, nil
		}
	}
	return true, nil
}

// Central is the table of the central characters for a character table T of the group of cl: its entry n, k is
// |C_k| chi_n(g_k) / chi_n(1), where C_k is the class k and g_k its representative. It fails when an entry is not
// an algebraic integer by the test of Integral.
func Central(cl characters.Classes, T [][]characters.Cyc) ([][]characters.Cyc, error) {
	// region central
	omega := make([][]characters.Cyc, len(T))
	for n, chi := range T {
		d, _ := chi[0].Rational()
		for k, v := range chi {
			r := new(big.Rat).Quo(big.NewRat(int64(cl.Size[k]), 1), d)
			w := v.Scale(r)
			ok, err := Integral(w)
			if err != nil {
				return nil, err
			}
			if !ok {
				return nil, fmt.Errorf("the value of row %d at class %d is not an algebraic integer", n, k)
			}
			omega[n] = append(omega[n], w)
		}
	}
	return omega, nil
	// endregion
}

// Cell is a place in a character table where the class size and the degree are coprime: the row of chi and the
// class of g. Zero tells whether chi(g) = 0; otherwise |chi(g)| = chi(1).
type Cell struct {
	Row, Class int
	Zero       bool
}

// ClassLemma lists the cells of the table T of the group of cl where |C| and chi(1) are coprime, and checks that
// the value there is 0 or has the absolute value chi(1). It fails at a cell where neither holds.
func ClassLemma(cl characters.Classes, T [][]characters.Cyc) ([]Cell, error) {
	// region class-lemma
	var cells []Cell
	for n, chi := range T {
		d, _ := chi[0].Rational()
		deg := d.Num().Int64()
		for k, v := range chi {
			if gcd(cl.Size[k], int(deg)) != 1 {
				continue
			}
			zero := characters.Equal(v, characters.Int(v.M, 0))
			full := characters.Equal(v.Mul(v.Conj()), characters.Int(v.M, deg*deg))
			if !zero && !full {
				return nil, fmt.Errorf("row %d, class %d: the value is not 0 and not of modulus %d", n, k, deg)
			}
			cells = append(cells, Cell{n, k, zero})
		}
	}
	return cells, nil
	// endregion
}
