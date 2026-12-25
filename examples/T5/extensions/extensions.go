// Package extensions computes in finite extensions of Q_p that are given by an
// unramified step and an Eisenstein step, and it lists totally ramified
// extensions of a small degree.
package extensions

import "fmt"

// region type

// Elem is an element of the ring of integers: Elem[j][i] is the coefficient of
// z^i Pi^j, where z generates the unramified step and Pi is the uniformizer.
type Elem [][]int

// Field is the extension L of Q_p, computed modulo p^N. The polynomial A of
// degree f is monic and irreducible modulo p, and G[j] is the coefficient of
// x^j in the Eisenstein polynomial of degree E over Q_p[z]/(A).
type Field struct {
	P, N, M int // M = p^N
	F, E    int
	A       []int
	G       [][]int
}

// endregion

// New makes the field. All coefficients are integers, lowest degree first. The
// leading coefficients 1 of a and of g are left out.
func New(p, n int, a []int, g [][]int) (*Field, error) {
	k := &Field{P: p, N: n, M: 1, F: len(a), E: len(g), A: a, G: g}
	for i := 0; i < n; i++ {
		k.M *= p
		if k.M > 1<<30 {
			return nil, fmt.Errorf("extensions: precision %d is too large for p = %d", n, p)
		}
	}
	if k.F < 1 || k.E < 1 || n < 2 {
		return nil, fmt.Errorf("extensions: empty polynomial or precision below 2")
	}
	for j, c := range g {
		if len(c) != k.F {
			return nil, fmt.Errorf("extensions: coefficient %d has %d entries, want %d", j, len(c), k.F)
		}
		if k.low(c) < 1 || (j == 0 && k.low(c) != 1) {
			return nil, fmt.Errorf("extensions: not an Eisenstein polynomial")
		}
	}
	return k, nil
}

// val is the valuation of c, at most N.
func (k *Field) val(c int) int {
	c %= k.M
	if c == 0 {
		return k.N
	}
	v := 0
	for ; c%k.P == 0; c /= k.P {
		v++
	}
	return v
}

// low is the smallest valuation in a row of coefficients.
func (k *Field) low(row []int) int {
	v := k.N
	for _, c := range row {
		v = min(v, k.val(c))
	}
	return v
}

func (k *Field) mod(c int) int { return ((c % k.M) + k.M) % k.M }

// Zero is the element 0.
func (k *Field) Zero() Elem {
	x := make(Elem, k.E)
	for j := range x {
		x[j] = make([]int, k.F)
	}
	return x
}

// Int is the integer c as an element.
func (k *Field) Int(c int) Elem {
	x := k.Zero()
	x[0][0] = k.mod(c)
	return x
}

// Pi is the uniformizer.
func (k *Field) Pi() Elem {
	if k.E == 1 { // x + G[0] has the root -G[0]
		x := k.Zero()
		for i, c := range k.G[0] {
			x[0][i] = k.mod(-c)
		}
		return x
	}
	x := k.Zero()
	x[1][0] = 1
	return x
}

// Add is x + c*y.
func (k *Field) Add(x Elem, c int, y Elem) Elem {
	r := k.Zero()
	for j := range r {
		for i := range r[j] {
			r[j][i] = k.mod(x[j][i] + k.mod(c)*y[j][i])
		}
	}
	return r
}

// mulLow multiplies two elements of the unramified step.
func (k *Field) mulLow(x, y []int) []int {
	r := make([]int, 2*k.F-1)
	for i, a := range x {
		for j, b := range y {
			r[i+j] = k.mod(r[i+j] + a*b)
		}
	}
	for d := 2*k.F - 2; d >= k.F; d-- {
		for i, a := range k.A {
			r[d-k.F+i] = k.mod(r[d-k.F+i] - r[d]*k.mod(a))
		}
	}
	return r[:k.F]
}

// region mul

// Mul multiplies two elements: first as polynomials in Pi, then it replaces
// each power Pi^d with d >= E from the top down by the Eisenstein polynomial.
func (k *Field) Mul(x, y Elem) Elem {
	r := make(Elem, 2*k.E-1)
	for d := range r {
		r[d] = make([]int, k.F)
	}
	add := func(d, sign int, row []int) {
		for i, c := range row {
			r[d][i] = k.mod(r[d][i] + sign*c)
		}
	}
	for i := range x {
		for j := range y {
			add(i+j, 1, k.mulLow(x[i], y[j]))
		}
	}
	for d := 2*k.E - 2; d >= k.E; d-- {
		for j, g := range k.G {
			add(d-k.E+j, -1, k.mulLow(r[d], g))
		}
	}
	return r[:k.E]
}

// Val is the valuation v_L(x), at most E*N.
func (k *Field) Val(x Elem) int {
	v := k.E * k.N
	for j, row := range x {
		if low := k.low(row); low < k.N {
			v = min(v, k.E*low+j)
		}
	}
	return v
}

// endregion

// region inv

