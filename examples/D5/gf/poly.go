package gf

import "slices"

// Poly is a polynomial over a field, the coefficient of x^i at index i. The functions return polynomials without zeros
// at the end, and accept such zeros. The zero polynomial has length 0 and degree -1.
type Poly []int

func trim(a Poly) Poly {
	for len(a) > 0 && a[len(a)-1] == 0 {
		a = a[:len(a)-1]
	}
	return a
}

// Deg returns the degree, and -1 for the zero polynomial.
func (a Poly) Deg() int { return len(trim(a)) - 1 }

// Coeff returns the coefficient of x^i, which is 0 above the degree.
func (a Poly) Coeff(i int) int {
	if i < len(a) {
		return a[i]
	}
	return 0
}

// PolyAdd returns a + b.
func (f *Field) PolyAdd(a, b Poly) Poly {
	s := make(Poly, max(len(a), len(b)))
	for i := range s {
		s[i] = f.Add(a.Coeff(i), b.Coeff(i))
	}
	return trim(s)
}

// PolyScale returns c a.
func (f *Field) PolyScale(c int, a Poly) Poly {
	s := make(Poly, len(a))
	for i, v := range a {
		s[i] = f.Mul(c, v)
	}
	return trim(s)
}

// PolySub returns a - b.
func (f *Field) PolySub(a, b Poly) Poly { return f.PolyAdd(a, f.PolyScale(f.Neg(1), b)) }

// PolyMul returns ab.
func (f *Field) PolyMul(a, b Poly) Poly {
	a, b = trim(a), trim(b)
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	s := make(Poly, len(a)+len(b)-1)
	for i, v := range a {
		for j, w := range b {
			s[i+j] = f.Add(s[i+j], f.Mul(v, w))
		}
	}
	return s
}

// PolyDivMod returns the quotient and the remainder of a by b. It panics when b = 0.
func (f *Field) PolyDivMod(a, b Poly) (quo, rem Poly) {
	b = trim(b)
	if len(b) == 0 {
		panic("gf: division by the zero polynomial")
	}
	rem = slices.Clone(trim(a))
	quo = make(Poly, max(0, len(rem)-len(b)+1))
	inv := f.Inv(b[len(b)-1])
	// region divmod
	for i := len(quo) - 1; i >= 0; i-- {
		c := f.Mul(rem[i+len(b)-1], inv) // the next coefficient of the quotient
		quo[i] = c
		for j, v := range b {
			rem[i+j] = f.Sub(rem[i+j], f.Mul(c, v))
		}
	}
	// endregion
	return quo, trim(rem)
}

// PolyMod returns the remainder of a by b.
func (f *Field) PolyMod(a, b Poly) Poly {
	_, r := f.PolyDivMod(a, b)
	return r
}

// PolyMonic returns a divided by its leading coefficient, and 0 for a = 0.
func (f *Field) PolyMonic(a Poly) Poly {
	a = trim(a)
	if len(a) == 0 {
		return nil
	}
	return f.PolyScale(f.Inv(a[len(a)-1]), a)
}

// PolyGCD returns the monic greatest common divisor of a and b, and 0 when both are 0.
func (f *Field) PolyGCD(a, b Poly) Poly {
	for a, b = trim(a), trim(b); len(b) > 0; {
		a, b = b, f.PolyMod(a, b)
	}
	return f.PolyMonic(a)
}

// PolyDerivative returns the formal derivative of a.
func (f *Field) PolyDerivative(a Poly) Poly {
	if len(a) < 2 {
		return nil
	}
	s := make(Poly, len(a)-1)
	for i := range s {
		s[i] = f.Mul((i+1)%f.P, a[i+1])
	}
	return trim(s)
}

// PolyPowMod returns a^e modulo b for e >= 0.
func (f *Field) PolyPowMod(a Poly, e int, b Poly) Poly {
	r := f.PolyMod(Poly{1}, b)
	for a = f.PolyMod(a, b); e > 0; e >>= 1 {
		if e&1 == 1 {
			r = f.PolyMod(f.PolyMul(r, a), b)
		}
		a = f.PolyMod(f.PolyMul(a, a), b)
	}
	return r
}

// Step is a row of Euclid's algorithm on a and b: R = S a + T b.
type Step struct{ R, S, T Poly }

// Euclid returns the rows of the extended algorithm of Euclid. Row 0 is (a, 1, 0), row 1 is (b, 0, 1), and row i+1 is
// row i-1 minus the quotient of R_(i-1) by R_i times row i. The last row has R = 0, and R in the row before it is a
// greatest common divisor, not made monic. For b = 0 there are two rows.
func (f *Field) Euclid(a, b Poly) []Step {
	// region euclid
	rows := []Step{{trim(a), Poly{1}, nil}, {trim(b), nil, Poly{1}}}
	for i := 1; len(rows[i].R) > 0; i++ {
		u, v := rows[i-1], rows[i]
		quo, rem := f.PolyDivMod(u.R, v.R)
		rows = append(rows, Step{rem,
			f.PolySub(u.S, f.PolyMul(quo, v.S)),
			f.PolySub(u.T, f.PolyMul(quo, v.T))})
	}
	return rows
	// endregion
}

