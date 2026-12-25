// Package bezout computes intersection numbers of plane curves over the field
// of p elements, by the seven rules and from a resultant. It goes with Chapter 7
// of volume G7, Algebraic Varieties.
package bezout

// Poly is a polynomial in x, y and z over the field of p elements. The key
// {i, j, l} stands for x^i y^j z^l, and no stored coefficient is 0. A curve is
// a form. An affine polynomial has l = 0 in all its keys.
type Poly map[[3]int]int

// Infinite is the intersection number at a point of a common component.
const Infinite = -1

// Origin returns the intersection number of the nonzero polynomials f and g in
// x and y at the origin. The number limit is the product of their degrees: a
// finite intersection number is never larger.
func Origin(f, g Poly, limit, p int) int {
	// region number
	n := 0
	for n <= limit {
		if f[[3]int{}] != 0 || g[[3]int{}] != 0 { // a constant term
			return n
		}
		r, a := f.bottom() // the degree of f(x, 0) and its leading coefficient
		s, b := g.bottom() // the degree is -1 if y divides the polynomial
		if r > s {
			f, g, r, s, a, b = g, f, s, r, b, a
		}
		if r < 0 && s < 0 {
			return Infinite // y divides both
		}
		if r < 0 { // f = y f_1, and i(y, g) is the order of g(x, 0)
			n += g.order()
			f = f.shift(0, -1)
			continue
		}
		g = g.minus(f.shift(s-r, 0), b*inverse(a, p), p)
		if len(g) == 0 {
			return Infinite // f divides g
		}
	}
	return Infinite
	// endregion
}

// Number returns the intersection number of the curves f and g at a point of
// the projective plane.
func Number(f, g Poly, point [3]int, p int) int {
	// Exchange coordinates so that z is not 0 at the point. Then move the
	// point to [0 : 0 : 1].
	m := [3][3]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}
	c := 2
	for point[c] == 0 {
		c--
	}
	m[2], m[c] = m[c], m[2]
	for i := range m {
		m[i][2] = point[i]
	}
	limit := f.degree() * g.degree()
	return Origin(f.Change(m, p).affine(), g.Change(m, p).affine(), limit, p)
}

// Resultant returns the coefficients of Res_y(f, g) at z = 1, as a polynomial
// in x with deg f * deg g + 1 coefficients. The point [0 : 1 : 0] lies on
// neither curve, and deg f * deg g < p.
func Resultant(f, g Poly, p int) []int {
	d, e := f.degree(), g.degree()
	// region resultant
	values := make([]int, d*e+1)
	for a := range values {
		values[a] = sylvester(f.column(a, d, p), g.column(a, e, p), p)
	}
	return interpolate(values, p)
	// endregion
}

// Orders returns the order of the zero of Res_y(f, g) at each [a : 1] with a
// in the field, and at the place p the order at [1 : 0]. The number rest is
// the degree of the factor that has no zero in the field.
func Orders(f, g Poly, p int) (orders []int, rest int) {
	r := Resultant(f, g, p)
	orders = make([]int, p+1)
	for len(r) > 0 && r[len(r)-1] == 0 { // z divides the form
		r = r[:len(r)-1]
		orders[p]++
	}
	for a := range p {
		for len(r) > 1 {
			q, value := divide(r, a, p) // r = (x - a) q + value
			if value != 0 {
				break
			}
			r = q
			orders[a]++
		}
	}
	return orders, len(r) - 1
}

// Change returns the polynomial f(m(x, y, z)).
func (f Poly) Change(m [3][3]int, p int) Poly {
	var linear [3]Poly
	for i := range linear {
		linear[i] = Poly{}
		for j, c := range m[i] {
			key := [3]int{}
			key[j] = 1
			linear[i].add(key, c, p)
		}
	}
	out := Poly{}
	for key, c := range f {
		term := Poly{{}: c}
		for i, power := range key {
			for range power {
				term = term.Times(linear[i], p)
			}
		}
		for k, v := range term {
			out.add(k, v, p)
		}
	}
	return out
}

// Times returns f g.
func (f Poly) Times(g Poly, p int) Poly {
	out := Poly{}
	for a, c := range f {
		for b, d := range g {
			out.add([3]int{a[0] + b[0], a[1] + b[1], a[2] + b[2]}, c*d, p)
		}
	}
	return out
}

