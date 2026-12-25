// Package disc computes discriminants and integral bases of number fields.
//
// A field is K = Q(a) for a root a of a monic irreducible polynomial with
// integer coefficients. An element of K is the list of its coordinates in
// the basis 1, a, ..., a^(n-1). All arithmetic is exact.
package disc

import "math/big"

// Elem is an element of a field, by its coordinates in 1, a, ..., a^(n-1).
type Elem []*big.Rat

// Field is the number field Q(a).
type Field struct {
	n  int
	f  []*big.Rat // a^n + f[n-1] a^(n-1) + ... + f[0] = 0
	tr []*big.Rat // tr[i] is the trace of a^i
}

// New returns Q(a) for a root a of x^n + f[n-1] x^(n-1) + ... + f[0]. The
// caller makes sure that the polynomial is irreducible.
func New(f ...int64) *Field {
	K := &Field{n: len(f)}
	for _, c := range f {
		K.f = append(K.f, big.NewRat(c, 1))
	}
	pow := []Elem{K.zero()}
	pow[0][0].SetInt64(1)
	for len(pow) < 2*K.n {
		pow = append(pow, K.timesA(pow[len(pow)-1]))
	}
	for i := range K.n {
		t := new(big.Rat)
		for j := range K.n {
			t.Add(t, pow[i+j][j]) // the diagonal of the matrix of a^i
		}
		K.tr = append(K.tr, t)
	}
	return K
}

func (K *Field) zero() Elem {
	z := make(Elem, K.n)
	for i := range z {
		z[i] = new(big.Rat)
	}
	return z
}

// Powers returns the basis 1, a, ..., a^(n-1).
func (K *Field) Powers() []Elem {
	w := make([]Elem, K.n)
	for i := range w {
		w[i] = K.zero()
		w[i][i].SetInt64(1)
	}
	return w
}

// timesA returns a x.
func (K *Field) timesA(x Elem) Elem {
	y := K.zero()
	last := x[K.n-1]
	for i := range y {
		y[i].Mul(last, K.f[i]).Neg(y[i])
		if i > 0 {
			y[i].Add(y[i], x[i-1])
		}
	}
	return y
}

// Mul returns x y.
func (K *Field) Mul(x, y Elem) Elem {
	z := K.zero()
	for _, c := range y {
		z = K.addTimes(z, c, x)
		x = K.timesA(x)
	}
	return z
}

// addTimes returns z + c x.
func (K *Field) addTimes(z Elem, c *big.Rat, x Elem) Elem {
	r := K.zero()
	for i := range r {
		r[i].Mul(c, x[i])
		r[i].Add(r[i], z[i])
	}
	return r
}

// Trace returns the trace of x.
func (K *Field) Trace(x Elem) *big.Rat {
	t := new(big.Rat)
	for i, c := range x {
		t.Add(t, new(big.Rat).Mul(c, K.tr[i]))
	}
	return t
}

// CharPoly returns c[1], ..., c[n] with x^n + c[1] x^(n-1) + ... + c[n] the
// characteristic polynomial of multiplication by z. It uses the traces of
// the powers of z and Newton's identities.
func (K *Field) CharPoly(z Elem) []*big.Rat {
	var s []*big.Rat // s[k-1] is the trace of z^k
	p := z
	c := []*big.Rat{big.NewRat(1, 1)}
	for k := 1; k <= K.n; k++ {
		s = append(s, K.Trace(p))
		p = K.Mul(p, z)
		t := new(big.Rat)
		for i := range k {
			t.Add(t, new(big.Rat).Mul(c[i], s[k-1-i]))
		}
		c = append(c, t.Mul(t, big.NewRat(-1, int64(k))))
	}
	return c[1:]
}

// IsInteger reports whether z is a root of a monic polynomial with integer
// coefficients. It is enough to look at the characteristic polynomial, and
// the trace is tested first because it is fast.
func (K *Field) IsInteger(z Elem) bool {
	if !K.Trace(z).IsInt() {
		return false
	}
	for _, c := range K.CharPoly(z) {
		if !c.IsInt() {
			return false
		}
	}
	return true
}

// Det returns the determinant of an integer matrix by the elimination of
// Bareiss, in which every division is exact. It changes m.
func Det(m [][]*big.Int) *big.Int {
	n, sign, prev := len(m), int64(1), big.NewInt(1)
	for k := range n {
		r := k
		for r < n && m[r][k].Sign() == 0 {
			r++
		}
		if r == n {
			return new(big.Int)
		}
		if r != k {
			m[r], m[k] = m[k], m[r]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				u := new(big.Int).Mul(m[i][j], m[k][k])
				u.Sub(u, new(big.Int).Mul(m[i][k], m[k][j]))
				m[i][j] = u.Quo(u, prev)
			}
		}
		prev = m[k][k]
	}
	return new(big.Int).Mul(prev, big.NewInt(sign))
}

// Discriminant returns det(Tr(w[i] w[j])) for a basis w of integers of K.
func (K *Field) Discriminant(w []Elem) *big.Int {
	// region discriminant
	m := make([][]*big.Int, len(w))
	for i := range w {
		for j := range w {
			t := K.Trace(K.Mul(w[i], w[j])) // an integer
			m[i] = append(m[i], t.Num())
		}
	}
	return Det(m)
	// endregion
}

// missing looks for an integer z = (c[0] w[0] + ... + c[k-1] w[k-1] + w[k])/p
// with 0 <= c[i] < p, and returns z and k. It returns nil when there is none.
func (K *Field) missing(w []Elem, p int64) (Elem, int) {
	inv := big.NewRat(1, p)
	count := int64(1) // p^k, the number of the lists c[0], ..., c[k-1]
	for k := range w {
		for code := range count {
			z := K.addTimes(K.zero(), inv, w[k])
			for i, q := 0, code; q > 0; i, q = i+1, q/p {
				z = K.addTimes(z, big.NewRat(q%p, p), w[i])
			}
			if K.IsInteger(z) {
				return z, k
			}
		}
		count *= p
	}
	return nil, 0
}

// SquarePrimes returns the primes whose square divides d, for d not 0.
func SquarePrimes(d *big.Int) []int64 {
	var ps []int64
	m := new(big.Int).Abs(d)
	q, r := new(big.Int), new(big.Int)
	for p := int64(2); big.NewInt(p*p).Cmp(m) <= 0; p++ {
		b, e := big.NewInt(p), 0
		for q.QuoRem(m, b, r); r.Sign() == 0; q.QuoRem(m, b, r) {
			m.Set(q)
			e++
		}
		if e > 1 {
			ps = append(ps, p)
		}
	}
	return ps
}

// IntegralBasis returns an integral basis of K and the discriminant of K.
// The list primes must hold every prime whose square divides the
// discriminant of 1, a, ..., a^(n-1). Its order does not matter.
func (K *Field) IntegralBasis(primes []int64) ([]Elem, *big.Int) {
	w := K.Powers()
	d := K.Discriminant(w)
	// region basis
	for _, p := range primes {
		p2 := big.NewInt(p * p)
		for new(big.Int).Rem(d, p2).Sign() == 0 {
			z, k := K.missing(w, p) // z = (... + 1 w[k])/p
			if z == nil {
				break // p does not divide the index
			}
			w[k] = z
			d.Quo(d, p2)
		}
	}
	return w, d
	// endregion
}
