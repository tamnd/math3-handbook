// Package chern computes Chern classes from Chern roots, the values of
// classes on the complex Grassmannians Gr_k(C^n), and the Chern numbers of
// complete intersections in CP^n, as in Chapter 5 of G11.
//
// A Poly is a polynomial with integer coefficients in at most MaxVars
// variables. The same type holds three kinds of polynomials: in the Chern
// roots y_1, ..., y_k, in the elementary symmetric polynomials e_1, ..., e_k,
// and in the classes s_i = c_i(gamma^*) of a Grassmannian. Entry i of a key
// is the power of the variable with index i + 1.
package chern

import (
	"fmt"
	"math/big"
	"slices"
	"strings"
)

// MaxVars is the largest number of variables of a Poly.
const MaxVars = 6

// Mono is an exponent vector.
type Mono [MaxVars]int

// Poly maps exponent vectors to coefficients. No coefficient is 0.
type Poly map[Mono]int64

// Const returns the constant polynomial c.
func Const(c int64) Poly {
	if c == 0 {
		return Poly{}
	}
	return Poly{Mono{}: c}
}

// Var returns the variable with index i + 1.
func Var(i int) Poly {
	var m Mono
	m[i] = 1
	return Poly{m: 1}
}

// Linear returns a_1 y_1 + ... + a_k y_k.
func Linear(a ...int64) Poly {
	p := Poly{}
	for i, c := range a {
		p = p.Add(Var(i).Scale(c))
	}
	return p
}

// Add returns p + q.
func (p Poly) Add(q Poly) Poly {
	r := Poly{}
	for m, c := range p {
		r[m] += c
	}
	for m, c := range q {
		r[m] += c
		if r[m] == 0 {
			delete(r, m)
		}
	}
	return r
}

// Scale returns c p.
func (p Poly) Scale(c int64) Poly {
	r := Poly{}
	if c == 0 {
		return r
	}
	for m, a := range p {
		r[m] = c * a
	}
	return r
}

// Mul returns p q.
func (p Poly) Mul(q Poly) Poly {
	r := Poly{}
	for m1, c1 := range p {
		for m2, c2 := range q {
			var m Mono
			for i := range m {
				m[i] = m1[i] + m2[i]
			}
			r[m] += c1 * c2
		}
	}
	for m, c := range r {
		if c == 0 {
			delete(r, m)
		}
	}
	return r
}

// Pow returns p^e for e >= 0.
func (p Poly) Pow(e int) Poly {
	r := Const(1)
	for range e {
		r = r.Mul(p)
	}
	return r
}

// weight is the degree of m, where the variable with index i + 1 has the
// weight i + 1 if weighted is true, and the weight 1 if it is false.
func weight(m Mono, weighted bool) int {
	d := 0
	for i, a := range m {
		if weighted {
			d += (i + 1) * a
		} else {
			d += a
		}
	}
	return d
}

// Part returns the part of p of degree d.
func (p Poly) Part(d int, weighted bool) Poly {
	r := Poly{}
	for m, c := range p {
		if weight(m, weighted) == d {
			r[m] = c
		}
	}
	return r
}

// Equal reports whether p = q.
func (p Poly) Equal(q Poly) bool {
	return len(p.Add(q.Scale(-1))) == 0
}

// lexLess reports whether a < b in the lexicographic order.
func lexLess(a, b Mono) bool {
	for i := range a {
		if a[i] != b[i] {
			return a[i] < b[i]
		}
	}
	return false
}