// At returns the value of f at a point.
func (f Poly) At(point [3]int, p int) int {
	sum := 0
	for key, c := range f {
		for i, power := range key {
			for range power {
				c = c * point[i] % p
			}
		}
		sum += c
	}
	return mod(sum, p)
}

func (f Poly) add(key [3]int, c, p int) {
	if c = mod(f[key]+c, p); c == 0 {
		delete(f, key)
	} else {
		f[key] = c
	}
}

func (f Poly) degree() int {
	d := 0
	for key := range f {
		d = max(d, key[0]+key[1]+key[2])
	}
	return d
}

func (f Poly) affine() Poly { // put z = 1; the terms of a form stay apart
	out := Poly{}
	for key, c := range f {
		out[[3]int{key[0], key[1], 0}] = c
	}
	return out
}

func (f Poly) bottom() (degree, leading int) {
	degree = -1
	for key, c := range f {
		if key[1] == 0 && key[0] > degree {
			degree, leading = key[0], c
		}
	}
	return degree, leading
}

func (f Poly) order() int {
	n, _ := f.bottom()
	for key := range f {
		if key[1] == 0 {
			n = min(n, key[0])
		}
	}
	return n
}

func (f Poly) shift(i, j int) Poly { // multiply by x^i y^j
	out := Poly{}
	for key, c := range f {
		out[[3]int{key[0] + i, key[1] + j, key[2]}] = c
	}
	return out
}

func (f Poly) minus(g Poly, c, p int) Poly { // f - c g
	out := Poly{}
	for key, v := range f {
		out[key] = v
	}
	for key, v := range g {
		out.add(key, -c%p*v, p)
	}
	return out
}

func (f Poly) column(a, d, p int) []int { // the coefficients of y^d, ..., 1 at x = a, z = 1
	out := make([]int, d+1)
	for key, c := range f {
		for range key[0] {
			c = c * a % p
		}
		out[d-key[1]] = mod(out[d-key[1]]+c, p)
	}
	return out
}

func sylvester(f, g []int, p int) int { // the determinant of the Sylvester matrix
	d, e := len(f)-1, len(g)-1
	m := make([][]int, d+e)
	for i := range m {
		m[i] = make([]int, d+e)
		if i < e {
			copy(m[i][i:], f)
		} else {
			copy(m[i][i-e:], g)
		}
	}
	det := 1
	for c := range m {
		r := c
		for r < len(m) && m[r][c] == 0 {
			r++
		}
		if r == len(m) {
			return 0
		}
		if r != c {
			m[r], m[c] = m[c], m[r]
			det = -det
		}
		det = mod(det*m[c][c], p)
		inv := inverse(m[c][c], p)
		for i := c + 1; i < len(m); i++ {
			q := m[i][c] * inv % p
			for j := c; j < len(m); j++ {
				m[i][j] = mod(m[i][j]-q*m[c][j], p)
			}
		}
	}
	return det
}

func interpolate(values []int, p int) []int { // the values at 0, 1, 2, ...
	out := make([]int, len(values))
	for i, v := range values {
		term := []int{1} // the product of (x - j)/(i - j) for j != i
		for j := range values {
			if j == i {
				continue
			}
			inv := inverse(mod(i-j, p), p)
			next := make([]int, len(term)+1)
			for n, c := range term {
				next[n+1] = mod(next[n+1]+c*inv, p)
				next[n] = mod(next[n]-c*inv%p*j, p)
			}
			term = next
		}
		for n, c := range term {
			out[n] = mod(out[n]+v*c, p)
		}
	}
	return out
}

func divide(r []int, a, p int) (q []int, value int) { // Horner's scheme
	q = make([]int, len(r)-1)
	for i := len(r) - 1; i > 0; i-- {
		value = (value*a + r[i]) % p
		q[i-1] = value
	}
	return q, (value*a + r[0]) % p
}

func inverse(a, p int) int {
	out := 1
	for range p - 2 {
		out = out * a % p
	}
	return out
}

func mod(a, p int) int {
	return (a%p + p) % p
}
