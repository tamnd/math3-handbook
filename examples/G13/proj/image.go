package proj

import "slices"

// Form is a form over F_p in several variables. It maps the exponents of a monomial, one byte for each variable, to a
// coefficient from 1 to p-1.
type Form map[string]int

// Monomials returns the exponents of all monomials of degree d in n variables, from x_0^d on.
func Monomials(n, d int) []string {
	if n == 1 {
		return []string{string([]byte{byte(d)})}
	}
	var out []string
	for e := d; e >= 0; e-- {
		for _, m := range Monomials(n-1, d-e) {
			out = append(out, string([]byte{byte(e)})+m)
		}
	}
	return out
}

func degree(f Form) int {
	d := 0
	for m := range f {
		for _, e := range []byte(m) {
			d += int(e)
		}
		break
	}
	return d
}

func product(p int, f, g Form) Form {
	h := Form{}
	for a, c := range f {
		for b, d := range g {
			m := []byte(a)
			for i := range m {
				m[i] += b[i]
			}
			h[string(m)] = (h[string(m)] + c*d) % p
			if h[string(m)] == 0 {
				delete(h, string(m))
			}
		}
	}
	return h
}

// Value returns the value of f at the vector v.
func (f Form) Value(p int, v []int) int {
	s := 0
	for m, c := range f {
		for i, e := range []byte(m) {
			for range e {
				c = c * v[i] % p
			}
		}
		s += c
	}
	return s % p
}

// region image

// Image returns a basis of the forms G of degree d over F_p such that G(ls[0], ..., ls[r]) is in the ideal of the forms
// fs. The fs and the linear forms ls have n variables.
func Image(p, n int, fs, ls []Form, d int) []Form {
	basis, names := Monomials(n, d), Monomials(len(ls), d)
	// A row is the vector of a form of degree d in the x_i, followed by a vector in the monomials G.
	row := func(f Form) []int {
		v := make([]int, len(basis)+len(names))
		for i, m := range basis {
			v[i] = f[m]
		}
		return v
	}
	var rows [][]int
	for _, f := range fs {
		if d < degree(f) {
			continue
		}
		for _, m := range Monomials(n, d-degree(f)) {
			rows = append(rows, row(product(p, f, Form{m: 1})))
		}
	}
	for j, m := range names {
		g := Form{string(make([]byte, n)): 1}
		for i, e := range []byte(m) {
			for range e {
				g = product(p, g, ls[i])
			}
		}
		v := row(g)
		v[len(basis)+j] = 1
		rows = append(rows, v)
	}
	var out []Form
	for _, v := range echelon(p, rows) {
		if slices.ContainsFunc(v[:len(basis)], func(c int) bool { return c != 0 }) {
			continue
		}
		g := Form{}
		for j, c := range v[len(basis):] {
			if c != 0 {
				g[names[j]] = c
			}
		}
		out = append(out, g)
	}
	return out
}

// endregion

// echelon returns the nonzero rows of the reduced echelon form over F_p.
func echelon(p int, rows [][]int) [][]int {
	r := 0
	for c := 0; r < len(rows) && c < len(rows[0]); c++ {
		k := r
		for k < len(rows) && rows[k][c] == 0 {
			k++
		}
		if k == len(rows) {
			continue
		}
		rows[r], rows[k] = rows[k], rows[r]
		u := inverse(p, rows[r][c])
		for j := range rows[r] {
			rows[r][j] = rows[r][j] * u % p
		}
		for i := range rows {
			if q := rows[i][c]; i != r && q != 0 {
				for j := range rows[i] {
					rows[i][j] = (rows[i][j] + (p-q)*rows[r][j]) % p
				}
			}
		}
		r++
	}
	return rows[:r]
}

func inverse(p, a int) int {
	for b := 1; b < p; b++ {
		if a*b%p == 1 {
			return b
		}
	}
	panic("no inverse")
}
