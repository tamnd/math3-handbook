// Package hilbert computes the Hilbert functions and Hilbert series of
// monomial ideals and the Hilbert-Samuel function of a plane curve at the
// origin, for Chapter 9 of volume A7.
package hilbert

// Monomial holds the exponents of a monomial, one for each variable.
type Monomial []int

// region monomial

// divides reports whether the monomial a divides the monomial b.
func divides(a, b Monomial) bool {
	for i := range a {
		if a[i] > b[i] {
			return false
		}
	}
	return true
}

// Function counts the monomials of degree n >= 0 in r >= 1 variables that
// no generator divides.
func Function(r int, gens []Monomial, n int) int {
	m, count := make(Monomial, r), 0
	var fill func(i, left int)
	fill = func(i, left int) {
		m[i] = left
		if i == r-1 {
			for _, g := range gens {
				if divides(g, m) {
					return
				}
			}
			count++
			return
		}
		for a := 0; a <= left; a++ {
			m[i] = a
			fill(i+1, left-a)
		}
	}
	fill(0, n)
	return count
}

// endregion

// region series

// Numerator returns the coefficients of N(t), where N(t)/(1-t)^r is the
// Hilbert series of the quotient by the ideal of the generators.
func Numerator(gens []Monomial) []int {
	if len(gens) == 0 {
		return []int{1}
	}
	last, rest := gens[len(gens)-1], gens[:len(gens)-1]
	degree := 0
	for _, a := range last {
		degree += a
	}
	colon := make([]Monomial, len(rest)) // the ideal (rest : last)
	for i, g := range rest {
		colon[i] = make(Monomial, len(g))
		for j := range g {
			colon[i][j] = max(g[j]-last[j], 0)
		}
	}
	p, q := Numerator(rest), Numerator(colon)
	out := make([]int, max(len(p), len(q)+degree))
	copy(out, p)
	for i, c := range q {
		out[i+degree] -= c
	}
	return out
}

// endregion

// region samuel

// Curve holds the nonzero coefficients of f, with the key {i, j} for x^i y^j.
type Curve map[[2]int]int

// Order returns the least degree of a term of f, for f not zero.
func Order(f Curve) int {
	s := -1
	for m, c := range f {
		if d := m[0] + m[1]; c != 0 && (s < 0 || d < s) {
			s = d
		}
	}
	return s
}

// Samuel returns the length of A/m^n for the local ring A of the curve
// f = 0 at the origin, for f not zero with f(0, 0) = 0.
func Samuel(f Curve, n int) int {
	s, total := Order(f), 0
	for i := 0; i < n; i++ {
		total += min(i+1, s)
	}
	return total
}

// endregion
