// Package regularity computes the cohomology of the ideal sheaves of monomial curves and of finite sets of points in
// projective space, and their regularity in the sense of Castelnuovo and Mumford.
package regularity

import (
	"github.com/tamnd/math3-handbook/examples/G14/cech"
	"github.com/tamnd/math3-handbook/examples/G14/projective"
)

// This file serves G14, Chapter 4, "Serre's finiteness and vanishing theorems".

// prime is the size of the field for the ranks. The matrices of a monomial curve have only the entries 0 and 1, with
// one 1 in each row, so their rank is the same over each field.
const prime = 32003

// Curve is the image of the line in P^n under (s : t) -> (s^(d-a) t^a), one coordinate for each exponent a. The
// exponents increase from 0 to the degree d, and their greatest common divisor is 1. There are at least 3 of them.
type Curve []int

// Degree returns the degree of the curve.
func (c Curve) Degree() int { return c[len(c)-1] }

// Smooth tells if the curve is isomorphic to the line.
func (c Curve) Smooth() bool { return c[1] == 1 && c[len(c)-2] == c.Degree()-1 }

// charts returns the functions on the two charts of the curve where the first and where the last coordinate is not 0.
// They have a basis of monomials, and the results tell if an exponent occurs. The second one counts from the other end.
func (c Curve) charts() (first, last func(e int) bool) {
	other := make([]int, len(c))
	for i, a := range c {
		other[len(c)-1-i] = c.Degree() - a
	}
	return semigroup(c), semigroup(other)
}

// semigroup returns the test for sums of the given numbers.
func semigroup(generators []int) func(e int) bool {
	var in func(e int) bool
	known := map[int]bool{0: true}
	in = func(e int) bool {
		if e < 0 {
			return false
		}
		if v, ok := known[e]; ok {
			return v
		}
		v := false
		for _, a := range generators {
			v = v || a > 0 && in(e-a)
		}
		known[e] = v
		return v
	}
	return in
}

// Line returns h^0 and h^1 of O_C(m), from the Čech complex of the two charts.
func (c Curve) Line(m int) (h0, h1 int) {
	first, last := c.charts()
	bound := (abs(m) + 2) * c.Degree() * c.Degree() // every larger exponent occurs on exactly one chart
	for e := -bound; e <= bound; e++ {
		switch a, b := first(e), last(m*c.Degree()-e); {
		case a && b:
			h0++
		case !a && !b:
			h1++
		}
	}
	return h0, h1
}

// Forms returns the rank of the map from the forms of degree m on P^n to the sections of O_C(m).
func (c Curve) Forms(m int) int {
	if m < 0 {
		return 0
	}
	var rows [][]int
	var walk func(i, left, e int)
	walk = func(i, left, e int) {
		if i == len(c)-1 {
			row := make([]int, m*c.Degree()+1)
			row[e+left*c[i]] = 1
			rows = append(rows, row)
			return
		}
		for k := 0; k <= left; k++ {
			walk(i+1, left-k, e+k*c[i])
		}
	}
	walk(0, m, 0)
	return cech.Rank(prime, rows)
}

// region ideal

// Ideal returns h^0, ..., h^n of the sheaf I(m), where I is the ideal sheaf of the curve in P^n.
func (c Curve) Ideal(m int) []int {
	space := projective.LineBundle(len(c)-1, m) // h^i of O(m) on P^n
	h0, h1 := c.Line(m)                         // h^i of O_C(m)
	rank := c.Forms(m)                          // the rank of H^0(O(m)) -> H^0(O_C(m))
	ideal := space
	ideal[0] -= rank
	ideal[1] += h0 - rank
	ideal[2] += h1
	return ideal
}

// endregion

// region regularity

// Regularity returns the least m such that h^i(I(m-i)) is 0 for all i > 0. The curve is not 0-regular, because
// O_C(-2) has classes in H^1.
func (c Curve) Regularity() int {
	m := 1
	for i := 1; i < len(c); i++ {
		if c.Ideal(m - i)[i] != 0 {
			m, i = m+1, 0 // m is too small: begin again
		}
	}
	return m
}

// endregion

// Curves lists the monomial curves of the given degree in P^3, one for each pair of a curve and its mirror image.
func Curves(degree int) []Curve {
	var out []Curve
	for a := 1; a < degree; a++ {
		for b := a + 1; b < degree && a+b <= degree; b++ {
			if gcd(gcd(a, b), degree) == 1 {
				out = append(out, Curve{0, a, b, degree})
			}
		}
	}
	return out
}

// Points returns h^1 of I(m), where I is the ideal sheaf of the given points of P^n over F_p. The points are different.
func Points(p int, points [][]int, m int) int {
	rows := make([][]int, len(points))
	for i, x := range points {
		var walk func(j, left, value int)
		walk = func(j, left, value int) {
			if j == len(x)-1 {
				rows[i] = append(rows[i], value*power(p, x[j], left)%p)
				return
			}
			for k := 0; k <= left; k++ {
				walk(j+1, left-k, value*power(p, x[j], k)%p)
			}
		}
		if m >= 0 {
			walk(0, m, 1)
		}
	}
	if m < 0 {
		return len(points)
	}
	return len(points) - cech.Rank(p, rows)
}

func power(p, x, e int) int {
	v := 1
	for ; e > 0; e-- {
		v = v * x % p
	}
	return v
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func abs(m int) int { return max(m, -m) }