// Eval returns a(x), by Horner's rule.
func (f *Field) Eval(a Poly, x int) int {
	s := 0
	for i := len(a) - 1; i >= 0; i-- {
		s = f.Add(f.Mul(s, x), a[i])
	}
	return s
}

// FromRoots returns the product of x - r over the listed r.
func (f *Field) FromRoots(roots []int) Poly {
	s := Poly{1}
	for _, r := range roots {
		s = f.PolyMul(s, Poly{f.Neg(r), 1})
	}
	return s
}

// Interpolate returns the polynomial of degree less than len(xs) with the value ys[i] at xs[i]. It panics when two of
// the xs are equal. It uses O(n^2) operations of the field.
func (f *Field) Interpolate(xs, ys []int) Poly {
	if len(xs) != len(ys) {
		panic("gf: Interpolate needs as many values as points")
	}
	// region interpolate
	all := f.FromRoots(xs)
	sum := make(Poly, len(xs))
	for i, x := range xs {
		part := make(Poly, len(xs)) // the quotient of all by x - xs[i], by Horner's rule
		c := 0
		for j := len(xs) - 1; j >= 0; j-- {
			c = f.Add(f.Mul(c, x), all[j+1])
			part[j] = c
		}
		w := f.Div(ys[i], f.Eval(part, x))
		for j, v := range part {
			sum[j] = f.Add(sum[j], f.Mul(w, v))
		}
	}
	return trim(sum)
	// endregion
}

// Chien returns the exponents k, 0 <= k < q-1, with a(g^k) = 0, in increasing order. It does not look at 0. It panics
// when a = 0.
func (f *Field) Chien(a Poly) []int {
	a = trim(a)
	if len(a) == 0 {
		panic("gf: every element is a root of the zero polynomial")
	}
	var out []int
	// region chien
	term := slices.Clone(a) // term[i] = a_i g^(ik)
	for k := range f.Q - 1 {
		s := 0
		for i := range term {
			s = f.Add(s, term[i])
			term[i] = f.Mul(term[i], f.Exp(i))
		}
		if s == 0 {
			out = append(out, k)
		}
	}
	// endregion
	return out
}

// Roots returns the roots of a in the field, 0 first and then by their logarithms. It panics when a = 0.
func (f *Field) Roots(a Poly) []int {
	var out []int
	ks := f.Chien(a)
	if a[0] == 0 {
		out = append(out, 0)
	}
	for _, k := range ks {
		out = append(out, f.Exp(k))
	}
	return out
}

// MinPoly returns the minimal polynomial of a over the subfield with r elements.
func (f *Field) MinPoly(a, r int) Poly {
	f.degreeOver(r)
	roots := []int{a}
	for b := f.Pow(a, r); b != a; b = f.Pow(b, r) {
		roots = append(roots, b)
	}
	return f.FromRoots(roots)
}

// Irreducible reports whether a, of any degree, is irreducible over the field, by Rabin's test.
func (f *Field) Irreducible(a Poly) bool {
	m := a.Deg()
	if m < 1 {
		return false
	}
	x := Poly{0, 1}
	pow := []Poly{f.PolyMod(x, a)} // pow[i] = x^(q^i) modulo a
	for i := range m {
		pow = append(pow, f.PolyPowMod(pow[i], f.Q, a))
	}
	if !slices.Equal(pow[m], pow[0]) {
		return false
	}
	for _, l := range PrimeFactors(m) {
		if f.PolyGCD(f.PolySub(pow[m/l], x), a).Deg() != 0 {
			return false
		}
	}
	return true
}

// Primitive reports whether a is a primitive polynomial over the field. It does not assume that a is irreducible. It
// panics when q^m does not fit in 62 bits, m the degree.
func (f *Field) Primitive(a Poly) bool {
	a = trim(a)
	m := len(a) - 1
	if m < 1 || a[m] != 1 || a[0] == 0 {
		return false
	}
	n := 1
	for range m {
		if n > 1<<62/f.Q {
			panic("gf: q^m is too large")
		}
		n *= f.Q
	}
	n--
	// region primitive
	x, one := Poly{0, 1}, Poly{1}
	if !slices.Equal(f.PolyPowMod(x, n, a), one) { // n = q^m - 1
		return false
	}
	for _, l := range PrimeFactors(n) {
		if slices.Equal(f.PolyPowMod(x, n/l, a), one) {
			return false
		}
	}
	return true
	// endregion
}

// OrderOfX returns the least e >= 1 with x^e = 1 modulo a, by repeated multiplication. It panics when a is constant or
// a(0) = 0, since then no e exists or every e does.
func (f *Field) OrderOfX(a Poly) int {
	a = trim(a)
	if len(a) < 2 || a[0] == 0 {
		panic("gf: x has no order modulo this polynomial")
	}
	x, one := Poly{0, 1}, Poly{1}
	s := f.PolyMod(x, a)
	e := 1
	for ; !slices.Equal(s, one); e++ {
		s = f.PolyMod(f.PolyMul(s, x), a)
	}
	return e
}
