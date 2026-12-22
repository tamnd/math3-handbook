// Package maps computes with rational maps between projective spaces that are given by forms with integer coefficients.
// It composes maps and cancels the common factor, and it finds the points of a quadric from one of its points.
package maps

// This file serves G7, Chapter 3, "Morphisms and rational maps".

// Poly is a polynomial with integer coefficients in the variables x_0, x_1, .... A Poly of level 0 is the integer c. A
// Poly of level n > 0 is the sum of t[i] * x_{n-1}^i, where the t[i] have level n-1 and the last one is not 0.
type Poly struct {
	n, c int
	t    []Poly
}

// Map is a rational map from P^n to P^m, given by m+1 forms of one degree in n+1 variables.
type Map []Poly

// Const returns the constant polynomial c.
func Const(c int) Poly { return Poly{c: c} }

// X returns the variable x_i.
func X(i int) Poly { return Poly{n: i + 1, t: []Poly{Const(0).lift(i), Const(1).lift(i)}} }

// IsZero reports whether p is 0.
func (p Poly) IsZero() bool { return p.c == 0 && len(p.t) == 0 }

// lift returns p as a polynomial of level n or higher.
func (p Poly) lift(n int) Poly {
	for p.n < n {
		q := Poly{n: p.n + 1}
		if !p.IsZero() {
			q.t = []Poly{p}
		}
		p = q
	}
	return p
}

// same lifts both polynomials to the higher level of the two.
func same(p, q Poly) (Poly, Poly) { return p.lift(q.n), q.lift(p.n) }

// trim drops the zero coefficients at the top.
func (p Poly) trim() Poly {
	for len(p.t) > 0 && p.t[len(p.t)-1].IsZero() {
		p.t = p.t[:len(p.t)-1]
	}
	return p
}

// Add returns p + q.
func (p Poly) Add(q Poly) Poly {
	p, q = same(p, q)
	r := Poly{n: p.n, c: p.c + q.c}
	for i := range max(len(p.t), len(q.t)) {
		s := Const(0).lift(p.n - 1)
		if i < len(p.t) {
			s = s.Add(p.t[i])
		}
		if i < len(q.t) {
			s = s.Add(q.t[i])
		}
		r.t = append(r.t, s)
	}
	return r.trim()
}

// Mul returns p * q.
func (p Poly) Mul(q Poly) Poly {
	p, q = same(p, q)
	r := Poly{n: p.n, c: p.c * q.c}
	if len(p.t) == 0 || len(q.t) == 0 {
		return r
	}
	for range len(p.t) + len(q.t) - 1 {
		r.t = append(r.t, Const(0).lift(p.n-1))
	}
	for i, a := range p.t {
		for j, b := range q.t {
			r.t[i+j] = r.t[i+j].Add(a.Mul(b))
		}
	}
	return r.trim()
}

// Sub returns p - q.
func (p Poly) Sub(q Poly) Poly { return p.Add(q.Mul(Const(-1))) }

// shift returns c * x^e for a polynomial c of level n-1, where x is the last variable at level n.
func shift(c Poly, e int) Poly {
	r := Poly{n: c.n + 1}
	for range e {
		r.t = append(r.t, Const(0).lift(c.n))
	}
	r.t = append(r.t, c)
	return r.trim()
}

// Div returns p / q for q not 0. It is false when q does not divide p.
func (p Poly) Div(q Poly) (Poly, bool) {
	p, q = same(p, q)
	if p.n == 0 {
		return Const(p.c / q.c), p.c%q.c == 0
	}
	quo, lead := Const(0).lift(p.n), q.t[len(q.t)-1]
	for len(p.t) >= len(q.t) {
		c, ok := p.t[len(p.t)-1].Div(lead)
		if !ok {
			return quo, false
		}
		m := shift(c, len(p.t)-len(q.t))
		quo, p = quo.Add(m), p.Sub(m.Mul(q))
	}
	return quo, p.IsZero()
}

// content returns the greatest common divisor of the coefficients t[i], and p divided by it.
func (p Poly) content() (Poly, Poly) {
	d := Const(0).lift(p.n - 1)
	for _, c := range p.t {
		d = Gcd(d, c)
	}
	if d.IsZero() {
		return d, p
	}
	q, _ := p.Div(d)
	return d, q
}

// Gcd returns a greatest common divisor of p and q, by Euclid's algorithm in the last variable.
func Gcd(p, q Poly) Poly {
	p, q = same(p, q)
	if p.n == 0 {
		a, b := p.c, q.c
		for b != 0 {
			a, b = b, a%b
		}
		return Const(max(a, -a))
	}
	c, p := p.content()
	d, q := q.content()
	for !q.IsZero() {
		lead := q.t[len(q.t)-1]
		for len(p.t) >= len(q.t) { // the remainder of p, multiplied by powers of lead
			m := shift(p.t[len(p.t)-1], len(p.t)-len(q.t))
			p = p.Mul(lead).Sub(m.Mul(q))
		}
		_, r := p.content()
		p, q = q, r
	}
	return p.Mul(Gcd(c, d))
}

