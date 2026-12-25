// Package tangent finds the singular points of a form over a finite field, the
// dual of a conic, and the number of the smooth plane cubic forms over a small
// field. It goes with Chapter 5 of volume G7, Algebraic Varieties.
package tangent

// Term is one term C x_0^E[0] ... x_n^E[n] of a form.
type Term struct {
	C int
	E []int
}

// Form is a homogeneous polynomial, the sum of its terms.
type Form []Term

// Partial returns the derivative of f by the variable x_i.
func Partial(f Form, i int) Form {
	var g Form
	for _, t := range f {
		if t.E[i] == 0 {
			continue
		}
		e := append([]int(nil), t.E...)
		e[i]--
		g = append(g, Term{t.C * t.E[i], e})
	}
	return g
}

// mod returns the remainder of a modulo p, a number from 0 to p-1.
func mod(a, p int) int { return (a%p + p) % p }

// Eval returns the value f(a) in Z/p.
func Eval(f Form, a []int, p int) int {
	sum := 0
	for _, t := range f {
		v := mod(t.C, p)
		for i, e := range t.E {
			for range e {
				v = v * a[i] % p
			}
		}
		sum += v
	}
	return sum % p
}

// Points returns the points of projective n-space with coordinates in a field
// with the elements 0, ..., q-1. The first nonzero coordinate is 1.
func Points(n, q int) [][]int {
	if n < 0 {
		return nil
	}
	var pts [][]int
	for _, a := range Points(n-1, q) { // first coordinate 0
		pts = append(pts, append([]int{0}, a...))
	}
	size := 1
	for range n {
		size *= q
	}
	for m := range size { // first coordinate 1
		a := make([]int, n+1)
		a[0] = 1
		for i, r := n, m; i > 0; i, r = i-1, r/q {
			a[i] = r % q
		}
		pts = append(pts, a)
	}
	return pts
}

// Singular returns the singular points with coordinates in Z/p of the form f
// in n+1 variables, for a prime p.
func Singular(f Form, n, p int) [][]int {
	// region singular
	var sing [][]int
	for _, a := range Points(n, p) {
		ok := Eval(f, a, p) == 0
		for i := range a {
			ok = ok && Eval(Partial(f, i), a, p) == 0
		}
		if ok {
			sing = append(sing, a)
		}
	}
	return sing
	// endregion
}

// Dual returns the adjugate matrix of the symmetric matrix a over Z/p. If p is
// an odd prime and det a is not 0, it is the matrix of the dual conic.
func Dual(a [3][3]int, p int) [3][3]int {
	// region dual
	var b [3][3]int
	for i := range 3 {
		for j := range 3 {
			i1, i2 := (i+1)%3, (i+2)%3 // the other two rows
			j1, j2 := (j+1)%3, (j+2)%3 // the other two columns
			b[j][i] = mod(a[i1][j1]*a[i2][j2]-a[i1][j2]*a[i2][j1], p)
		}
	}
	return b
	// endregion
}

// Field is a finite field with the elements 0, ..., Q-1. The digits of an
// element in base p are the coefficients of a polynomial, the lowest one first,
// so the elements 0, ..., p-1 are the prime field.
type Field struct {
	Q        int
	Add, Mul [][]int
}

// NewField returns the field (Z/p)[u]/(u^e + m[e-1] u^(e-1) + ... + m[0]) with
// e = len(m). The polynomial must be irreducible.
func NewField(p int, m []int) *Field {
	e, q := len(m), 1
	for range e {
		q *= p
	}
	digits := func(a int) []int {
		d := make([]int, e)
		for i := range d {
			d[i], a = a%p, a/p
		}
		return d
	}
	number := func(d []int) int {
		a := 0
		for i := e - 1; i >= 0; i-- {
			a = a*p + d[i]
		}
		return a
	}
	f := &Field{Q: q}
	for a := range q {
		da := digits(a)
		add, mul := make([]int, q), make([]int, q)
		for b := range q {
			db := digits(b)
			s, c := make([]int, e), make([]int, 2*e)
			for i := range e {
				s[i] = (da[i] + db[i]) % p
				for j := range e {
					c[i+j] = (c[i+j] + da[i]*db[j]) % p
				}
			}
			for i := 2*e - 1; i >= e; i-- { // replace u^i by lower powers
				for j := range e {
					c[i-e+j] = mod(c[i-e+j]-c[i]*m[j], p)
				}
				c[i] = 0
			}
			add[b], mul[b] = number(s), number(c[:e])
		}
		f.Add, f.Mul = append(f.Add, add), append(f.Mul, mul)
	}
	return f
}

// cubic lists the exponents of the ten monomials of degree 3 in x, y, z.
var cubic = func() (es [][3]int) {
	for i := 0; i <= 3; i++ {
		for j := 0; i+j <= 3; j++ {
			es = append(es, [3]int{i, j, 3 - i - j})
		}
	}
	return
}()

// conditions returns for each point of the plane over f a 4 x 10 matrix. A cubic
// form with the coefficient vector c is singular at the point if the matrix
// times c is 0. The rows are the form and its three derivatives.
func conditions(f *Field, p int) [][4][10]int {
	value := func(a []int, e [3]int) int {
		v := 1
		for i := range 3 {
			for range e[i] {
				v = f.Mul[v][a[i]]
			}
		}
		return v
	}
	var out [][4][10]int
	for _, a := range Points(2, f.Q) {
		var m [4][10]int
		for j, e := range cubic {
			m[0][j] = value(a, e)
			for i := range 3 {
				if e[i]%p == 0 {
					continue
				}
				d := e
				d[i]--
				m[i+1][j] = f.Mul[e[i]%p][value(a, d)]
			}
		}
		out = append(out, m)
	}
	return out
}

// Cubics returns the number of the smooth and of the singular cubic forms in
// three variables over Z/p, up to constant factors. The fields must be the
// extensions of Z/p of the degrees 1, 2 and 3.
func Cubics(p int, fields ...*Field) (smooth, singular int) {
	conds := make([][][4][10]int, len(fields))
	for i, f := range fields {
		conds[i] = conditions(f, p)
	}
	for _, c := range Points(9, p) {
		if singularCubic(c, fields, conds) {
			singular++
		} else {
			smooth++
		}
	}
	return
}

// singularCubic reports whether the cubic form with the coefficients c has a
// singular point over one of the fields.
func singularCubic(c []int, fields []*Field, conds [][][4][10]int) bool {
	for i, f := range fields {
		for _, m := range conds[i] {
			zero := true
			for _, row := range m {
				v := 0
				for j, x := range row {
					v = f.Add[v][f.Mul[c[j]][x]]
				}
				if v != 0 {
					zero = false
					break
				}
			}
			if zero {
				return true
			}
		}
	}
	return false
}
