// Package forms computes with differential forms with polynomial coefficients on R^n, for G4, Chapter 8. A form is a
// sparse map from increasing index sets I = {i_1 < ... < i_k} to polynomials, the coefficients of dx^I. The package
// has the wedge product with the sign of a permutation, the pullback by a polynomial map, the interior product, the
// exterior derivative and the Lie derivative from its product rule, so that d∘d = 0, the product rule of d and the
// formula of Cartan can be tested on random forms with exact integer arithmetic.
package forms

import (
	"fmt"
	"math/bits"
	"math/rand"
	"sort"
	"strings"
)

// MaxVars is the largest dimension n of the space R^n of the forms.
const MaxVars = 8

// Exp is the exponent vector of a monomial x_1^{e_1} ... x_n^{e_n}.
type Exp [MaxVars]uint8

// Poly is a polynomial with integer coefficients: a map from exponent vectors to nonzero coefficients.
type Poly map[Exp]int64

// Const returns the constant polynomial c.
func Const(c int64) Poly {
	p := Poly{}
	if c != 0 {
		p[Exp{}] = c
	}
	return p
}

// Var returns the coordinate x_i, with i counted from 0.
func Var(i int) Poly {
	var e Exp
	e[i] = 1
	return Poly{e: 1}
}

// Monomial returns c x^e.
func Monomial(c int64, e Exp) Poly {
	p := Poly{}
	if c != 0 {
		p[e] = c
	}
	return p
}

// addTo adds c x^e to p and drops the term when its coefficient becomes 0.
func (p Poly) addTo(e Exp, c int64) {
	v := p[e] + c
	if v == 0 {
		delete(p, e)
	} else {
		p[e] = v
	}
}

// Add returns p + q.
func (p Poly) Add(q Poly) Poly {
	out := Poly{}
	for e, c := range p {
		out.addTo(e, c)
	}
	for e, c := range q {
		out.addTo(e, c)
	}
	return out
}

// Scale returns c p.
func (p Poly) Scale(c int64) Poly {
	out := Poly{}
	for e, a := range p {
		out.addTo(e, c*a)
	}
	return out
}

// Mul returns p q.
func (p Poly) Mul(q Poly) Poly {
	out := Poly{}
	for e, a := range p {
		for f, b := range q {
			var g Exp
			for i := range g {
				g[i] = e[i] + f[i]
			}
			out.addTo(g, a*b)
		}
	}
	return out
}

// Deriv returns the partial derivative of p in x_i.
func (p Poly) Deriv(i int) Poly {
	out := Poly{}
	for e, c := range p {
		if e[i] == 0 {
			continue
		}
		f := e
		f[i]--
		out.addTo(f, c*int64(e[i]))
	}
	return out
}

// Compose returns p(F_1, ..., F_n), the polynomial p with x_i replaced by the polynomial F[i].
func (p Poly) Compose(F []Poly) Poly {
	out := Poly{}
	for e, c := range p {
		term := Const(c)
		for i := 0; i < len(F); i++ {
			for k := uint8(0); k < e[i]; k++ {
				term = term.Mul(F[i])
			}
		}
		out = out.Add(term)
	}
	return out
}

// Eval returns p(x).
func (p Poly) Eval(x []float64) float64 {
	s := 0.0
	for e, c := range p {
		t := float64(c)
		for i, xi := range x {
			for k := uint8(0); k < e[i]; k++ {
				t *= xi
			}
		}
		s += t
	}
	return s
}

// Equal reports whether p = q.
func (p Poly) Equal(q Poly) bool {
	return len(p.Add(q.Scale(-1))) == 0
}

// String writes p with the variables x1, ..., xn, the terms in a fixed order.
func (p Poly) String() string {
	if len(p) == 0 {
		return "0"
	}
	keys := make([]Exp, 0, len(p))
	for e := range p {
		keys = append(keys, e)
	}
	sort.Slice(keys, func(a, b int) bool {
		da, db := degree(keys[a]), degree(keys[b])
		if da != db {
			return da > db
		}
		for i := 0; i < MaxVars; i++ {
			if keys[a][i] != keys[b][i] {
				return keys[a][i] > keys[b][i]
			}
		}
		return false
	})
	var sb strings.Builder
	for k, e := range keys {
		c := p[e]
		switch {
		case k > 0 && c < 0:
			sb.WriteString(" - ")
			c = -c
		case k > 0:
			sb.WriteString(" + ")
		case c < 0:
			sb.WriteString("-")
			c = -c
		}
		var vs []string
		for i := 0; i < MaxVars; i++ {
			for j := uint8(0); j < e[i]; j++ {
				vs = append(vs, fmt.Sprintf("x%d", i+1))
			}
		}
		if c != 1 || len(vs) == 0 {
			vs = append([]string{fmt.Sprint(c)}, vs...)
		}
		sb.WriteString(strings.Join(vs, "*"))
	}
	return sb.String()
}

