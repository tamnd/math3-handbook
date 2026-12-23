// Package funcfield computes with the field F_p(t) for a prime p: the reduced
// form of y^p - y = a over F_p((t)), the quadratic symbol for polynomials, the
// L-function of a quadratic extension and the polynomials of Carlitz.
package funcfield

// Poly is a polynomial over F_p. The entry i is the coefficient of t^i, and the
// last entry is not 0.
type Poly []int

func trim(a Poly) Poly {
	for len(a) > 0 && a[len(a)-1] == 0 {
		a = a[:len(a)-1]
	}
	return a
}

// Deg returns the degree, and -1 for the polynomial 0.
func (a Poly) Deg() int { return len(a) - 1 }

func mod(p, x int) int { return ((x % p) + p) % p }

func inverse(p, x int) int { return power(p, x, p-2) }

func power(p, x, n int) int {
	r := 1
	for x = mod(p, x); n > 0; n >>= 1 {
		if n&1 == 1 {
			r = r * x % p
		}
		x = x * x % p
	}
	return r
}

// Add returns a + b.
func Add(p int, a, b Poly) Poly {
	c := make(Poly, max(len(a), len(b)))
	copy(c, a)
	for i, x := range b {
		c[i] = (c[i] + x) % p
	}
	return trim(c)
}

// Mul returns ab.
func Mul(p int, a, b Poly) Poly {
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	c := make(Poly, len(a)+len(b)-1)
	for i, x := range a {
		for j, y := range b {
			c[i+j] = (c[i+j] + x*y) % p
		}
	}
	return trim(c)
}

// Rem returns the remainder of a divided by b.
func Rem(p int, a, b Poly) Poly {
	r := append(Poly{}, a...)
	inv := inverse(p, b[len(b)-1])
	for i := len(r) - 1; i >= len(b)-1; i-- {
		c := r[i] * inv % p
		for j, y := range b {
			k := i - len(b) + 1 + j
			r[k] = mod(p, r[k]-c*y)
		}
	}
	return trim(r)
}

// region reduce

// Reduce returns the reduced element in the class of a modulo z^p - z over
// F_p((t)). The entry i of a and of the result is the coefficient of t^(-i).
// The terms with positive powers of t do not change the class.
func Reduce(p int, a []int) []int {
	r := append([]int{0}, a...)[1:]
	for i := len(r) - 1; i > 0; i-- {
		if i%p == 0 {
			r[i/p] = (r[i/p] + r[i]) % p
			r[i] = 0
		}
	}
	return trim(r)
}

// Break returns the break m of y^p - y = a and the exponent of the different.
// It returns -1, 0 for an unramified extension of degree p, and ok = false if
// the equation has its roots in F_p((t)).
func Break(p int, a []int) (m, d int, ok bool) {
	r := Reduce(p, a)
	switch len(r) {
	case 0:
		return 0, 0, false
	case 1:
		return -1, 0, true
	}
	m = len(r) - 1
	return m, (p - 1) * (m + 1), true
}

// endregion

// region symbol

// Chi returns 1, -1 or 0 if c is a nonzero square, no square, or 0 in F_p.
func Chi(p, c int) int {
	if c = power(p, c, (p-1)/2); c == p-1 {
		return -1
	}
	return c
}

// Symbol returns the quadratic symbol (a/b) for a monic polynomial b.
func Symbol(p int, a, b Poly) int {
	s := 1
	for b.Deg() > 0 {
		a = Rem(p, a, b)
		if len(a) == 0 {
			return 0
		}
		c := a[len(a)-1]
		if b.Deg()%2 == 1 {
			s *= Chi(p, c)
		}
		if (p-1)/2%2 == 1 && a.Deg()%2 == 1 && b.Deg()%2 == 1 {
			s = -s
		}
		a, b = b, Mul(p, a, Poly{inverse(p, c)})
	}
	return s
}

// endregion

// region lfunction

// LFunction returns the coefficients of L(u, g) for a squarefree polynomial g
// of degree n >= 1 over F_p with odd p.
func LFunction(p int, g Poly) []int {
	l := make([]int, max(1, g.Deg()))
	for m := range l {
		Monic(p, m, func(a Poly) { l[m] += Symbol(p, g, a) })
	}
	return l
}

// Monic calls f for each monic polynomial of degree m. The argument is valid
// only during the call.
func Monic(p, m int, f func(Poly)) {
	a := make(Poly, m+1)
	a[m] = 1
	for {
		f(a)
		i := 0
		for i < m && a[i] == p-1 {
			a[i] = 0
			i++
		}
		if i == m {
			return
		}
		a[i]++
	}
}

// endregion

// region carlitz

// Carlitz returns the coefficients of C_a(x) over F_p[t]. The entry i belongs
// to x^(p^i).
func Carlitz(p int, a Poly) []Poly {
	sum := make([]Poly, len(a))
	pow := []Poly{{1}} // C_1(x) = x
	for i, c := range a {
		for j, g := range pow {
			sum[j] = Add(p, sum[j], Mul(p, Poly{c}, g))
		}
		if i < a.Deg() {
			pow = Compose(p, []Poly{{0, 1}, {1}}, pow)
		}
	}
	return sum
}

// Compose returns f(g(x)) for two polynomials in x, x^p, x^(p^2), ...
func Compose(p int, f, g []Poly) []Poly {
	r := make([]Poly, len(f)+len(g)-1)
	for i, a := range f {
		for j, b := range g {
			for range i {
				b = Frobenius(p, b)
			}
			r[i+j] = Add(p, r[i+j], Mul(p, a, b))
		}
	}
	return r
}

// Frobenius returns a^p.
func Frobenius(p int, a Poly) Poly {
	if len(a) == 0 {
		return nil
	}
	r := make(Poly, p*a.Deg()+1)
	for i, c := range a {
		r[p*i] = c
	}
	return r
}

// endregion

// H is the block of Terjanian's form.
func H(x, y, z int) int {
	return x*y*z*(x+y+z) + x*x*y*y + y*y*z*z + z*z*x*x - x*x*x*x - y*y*y*y - z*z*z*z
}