// Inv inverts a unit. The power x^(q-2) is the inverse modulo Pi, and each
// step y -> y(2 - xy) doubles the number of correct digits.
func (k *Field) Inv(x Elem) (Elem, error) {
	if k.Val(x) != 0 {
		return nil, fmt.Errorf("extensions: not a unit")
	}
	q := 1
	for i := 0; i < k.F; i++ {
		q *= k.P
	}
	y := k.Int(1)
	for b, n := x, q-2; n > 0; n /= 2 {
		if n%2 == 1 {
			y = k.Mul(y, b)
		}
		b = k.Mul(b, b)
	}
	for good := 1; good < k.E*k.N; good *= 2 {
		y = k.Mul(y, k.Add(k.Int(2), -1, k.Mul(x, y)))
	}
	return y, nil
}

// endregion

// Eval is the value at x of the polynomial with integer coefficients h, lowest
// degree first.
func (k *Field) Eval(h []int, x Elem) Elem {
	v := k.Int(h[len(h)-1])
	for i := len(h) - 2; i >= 0; i-- {
		v = k.Add(k.Int(h[i]), 1, k.Mul(v, x))
	}
	return v
}

// region roots

// Roots counts the roots in O_L of a monic separable integer polynomial h, given
// without the leading 1. A class t modulo Pi^m is dropped if v(h(t)) < m. It is
// decided by Newton's method if v(h(t)) > 2v(h'(t)) and m > v(h'(t)). Else it is
// split into q classes modulo Pi^(m+1).
func (k *Field) Roots(h []int) (int, error) {
	h = append(append([]int{}, h...), 1)
	dh := make([]int, len(h)-1)
	for i := range dh {
		dh[i] = (i + 1) * h[i+1]
	}
	count, classes, step := 0, []Elem{k.Zero()}, k.Int(1)
	for m := 1; len(classes) > 0; m++ {
		if 2*m > k.E*k.N {
			return 0, fmt.Errorf("extensions: precision %d is too small", k.N)
		}
		var next []Elem
		for _, t := range classes {
			for _, c := range k.residues() {
				s := k.Add(t, 1, k.Mul(c, step))
				v := k.Val(k.Eval(h, s))
				if v < m {
					continue
				}
				if d := k.Val(k.Eval(dh, s)); v <= 2*d || m <= d {
					next = append(next, s)
				} else if v-d >= m {
					count++
				}
			}
		}
		classes, step = next, k.Mul(step, k.Pi())
	}
	return count, nil
}

// endregion

// residues lists one element for each class of the residue field.
func (k *Field) residues() []Elem {
	out := []Elem{k.Zero()}
	for i := 0; i < k.F; i++ {
		var next []Elem
		for _, x := range out {
			for c := 0; c < k.P; c++ {
				y := k.Zero()
				copy(y[0], x[0])
				y[0][i] = c
				next = append(next, y)
			}
		}
		out = next
	}
	return out
}

// region list

// Class is a class of isomorphic totally ramified extensions of Q_p.
type Class struct {
	G      []int // an Eisenstein polynomial, lowest degree first, without the 1
	D      int   // the number d(L)
	Aut    int   // the number of automorphisms
	Number int   // how many polynomials of the search give this class
}

// List goes through the Eisenstein polynomials of degree n with coefficients
// modulo p^m and puts each into a class: g belongs to the class of L exactly
// if g has a root in L.
func List(p, n, m, prec int) ([]Class, error) {
	var classes []Class
	var fields []*Field
	for _, g := range eisenstein(p, n, m) {
		d, found := D(p, g), false
		for i := range classes {
			if classes[i].D != d {
				continue
			}
			r, err := fields[i].Roots(g)
			if err != nil {
				return nil, err
			}
			if r > 0 {
				classes[i].Number++
				found = true
				break
			}
		}
		if found {
			continue
		}
		rows := make([][]int, n)
		for j, c := range g {
			rows[j] = []int{c}
		}
		k, err := New(p, prec, []int{0}, rows)
		if err != nil {
			return nil, err
		}
		aut, err := k.Roots(g)
		if err != nil {
			return nil, err
		}
		classes, fields = append(classes, Class{g, d, aut, 1}), append(fields, k)
	}
	return classes, nil
}

// endregion

// D is d(L) = min(n v(i a_i) + i - 1) for an Eisenstein polynomial over Z_p.
func D(p int, g []int) int {
	n, best := len(g), -1
	for i := 1; i <= n; i++ {
		c := i
		if i < n {
			c *= g[i]
		}
		if c == 0 {
			continue
		}
		v := 0
		for ; c%p == 0; c /= p {
			v++
		}
		if s := n*v + i - 1; best < 0 || s < best {
			best = s
		}
	}
	return best
}

// eisenstein lists the Eisenstein polynomials of degree n over Z with the
// coefficients 0 <= c < p^m.
func eisenstein(p, n, m int) [][]int {
	top := 1
	for i := 0; i < m; i++ {
		top *= p
	}
	out := [][]int{{}}
	for i := 0; i < n; i++ {
		var next [][]int
		for _, g := range out {
			for c := 0; c < top; c += p {
				if i == 0 && c%(p*p) == 0 {
					continue
				}
				next = append(next, append(append([]int{}, g...), c))
			}
		}
		out = next
	}
	return out
}
