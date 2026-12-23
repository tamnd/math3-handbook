// Package divisors computes with divisors: the order of a rational function in two variables along a line over F_p, the
// divisor of a rational function in one variable, and the group of divisors modulo given principal divisors.
package divisors

import "slices"

// This file serves G13, Chapter 9, "Line bundles and divisors".

// Poly is a polynomial in x and y over F_p: the coefficient of each monomial x^i y^j, between 0 and p-1.
type Poly map[[2]int]int

// inverse returns the inverse of a in F_p for a not 0.
func inverse(a, p int) int {
	b := 1
	for range p - 2 {
		b = b * a % p
	}
	return b
}

// Add returns f + g.
func (f Poly) Add(g Poly, p int) Poly {
	h := Poly{}
	for _, q := range []Poly{f, g} {
		for e, c := range q {
			h[e] = (h[e] + c) % p
			if h[e] == 0 {
				delete(h, e)
			}
		}
	}
	return h
}

// Mul returns f * g.
func (f Poly) Mul(g Poly, p int) Poly {
	h := Poly{}
	for e, c := range f {
		row := Poly{}
		for d, b := range g {
			row[[2]int{e[0] + d[0], e[1] + d[1]}] = b * c % p
		}
		h = h.Add(row, p)
	}
	return h
}

// Compose returns f(u, v).
func (f Poly) Compose(u, v Poly, p int) Poly {
	h := Poly{}
	for e, c := range f {
		m := Poly{{}: c}
		for range e[0] {
			m = m.Mul(u, p)
		}
		for range e[1] {
			m = m.Mul(v, p)
		}
		h = h.Add(m, p)
	}
	return h
}

// Degree returns the total degree of f, for f not 0.
func (f Poly) Degree() int {
	d := 0
	for e := range f {
		d = max(d, e[0]+e[1])
	}
	return d
}

// region order

// Order returns the order of the polynomial f along the line ax + by + c = 0 over F_p, for f and (a, b) not 0.
func Order(f Poly, a, b, c, p int) int {
	x, y := Poly{{1, 0}: 1}, Poly{{0, 1}: 1}
	if a == 0 {
		f, a, b = f.Compose(y, x, p), b, a // exchange x and y
	}
	r := inverse(a, p)
	x[[2]int{0, 1}] = (p - b) * r % p // x becomes x - (by + c)/a
	x[[2]int{0, 0}] = (p - c) * r % p
	n := -1
	for e := range f.Compose(x, y, p) {
		if n < 0 || e[0] < n {
			n = e[0]
		}
	}
	return n
}

// endregion

// Zeros returns the orders of the polynomial f in one variable at the closed points of the line over F_p. A point is given
// by its monic irreducible polynomial. Polynomials are the lists of their coefficients, the constant term first, and the
// last coefficient is not 0.
func Zeros(f []int, p int) map[string]int {
	out := map[string]int{}
	for d := 1; 2*d <= len(f)-1; d++ {
		h := make([]int, d+1)
		for h[d] = 1; h[d] == 1; next(h, p) {
			for q, ok := divide(f, h, p); ok; q, ok = divide(f, h, p) {
				f = q
				out[key(h)]++
			}
		}
	}
	if len(f) > 1 { // what remains is irreducible
		c := inverse(f[len(f)-1], p)
		h := slices.Clone(f)
		for i := range h {
			h[i] = h[i] * c % p
		}
		out[key(h)]++
	}
	return out
}

// next replaces the coefficients of h by the next ones, like the digits of a number.
func next(h []int, p int) {
	for i := range h {
		if h[i]++; h[i] < p {
			return
		}
		h[i] = 0
	}
}

// key writes a polynomial as a string, with one byte for each coefficient.
func key(h []int) string {
	b := make([]byte, len(h))
	for i, c := range h {
		b[i] = byte(c)
	}
	return string(b)
}

// divide returns f/h for a monic h, and whether h divides f.
func divide(f, h []int, p int) ([]int, bool) {
	n := len(f) - len(h)
	if n < 0 {
		return nil, false
	}
	f = slices.Clone(f)
	q := make([]int, n+1)
	for i := n; i >= 0; i-- {
		q[i] = f[i+len(h)-1]
		for j, c := range h {
			f[i+j] = (f[i+j] + (p-q[i])*c) % p
		}
	}
	return q, !slices.ContainsFunc(f, func(c int) bool { return c != 0 })
}

// region classgroup

// ClassGroup returns the quotient of Z^r by the rows as Z^free + Z/d_1 + Z/d_2 + ..., where 1 < d_1 | d_2 | ...
func ClassGroup(r int, rows [][]int) (free int, d []int) {
	free = r
	for t := 0; t < min(r, len(rows)) && pivot(rows, t); t++ {
		free--
		if rows[t][t] > 1 {
			d = append(d, rows[t][t])
		}
	}
	return free, d
}

// pivot looks at the rows and columns from t on. It makes the entry at (t, t) positive, the rest of its row and
// column 0, and all later entries multiples of it. It returns false if there are only zeros.
func pivot(a [][]int, t int) bool {
	for {
		i0, j0 := -1, -1 // the place of the smallest absolute value that is not 0
		for i := t; i < len(a); i++ {
			for j := t; j < len(a[i]); j++ {
				if a[i][j] != 0 && (i0 < 0 || abs(a[i][j]) < abs(a[i0][j0])) {
					i0, j0 = i, j
				}
			}
		}
		if i0 < 0 {
			return false
		}
		a[t], a[i0] = a[i0], a[t]
		for _, row := range a {
			row[t], row[j0] = row[j0], row[t]
		}
		if clear(a, t) {
			a[t][t] = abs(a[t][t])
			return true
		}
	}
}

// endregion

// clear subtracts multiples of row t and column t from the later ones. It returns true if this leaves zeros in row t and
// column t, and if a[t][t] divides all later entries. If not, there is a smaller entry now, or there is one after the next
// call.
func clear(a [][]int, t int) bool {
	d, done := a[t][t], true
	for i := t + 1; i < len(a); i++ {
		q := a[i][t] / d
		for j := t; j < len(a[i]); j++ {
			a[i][j] -= q * a[t][j]
		}
		done = done && a[i][t] == 0
	}
	for j := t + 1; j < len(a[t]); j++ {
		q := a[t][j] / d
		for i := t; i < len(a); i++ {
			a[i][j] -= q * a[i][t]
		}
		done = done && a[t][j] == 0
	}
	if !done {
		return false
	}
	for i := t + 1; i < len(a); i++ {
		for j := t + 1; j < len(a[i]); j++ {
			if a[i][j]%d != 0 {
				for l := range a[t] {
					a[t][l] += a[i][l]
				}
				return false
			}
		}
	}
	return true
}

func abs(a int) int {
	return max(a, -a)
}