// Subst returns p with the polynomials f[0], f[1], ... in the places of x_0, x_1, ....
func (p Poly) Subst(f Map) Poly {
	r := Const(p.c)
	for i := len(p.t) - 1; i >= 0; i-- {
		r = r.Mul(f[p.n-1]).Add(p.t[i].Subst(f))
	}
	return r
}

// At returns the value of p at the point a.
func (p Poly) At(a []int) int {
	r := p.c
	for i := len(p.t) - 1; i >= 0; i-- {
		r = r*a[p.n-1] + p.t[i].At(a)
	}
	return r
}

// At returns the coordinates of the image of a, all 0 where the forms of f do not define it.
func (f Map) At(a []int) []int {
	b := make([]int, len(f))
	for i := range f {
		b[i] = f[i].At(a)
	}
	return b
}

// Equal reports whether f and g are the same rational map: f_i g_j = f_j g_i for all i and j.
func (f Map) Equal(g Map) bool {
	for i := range f {
		for j := range i {
			if !f[i].Mul(g[j]).Sub(f[j].Mul(g[i])).IsZero() {
				return false
			}
		}
	}
	return len(f) == len(g)
}

// Compose returns the rational map g after f, by forms without a common factor. It is false when the composition is not
// defined at any point.
func Compose(g, f Map) (Map, bool) {
	// region compose
	h := make(Map, len(g))
	var d Poly
	for i := range g {
		h[i] = g[i].Subst(f)
		d = Gcd(d, h[i])
	}
	if d.IsZero() {
		return nil, false // the image of f lies where g is not defined
	}
	for i := range h {
		h[i], _ = h[i].Div(d)
	}
	return h, true
	// endregion
}

// Second returns the second point of the quadric Q = 0 on the line through its point p and v. For m = 0 the point has
// integer coordinates without a common factor. For a prime m it is a point over F_m, see normal. It is nil when the
// whole line lies on the quadric.
func Second(q Poly, p, v []int, m int) []int {
	// region second
	b := make([]int, len(p))
	for i := range p {
		b[i] = p[i] + v[i]
	}
	qv := q.At(v)
	bpv := q.At(b) - qv // Q(p) = 0
	for i := range p {
		b[i] = bpv*v[i] - qv*p[i]
	}
	return normal(b, m)
	// endregion
}

// normal returns the point [a] with its coordinates divided by a common factor: by their greatest common divisor for
// m = 0, and modulo the prime m by the first coordinate that is not 0. It is nil when all coordinates are 0.
func normal(a []int, m int) []int {
	g, b := 0, make([]int, len(a))
	for i, x := range a {
		if m == 0 {
			g = Gcd(Const(g), Const(x)).c
			continue
		}
		b[i] = (x%m + m) % m
		if g == 0 {
			g = b[i]
		}
	}
	if g == 0 {
		return nil
	}
	if m == 0 {
		for i, x := range a {
			b[i] = x / g
		}
		return b
	}
	inv := 1
	for inv*g%m != 1 {
		inv++
	}
	for i := range b {
		b[i] = b[i] * inv % m
	}
	return b
}

// points returns the points of P^n over F_m, each with the first nonzero coordinate 1.
func points(n, m int) [][]int {
	var out [][]int
	a := make([]int, n+1)
	for {
		i := n
		for i >= 0 && a[i] == m-1 {
			a[i] = 0
			i--
		}
		if i < 0 {
			return out
		}
		a[i]++
		for _, x := range a {
			if x == 1 {
				out = append(out, append([]int{}, a...))
			}
			if x != 0 {
				break
			}
		}
	}
}

// Census compares the points of the quadric xw = yz over F_m with the points [y : z : w] of the plane. The first result
// lists the points of the quadric over each point of the plane, for the projection from [1 : 0 : 0 : 0]. The second one
// is the image of each point of the plane under the inverse map, or nil.
func Census(m int) (over map[[3]int][][]int, back map[[3]int][]int) {
	over, back = map[[3]int][][]int{}, map[[3]int][]int{}
	// region census
	q := X(0).Mul(X(3)).Sub(X(1).Mul(X(2)))
	p := []int{1, 0, 0, 0}
	for _, a := range points(3, m) {
		if q.At(a)%m == 0 {
			if u := normal(a[1:], m); u != nil {
				over[[3]int(u)] = append(over[[3]int(u)], a)
			}
		}
	}
	for _, u := range points(2, m) {
		back[[3]int(u)] = Second(q, p, append([]int{0}, u...), m)
	}
	// endregion
	return over, back
}
