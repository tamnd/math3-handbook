package ore

import "math/big"

// Poly is a polynomial in s over the rational numbers, with the coefficient of s^i at index i and no zero at the end.
type Poly []*big.Rat

func trim(p Poly) Poly {
	for len(p) > 0 && p[len(p)-1].Sign() == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// Mono returns c s^e.
func Mono(c *big.Rat, e int) Poly {
	p := make(Poly, e+1)
	for i := range p {
		p[i] = new(big.Rat)
	}
	p[e].Set(c)
	return trim(p)
}

func padd(p, q Poly, sign int) Poly {
	n := max(len(p), len(q))
	r := make(Poly, n)
	for i := range r {
		r[i] = new(big.Rat)
		if i < len(p) {
			r[i].Add(r[i], p[i])
		}
		if i < len(q) {
			if sign > 0 {
				r[i].Add(r[i], q[i])
			} else {
				r[i].Sub(r[i], q[i])
			}
		}
	}
	return trim(r)
}

func pmul(p, q Poly) Poly {
	if len(p) == 0 || len(q) == 0 {
		return nil
	}
	r := make(Poly, len(p)+len(q)-1)
	for i := range r {
		r[i] = new(big.Rat)
	}
	for i, a := range p {
		for j, b := range q {
			r[i+j].Add(r[i+j], new(big.Rat).Mul(a, b))
		}
	}
	return trim(r)
}

// pdivmod divides p by q != 0: p = quo q + rem with deg rem < deg q.
func pdivmod(p, q Poly) (Poly, Poly) {
	rem := padd(p, nil, 1)
	var quo Poly
	lead := q[len(q)-1]
	for len(rem) >= len(q) {
		e := len(rem) - len(q)
		c := new(big.Rat).Quo(rem[len(rem)-1], lead)
		m := Mono(c, e)
		quo = padd(quo, m, 1)
		rem = padd(rem, pmul(m, q), -1)
	}
	return quo, rem
}

func pgcd(p, q Poly) Poly {
	for len(q) > 0 {
		_, r := pdivmod(p, q)
		p, q = q, r
	}
	if len(p) == 0 {
		return p
	}
	inv := new(big.Rat).Inv(p[len(p)-1])
	return pmul(p, Poly{inv})
}

// RF is a rational function Num/Den in s, in lowest terms with a monic denominator.
type RF struct{ Num, Den Poly }

func norm(n, d Poly) RF {
	if len(n) == 0 {
		return RF{nil, Poly{big.NewRat(1, 1)}}
	}
	g := pgcd(n, d)
	n, _ = pdivmod(n, g)
	d, _ = pdivmod(d, g)
	inv := new(big.Rat).Inv(d[len(d)-1])
	return RF{pmul(n, Poly{inv}), pmul(d, Poly{inv})}
}

// FromPoly returns the polynomial p as a rational function.
func FromPoly(p Poly) RF { return norm(trim(p), Poly{big.NewRat(1, 1)}) }

// S returns c s^e as a rational function.
func S(c int64, e int) RF { return FromPoly(Mono(big.NewRat(c, 1), e)) }

func (a RF) IsZero() bool { return len(a.Num) == 0 }

// Add returns a + b, Sub a - b, Mul a b and Inv 1/a for a != 0.
func Add(a, b RF) RF { return norm(padd(pmul(a.Num, b.Den), pmul(b.Num, a.Den), 1), pmul(a.Den, b.Den)) }
func Sub(a, b RF) RF { return norm(padd(pmul(a.Num, b.Den), pmul(b.Num, a.Den), -1), pmul(a.Den, b.Den)) }
func Mul(a, b RF) RF { return norm(pmul(a.Num, b.Num), pmul(a.Den, b.Den)) }
func Inv(a RF) RF    { return norm(a.Den, a.Num) }

// Equal reports whether a = b.
func Equal(a, b RF) bool { return Sub(a, b).IsZero() }

func square(p Poly) Poly { // p(s^2)
	if len(p) == 0 {
		return nil
	}
	r := make(Poly, 2*len(p)-1)
	for i := range r {
		r[i] = new(big.Rat)
	}
	for i, c := range p {
		r[2*i].Set(c)
	}
	return r
}

// Sigma returns sigma(a), the function a(s^2).
func Sigma(a RF) RF { return norm(square(a.Num), square(a.Den)) }

// SigmaPow returns sigma^i(a), the function a(s^(2^i)).
func SigmaPow(a RF, i int) RF {
	for ; i > 0; i-- {
		a = Sigma(a)
	}
	return a
}

func even(p Poly) bool {
	for i := 1; i < len(p); i += 2 {
		if p[i].Sign() != 0 {
			return false
		}
	}
	return true
}

// InImage reports whether a lies in sigma(K) = Q(s^2). In lowest terms with a monic denominator this holds exactly
// when the numerator and the denominator are even polynomials.
func InImage(a RF) bool { return even(a.Num) && even(a.Den) }

// Skew is an element sum a_i t^i of K[t; sigma], with a_i at index i and no zero at the end.
type Skew []RF

func strim(f Skew) Skew {
	for len(f) > 0 && f[len(f)-1].IsZero() {
		f = f[:len(f)-1]
	}
	return f
}

// Deg returns the degree of f in t, and -1 for f = 0.
func (f Skew) Deg() int { return len(strim(f)) - 1 }

// SAdd returns f + g, SSub f - g.
func SAdd(f, g Skew) Skew { return scomb(f, g, 1) }
func SSub(f, g Skew) Skew { return scomb(f, g, -1) }

func scomb(f, g Skew, sign int) Skew {
	n := max(len(f), len(g))
	r := make(Skew, n)
	for i := range r {
		r[i] = S(0, 0)
		if i < len(f) {
			r[i] = Add(r[i], f[i])
		}
		if i < len(g) {
			if sign > 0 {
				r[i] = Add(r[i], g[i])
			} else {
				r[i] = Sub(r[i], g[i])
			}
		}
	}
	return strim(r)
}

// SMul returns f g, from (a t^i)(b t^j) = a sigma^i(b) t^(i+j).
func SMul(f, g Skew) Skew {
	f, g = strim(f), strim(g)
	if len(f) == 0 || len(g) == 0 {
		return nil
	}
	r := make(Skew, len(f)+len(g)-1)
	for i := range r {
		r[i] = S(0, 0)
	}
	for i, a := range f {
		for j, b := range g {
			r[i+j] = Add(r[i+j], Mul(a, SigmaPow(b, i)))
		}
	}
	return strim(r)
}

// SEqual reports whether f = g.
func SEqual(f, g Skew) bool { return len(SSub(f, g)) == 0 }

// Divide returns q and r with f = q g + r and deg r < deg g, for g != 0: division with the quotient on the left.
func Divide(f, g Skew) (Skew, Skew) {
	g = strim(g)
	r := strim(append(Skew(nil), f...))
	var q Skew
	n := len(g) - 1
	for r.Deg() >= n {
		m := r.Deg()
		c := Mul(r[m], Inv(SigmaPow(g[n], m-n)))
		term := make(Skew, m-n+1)
		for i := range term {
			term[i] = S(0, 0)
		}
		term[m-n] = c
		q = SAdd(q, term)
		r = SSub(r, SMul(term, g))
	}
	return q, r
}

// T returns t, and ST returns s t.
func T() Skew  { return Skew{S(0, 0), S(1, 0)} }
func ST() Skew { return Skew{S(0, 0), S(1, 1)} }

// Word returns the product of the letters of w, where false stands for t and true for s t.
func Word(w []bool) Skew {
	f := Skew{S(1, 0)}
	for _, b := range w {
		if b {
			f = SMul(f, ST())
		} else {
			f = SMul(f, T())
		}
	}
	return f
}

// Exponent returns the number sum of 2^(i-1) over the places i of w that hold s t: Word(w) = s^Exponent(w) t^len(w).
func Exponent(w []bool) int {
	e := 0
	for i, b := range w {
		if b {
			e += 1 << i
		}
	}
	return e
}