// Format writes p with the variables name1, name2, ..., the terms of high
// degree first, for example "9 c1^2 c2 + c2^2".
func (p Poly) Format(name string, weighted bool) string {
	keys := make([]Mono, 0, len(p))
	for m := range p {
		keys = append(keys, m)
	}
	slices.SortFunc(keys, func(a, b Mono) int {
		if da, db := weight(a, weighted), weight(b, weighted); da != db {
			return db - da
		}
		switch {
		case lexLess(b, a):
			return -1
		case lexLess(a, b):
			return 1
		}
		return 0
	})
	var s strings.Builder
	for j, m := range keys {
		c := p[m]
		switch {
		case j > 0 && c < 0:
			s.WriteString(" - ")
			c = -c
		case j > 0:
			s.WriteString(" + ")
		case c < 0:
			s.WriteString("-")
			c = -c
		}
		var vars []string
		for i, a := range m {
			switch {
			case a == 1:
				vars = append(vars, fmt.Sprintf("%s%d", name, i+1))
			case a > 1:
				vars = append(vars, fmt.Sprintf("%s%d^%d", name, i+1, a))
			}
		}
		if c != 1 || len(vars) == 0 {
			vars = append([]string{fmt.Sprint(c)}, vars...)
		}
		s.WriteString(strings.Join(vars, " "))
	}
	if s.Len() == 0 {
		return "0"
	}
	return s.String()
}

// region roots
// Total returns the total Chern class prod (1 + r) of a sum of line
// bundles with the first Chern classes r, one for each root.
func Total(roots []Poly) Poly {
	c := Const(1)
	for _, r := range roots {
		c = c.Mul(Const(1).Add(r))
	}
	return c
}

// SymRoots returns the roots a_1 y_1 + ... + a_k y_k, a_1 + ... + a_k = m,
// of Sym^m E for a bundle E of rank k with the roots y_1, ..., y_k.
func SymRoots(k, m int) []Poly {
	var out []Poly
	for _, a := range monomials(k, m, false) {
		r := Poly{}
		for i := range k {
			r = r.Add(Var(i).Scale(int64(a[i])))
		}
		out = append(out, r)
	}
	return out
}

// WedgeRoots returns the roots y_(i_1) + ... + y_(i_m), i_1 < ... < i_m,
// of Lambda^m E for a bundle E of rank k with the roots y_1, ..., y_k.
func WedgeRoots(k, m int) []Poly {
	var out []Poly
	for _, a := range monomials(k, m, false) {
		if slices.Max(a[:]) > 1 {
			continue
		}
		r := Poly{}
		for i := range k {
			r = r.Add(Var(i).Scale(int64(a[i])))
		}
		out = append(out, r)
	}
	return out
}

// EndRoots returns the roots y_j - y_i of End E = Hom(E, E).
func EndRoots(k int) []Poly {
	var out []Poly
	for i := range k {
		for j := range k {
			out = append(out, Var(j).Add(Var(i).Scale(-1)))
		}
	}
	return out
}

// endregion

// monomials lists the exponent vectors in the first n variables of degree d.
func monomials(n, d int, weighted bool) []Mono {
	var out []Mono
	var m Mono
	var rec func(i, rest int)
	rec = func(i, rest int) {
		if i == n {
			if rest == 0 {
				out = append(out, m)
			}
			return
		}
		w := 1
		if weighted {
			w = i + 1
		}
		for a := 0; a*w <= rest; a++ {
			m[i] = a
			rec(i+1, rest-a*w)
		}
		m[i] = 0
	}
	rec(0, d)
	return out
}

// Esym returns the elementary symmetric polynomial e_i in k variables.
func Esym(k, i int) Poly {
	p := Poly{}
	for _, m := range monomials(k, i, false) {
		if slices.Max(m[:]) <= 1 {
			p[m] = 1
		}
	}
	return p
}

// region elementary
// Elementary writes a symmetric polynomial p in y_1, ..., y_k as
// P(e_1, ..., e_k) by leading terms, as in the proof of lem:swhc-symmetric.
// The result P has the variables e_1, ..., e_k. An error means that p is
// not symmetric.
func Elementary(p Poly, k int) (Poly, error) {
	e := make([]Poly, k)
	for i := range k {
		e[i] = Esym(k, i+1)
	}
	rest := p.Add(Poly{})
	out := Poly{}
	for len(rest) > 0 {
		var lead Mono
		first := true
		for m := range rest {
			if first || lexLess(lead, m) {
				lead, first = m, false
			}
		}
		c := rest[lead]
		var beta Mono
		for j := range k {
			next := 0
			if j+1 < k {
				next = lead[j+1]
			}
			beta[j] = lead[j] - next
			if beta[j] < 0 {
				return nil, fmt.Errorf("chern: the polynomial is not symmetric")
			}
		}
		term := Const(c)
		for j := range k {
			term = term.Mul(e[j].Pow(beta[j]))
		}
		rest = rest.Add(term.Scale(-1))
		out = out.Add(Poly{beta: c})
	}
	return out, nil
}