func degree(e Exp) int {
	d := 0
	for _, a := range e {
		d += int(a)
	}
	return d
}

// region algebra

// Form is a k-form on R^n with polynomial coefficients. The key of a term is the increasing index set I as a bit
// mask, bit i for dx_{i+1}, and its value is the coefficient of dx^I.
type Form struct {
	N, K int
	C    map[uint32]Poly
}

// NewForm returns the zero k-form on R^n.
func NewForm(n, k int) Form { return Form{N: n, K: k, C: map[uint32]Poly{}} }

// Fn returns the 0-form f.
func Fn(n int, f Poly) Form { return NewForm(n, 0).Plus(0, f) }

// Plus adds the term f dx^I, with I given as a bit mask, and returns the form.
func (w Form) Plus(I uint32, f Poly) Form {
	g := w.C[I].Add(f)
	if len(g) == 0 {
		delete(w.C, I)
	} else {
		w.C[I] = g
	}
	return w
}

// Sign returns the sign of the permutation p of 0, ..., len(p)-1: +1 for an even and -1 for an odd count of
// inversions.
func Sign(p []int) int {
	s := 1
	for i := range p {
		for j := i + 1; j < len(p); j++ {
			if p[i] > p[j] {
				s = -s
			}
		}
	}
	return s
}

// wedgeSign returns the sign of dx^I ∧ dx^J = sign dx^{I∪J}, which is 0 when I and J meet. It is the sign of the
// shuffle that sorts the indices of I followed by those of J, (-1) to the count of pairs i in I, j in J with i > j.
func wedgeSign(I, J uint32) int {
	if I&J != 0 {
		return 0
	}
	s := 1
	for j := J; j != 0; j &= j - 1 {
		low := uint32(1)<<bits.TrailingZeros32(j) - 1
		if bits.OnesCount32(I&^low&^(low+1))%2 == 1 {
			s = -s
		}
	}
	return s
}

// Add returns w + v, two forms of one degree.
func (w Form) Add(v Form) Form {
	out := NewForm(w.N, w.K)
	for I, f := range w.C {
		out.Plus(I, f)
	}
	for I, f := range v.C {
		out.Plus(I, f)
	}
	return out
}

// Wedge returns w ∧ v: the products of the coefficients times dx^I ∧ dx^J = ± dx^{I∪J}.
func (w Form) Wedge(v Form) Form {
	out := NewForm(w.N, w.K+v.K)
	for I, f := range w.C {
		for J, g := range v.C {
			if s := wedgeSign(I, J); s != 0 {
				out.Plus(I|J, f.Mul(g).Scale(int64(s)))
			}
		}
	}
	return out
}

// Pullback returns F^*w for the polynomial map F: R^m -> R^n with the components F[0], ..., F[n-1]: each term
// f dx^I becomes (f∘F) dF^{i_1} ∧ ... ∧ dF^{i_k}, with dF^i = sum_j (∂F^i/∂y^j) dy^j.
func (w Form) Pullback(F []Poly, m int) Form {
	out := NewForm(m, w.K)
	for I, f := range w.C {
		term := Fn(m, f.Compose(F))
		for i := 0; i < w.N; i++ {
			if I&(1<<i) != 0 {
				term = term.Wedge(Diff(m, F[i]))
			}
		}
		out = out.Add(term)
	}
	return out
}

// Value returns w_x(v_1, ..., v_k) = sum_I f_I(x) det(v_j^{i}) with i in I, the rows of I of the vectors v_j.
func (w Form) Value(x []float64, v [][]float64) float64 {
	s := 0.0
	for I, f := range w.C {
		var rows []int
		for i := 0; i < w.N; i++ {
			if I&(1<<i) != 0 {
				rows = append(rows, i)
			}
		}
		s += f.Eval(x) * minor(rows, v)
	}
	return s
}

// minor returns the determinant of the k x k matrix (v_j^{rows[a]}), by the sum over permutations.
func minor(rows []int, v [][]float64) float64 {
	k := len(rows)
	perm := make([]int, k)
	for i := range perm {
		perm[i] = i
	}
	s := 0.0
	var walk func(a int)
	walk = func(a int) {
		if a == k {
			t := float64(Sign(perm))
			for j := 0; j < k; j++ {
				t *= v[j][rows[perm[j]]]
			}
			s += t
			return
		}
		for b := a; b < k; b++ {
			perm[a], perm[b] = perm[b], perm[a]
			walk(a + 1)
			perm[a], perm[b] = perm[b], perm[a]
		}
	}
	walk(0)
	return s
}

