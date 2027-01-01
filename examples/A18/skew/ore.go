package skew

// Poly is an element sum r_i x^i of R[x; sigma, delta], with r_i at index i, the coefficients on the left, and no
// zero at the end after trimming.
type Poly[T any] []T

// Ore is the skew polynomial ring R[x; sigma, delta] with x r = sigma(r) x + delta(r). Delta nil means delta = 0.
// The programs do not check that sigma is an endomorphism and delta a left sigma-derivation; the tests do.
type Ore[T any] struct {
	R     Ring[T]
	Sigma func(T) T
	Delta func(T) T
}

func (o Ore[T]) trim(p Poly[T]) Poly[T] {
	for len(p) > 0 && o.R.IsZero(p[len(p)-1]) {
		p = p[:len(p)-1]
	}
	return p
}

func (o Ore[T]) Zero() Poly[T] { return nil }
func (o Ore[T]) One() Poly[T]  { return o.Const(o.R.One()) }

// Const returns the constant r.
func (o Ore[T]) Const(r T) Poly[T] { return o.trim(Poly[T]{r}) }

// Monomial returns r x^n.
func (o Ore[T]) Monomial(r T, n int) Poly[T] {
	p := make(Poly[T], n+1)
	for i := range p {
		p[i] = o.R.Zero()
	}
	p[n] = r
	return o.trim(p)
}

// X returns the variable x.
func (o Ore[T]) X() Poly[T] { return o.Monomial(o.R.One(), 1) }

func (o Ore[T]) Add(p, q Poly[T]) Poly[T] {
	n := max(len(p), len(q))
	r := make(Poly[T], n)
	for i := range r {
		r[i] = o.R.Zero()
		if i < len(p) {
			r[i] = o.R.Add(r[i], p[i])
		}
		if i < len(q) {
			r[i] = o.R.Add(r[i], q[i])
		}
	}
	return o.trim(r)
}

func (o Ore[T]) Neg(p Poly[T]) Poly[T] {
	r := make(Poly[T], len(p))
	for i := range p {
		r[i] = o.R.Neg(p[i])
	}
	return o.trim(r)
}

func (o Ore[T]) IsZero(p Poly[T]) bool { return len(o.trim(p)) == 0 }

// Deg returns the degree in x, and -1 for 0.
func (o Ore[T]) Deg(p Poly[T]) int { return len(o.trim(p)) - 1 }

// Coeff returns the coefficient of x^i.
func (o Ore[T]) Coeff(p Poly[T], i int) T {
	if i < 0 || i >= len(p) {
		return o.R.Zero()
	}
	return p[i]
}

// Lead returns the coefficient of the highest power of x, and 0 for p = 0.
func (o Ore[T]) Lead(p Poly[T]) T { return o.Coeff(p, o.Deg(p)) }

// XTimes returns x p: the term r x^i becomes sigma(r) x^(i+1) + delta(r) x^i.
func (o Ore[T]) XTimes(p Poly[T]) Poly[T] {
	r := make(Poly[T], len(p)+1)
	for i := range r {
		r[i] = o.R.Zero()
	}
	for i, c := range p {
		r[i+1] = o.R.Add(r[i+1], o.Sigma(c))
		if o.Delta != nil {
			r[i] = o.R.Add(r[i], o.Delta(c))
		}
	}
	return o.trim(r)
}

func (o Ore[T]) leftScale(c T, p Poly[T]) Poly[T] {
	r := make(Poly[T], len(p))
	for i := range p {
		r[i] = o.R.Mul(c, p[i])
	}
	return o.trim(r)
}

// Mul returns p q = sum_i p_i (x^i q).
func (o Ore[T]) Mul(p, q Poly[T]) Poly[T] {
	p, q = o.trim(p), o.trim(q)
	var out Poly[T]
	v := q
	for i := range p {
		if i > 0 {
			v = o.XTimes(v)
		}
		out = o.Add(out, o.leftScale(p[i], v))
	}
	return out
}

// LeftDivide returns q and r with f = q g + r and deg r < deg g, for g != 0 over a division ring D.
func LeftDivide[T any](o Ore[T], d DivRing[T], f, g Poly[T]) (q, r Poly[T]) {
	m := o.Deg(g)
	r = o.trim(f)
	for o.Deg(r) >= m {
		k := o.Deg(r) - m
		s := o.Lead(g)
		for range k {
			s = o.Sigma(s)
		}
		t := o.Monomial(d.Mul(o.Lead(r), d.Inv(s)), k)
		q = o.Add(q, t)
		r = o.Add(r, o.Neg(o.Mul(t, g)))
	}
	return q, r
}

// RightDivide returns q and r with f = g q + r and deg r < deg g, for g != 0 over a division ring D, where
// sigmaInv is the inverse of sigma.
func RightDivide[T any](o Ore[T], d DivRing[T], sigmaInv func(T) T, f, g Poly[T]) (q, r Poly[T]) {
	m := o.Deg(g)
	r = o.trim(f)
	for o.Deg(r) >= m {
		k := o.Deg(r) - m
		c := d.Mul(d.Inv(o.Lead(g)), o.Lead(r))
		for range m {
			c = sigmaInv(c)
		}
		t := o.Monomial(c, k)
		q = o.Add(q, t)
		r = o.Add(r, o.Neg(o.Mul(g, t)))
	}
	return q, r
}

// Polys returns the commutative polynomial ring R[t] = R[t; id, 0].
func Polys[T any](r Ring[T]) Ore[T] {
	return Ore[T]{R: r, Sigma: func(a T) T { return a }}
}

// Subst returns the endomorphism f(t) -> f(s) of the commutative ring k[t], with k fixed.
func Subst[T any](k Ore[T], s Poly[T]) func(Poly[T]) Poly[T] {
	return func(f Poly[T]) Poly[T] {
		var out Poly[T]
		for i := len(f) - 1; i >= 0; i-- {
			out = k.Add(k.Mul(out, s), k.Const(f[i]))
		}
		return out
	}
}

// SigmaDerivation returns the left sigma-derivation delta of the commutative ring k[t] with delta(t) = d and
// delta = 0 on k, for a k-linear endomorphism sigma: delta(t^n) = sigma(t) delta(t^(n-1)) + d t^(n-1).
func SigmaDerivation[T any](k Ore[T], sigma func(Poly[T]) Poly[T], d Poly[T]) func(Poly[T]) Poly[T] {
	st := sigma(k.X())
	return func(f Poly[T]) Poly[T] {
		var out, dn Poly[T] // dn = delta(t^n)
		for n := range f {
			if n > 0 {
				dn = k.Add(k.Mul(st, dn), k.Mul(d, k.Monomial(k.R.One(), n-1)))
			}
			out = k.Add(out, k.Mul(k.Const(f[n]), dn))
		}
		return out
	}
}

// OrdinaryDerivative returns the derivation f -> d f/dt of k[t] times d: delta(t^n) = n t^(n-1) d. With sigma
// not the identity it is in general not a sigma-derivation; the tests use it as a wrong rule.
func OrdinaryDerivative[T any](k Ore[T], d Poly[T]) func(Poly[T]) Poly[T] {
	return func(f Poly[T]) Poly[T] {
		var out Poly[T]
		for n := 1; n < len(f); n++ {
			c := k.R.Zero()
			for range n {
				c = k.R.Add(c, f[n])
			}
			out = k.Add(out, k.Mul(k.Monomial(c, n-1), d))
		}
		return out
	}
}