// endregion

// Substitute returns P(e_1(y), ..., e_k(y)) for P in e_1, ..., e_k.
func Substitute(p Poly, k int) Poly {
	r := Poly{}
	for m, c := range p {
		t := Const(c)
		for j := range k {
			t = t.Mul(Esym(k, j+1).Pow(m[j]))
		}
		r = r.Add(t)
	}
	return r
}

// region grassmann
// Integral returns the value <p, [Gr_k(C^n)]> of a polynomial p in the
// classes s_i = c_i(gamma^*), 1 <= i <= k, for 1 <= k < n. Only the part of
// p of degree k(n - k) counts. The ring is Q[s_1, ..., s_k] modulo the parts
// q_j of degree j > n - k of the inverse of 1 + s_1 + ... + s_k, and s_k^(n-k)
// has the value 1. The program reduces by Gaussian elimination in the top
// degree, where the quotient has dimension 1.
func Integral(p Poly, k, n int) (*big.Rat, error) {
	if k < 1 || k >= n || k > MaxVars {
		return nil, fmt.Errorf("chern: need 1 <= k < n and k <= %d", MaxVars)
	}
	top := k * (n - k)
	basis := monomials(k, top, true)
	index := map[Mono]int{}
	for i, m := range basis {
		index[m] = i
	}
	vector := func(f Poly) []*big.Rat {
		v := make([]*big.Rat, len(basis))
		for i := range v {
			v[i] = new(big.Rat)
		}
		for m, c := range f.Part(top, true) {
			v[index[m]].SetInt64(c)
		}
		return v
	}
	// q_j = -(s_1 q_(j-1) + ... + s_k q_(j-k)), the parts of c(gamma^*)^(-1).
	q := []Poly{Const(1)}
	for j := 1; j <= top; j++ {
		qj := Poly{}
		for i := 1; i <= min(j, k); i++ {
			qj = qj.Add(Var(i - 1).Mul(q[j-i]).Scale(-1))
		}
		q = append(q, qj)
	}
	var rows [][]*big.Rat
	for j := n - k + 1; j <= top; j++ {
		for _, m := range monomials(k, top-j, true) {
			rows = append(rows, vector(q[j].Mul(Poly{m: 1})))
		}
	}
	pivots := echelon(rows, len(basis))
	if len(pivots) != len(basis)-1 {
		return nil, fmt.Errorf("chern: top degree has dimension %d", len(basis)-len(pivots))
	}
	free := -1
	for c := range basis {
		if _, ok := pivots[c]; !ok {
			free = c
		}
	}
	reduce := func(v []*big.Rat) *big.Rat {
		for c, r := range pivots {
			if v[c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(v[c])
			for i := range v {
				v[i].Sub(v[i], new(big.Rat).Mul(f, rows[r][i]))
			}
		}
		return v[free]
	}
	var unit Mono
	unit[k-1] = n - k
	u := reduce(vector(Poly{unit: 1}))
	if u.Sign() == 0 {
		return nil, fmt.Errorf("chern: s_k^(n-k) reduces to 0")
	}
	return new(big.Rat).Quo(reduce(vector(p)), u), nil
}

// echelon brings rows to reduced row echelon form in place and returns a map
// from each pivot column to its row.
func echelon(rows [][]*big.Rat, cols int) map[int]int {
	pivots := map[int]int{}
	r := 0
	for c := 0; c < cols && r < len(rows); c++ {
		p := -1
		for i := r; i < len(rows); i++ {
			if rows[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		rows[r], rows[p] = rows[p], rows[r]
		inv := new(big.Rat).Inv(rows[r][c])
		for j := range cols {
			rows[r][j].Mul(rows[r][j], inv)
		}
		for i := range rows {
			if i == r || rows[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(rows[i][c])
			for j := range cols {
				rows[i][j].Sub(rows[i][j], new(big.Rat).Mul(f, rows[r][j]))
			}
		}
		pivots[c] = r
		r++
	}
	return pivots
}

// endregion