// endregion

// region d

// Diff returns the 1-form df = sum_i (∂f/∂x_i) dx_i on R^n.
func Diff(n int, f Poly) Form {
	out := NewForm(n, 1)
	for i := 0; i < n; i++ {
		out.Plus(1<<i, f.Deriv(i))
	}
	return out
}

// D returns dw = sum_I df_I ∧ dx^I, the exterior derivative in coordinates.
func (w Form) D() Form {
	out := NewForm(w.N, w.K+1)
	for I, f := range w.C {
		for i := 0; i < w.N; i++ {
			if s := wedgeSign(1<<i, I); s != 0 {
				out.Plus(I|1<<i, f.Deriv(i).Scale(int64(s)))
			}
		}
	}
	return out
}

// Interior returns i_X w for the field X with the components X[0], ..., X[n-1]: the term f dx^I with
// I = {i_1 < ... < i_k} gives sum_r (-1)^(r-1) f X^{i_r} dx^{I minus i_r}.
func (w Form) Interior(X []Poly) Form {
	out := NewForm(w.N, w.K-1)
	for I, f := range w.C {
		s := int64(1)
		for i := 0; i < w.N; i++ {
			if I&(1<<i) != 0 {
				out.Plus(I&^(1<<i), f.Mul(X[i]).Scale(s))
				s = -s
			}
		}
	}
	return out
}

// Lie returns L_X w from the product rule, without d i_X + i_X d: the term f dx^{i_1} ∧ ... ∧ dx^{i_k} gives
// (Xf) dx^I plus the sum over r of f dx^{i_1} ∧ ... ∧ dX^{i_r} ∧ ... ∧ dx^{i_k}, since L_X dx^i = d(X^i).
func (w Form) Lie(X []Poly) Form {
	out := NewForm(w.N, w.K)
	for I, f := range w.C {
		Xf := Poly{}
		for i := 0; i < w.N; i++ {
			Xf = Xf.Add(X[i].Mul(f.Deriv(i)))
		}
		out.Plus(I, Xf)
		for r := 0; r < w.N; r++ {
			if I&(1<<r) == 0 {
				continue
			}
			term := Fn(w.N, f)
			for i := 0; i < w.N; i++ {
				switch {
				case i == r:
					term = term.Wedge(Diff(w.N, X[i]))
				case I&(1<<i) != 0:
					term = term.Wedge(NewForm(w.N, 1).Plus(1<<i, Const(1)))
				}
			}
			out = out.Add(term)
		}
	}
	return out
}

// endregion

// Equal reports whether w = v.
func (w Form) Equal(v Form) bool {
	return w.K == v.K && len(w.Add(v.Scale(-1)).C) == 0
}

// Scale returns c w.
func (w Form) Scale(c int64) Form {
	out := NewForm(w.N, w.K)
	for I, f := range w.C {
		out.Plus(I, f.Scale(c))
	}
	return out
}

// String writes w as a sum of terms (f) dx_I, the index sets in increasing order of their bit masks.
func (w Form) String() string {
	if len(w.C) == 0 {
		return "0"
	}
	keys := make([]uint32, 0, len(w.C))
	for I := range w.C {
		keys = append(keys, I)
	}
	sort.Slice(keys, func(a, b int) bool { return keys[a] < keys[b] })
	var terms []string
	for _, I := range keys {
		var dx []string
		for i := 0; i < w.N; i++ {
			if I&(1<<i) != 0 {
				dx = append(dx, fmt.Sprintf("dx%d", i+1))
			}
		}
		f := w.C[I].String()
		if len(dx) == 0 {
			terms = append(terms, "("+f+")")
		} else {
			terms = append(terms, "("+f+") "+strings.Join(dx, "^"))
		}
	}
	return strings.Join(terms, " + ")
}

// RandomPoly returns a polynomial in n variables with up to terms terms of degree at most deg and coefficients
// in [-3, 3].
func RandomPoly(r *rand.Rand, n, deg, terms int) Poly {
	p := Poly{}
	for t := 0; t < terms; t++ {
		var e Exp
		for d := r.Intn(deg + 1); d > 0; d-- {
			e[r.Intn(n)]++
		}
		p.addTo(e, int64(r.Intn(7)-3))
	}
	return p
}

// RandomForm returns a k-form on R^n with a random polynomial coefficient on each dx^I.
func RandomForm(r *rand.Rand, n, k, deg, terms int) Form {
	w := NewForm(n, k)
	for I := uint32(0); I < 1<<n; I++ {
		if bits.OnesCount32(I) == k {
			w.Plus(I, RandomPoly(r, n, deg, terms))
		}
	}
	return w
}
