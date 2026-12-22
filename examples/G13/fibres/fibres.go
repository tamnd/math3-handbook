// Package fibres computes the fibres of Spec Z[x]/(f) over the prime numbers without a factorization of f, and it counts
// the solutions of x^2 + y^2 = 1 with values in Z/m.
package fibres

import "github.com/tamnd/math3-handbook/examples/G13/spec"

// This file serves G13, Chapter 4, "Morphisms and fibre products".

// Points describes the points of a fibre that have the residue field F_(p^Deg) and the multiplicity Mult.
type Points struct {
	Deg, Mult int
	N         int // how many such points there are
}

func gcd(R spec.Poly, a, b []int) []int {
	d, _, _ := spec.Gcd(R, a, b)
	return d
}

func deg(a []int) int { return len(a) - 1 }

// powMod returns a^n modulo g.
func powMod(R spec.Poly, a []int, n int, g []int) []int {
	_, a = R.DivMod(a, g)
	r := R.Const(1)
	for ; n > 0; n /= 2 {
		if n%2 == 1 {
			_, r = R.DivMod(R.Mul(r, a), g)
		}
		_, a = R.DivMod(R.Mul(a, a), g)
	}
	return r
}

// Fibre returns the points of Spec F_p[x]/(f). The coefficient of x^i in f has the index i. The second result is false
// when p divides all coefficients: then the fibre is the whole line over F_p.
func Fibre(f []int, p int) ([]Points, bool) {
	var out []Points
	R := spec.Poly{P: p}
	if R.IsZero(R.Reduce(f)) {
		return nil, false
	}
	// region fibre
	g := R.Reduce(f)
	x := []int{0, 1}
	minusX, frob := []int{0, -1}, x
	for d := 1; deg(g) > 0; d++ {
		frob = powMod(R, frob, p, g) // x^(p^d) modulo g
		h := gcd(R, g, R.Add(frob, minusX))
		for e := 1; deg(h) > 0; e++ { // h: the factors of degree d that occur e times or more
			g, _ = R.DivMod(g, h)
			next := gcd(R, g, h)
			if n := (deg(h) - deg(next)) / d; n > 0 {
				out = append(out, Points{Deg: d, Mult: e, N: n})
			}
			h = next
		}
	}
	// endregion
	return out, true
}

// Count returns the number of pairs (x, y) in Z/m with x^2 + y^2 = 1.
func Count(m int) int {
	// region count
	roots := make([]int, m) // roots[s] is the number of x in Z/m with x^2 = s
	for x := range m {
		roots[x*x%m]++
	}
	n := 0
	for s := range m {
		n += roots[s] * roots[(1-s+m)%m]
	}
	return n
	// endregion
}
