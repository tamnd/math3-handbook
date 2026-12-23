// Package hensel lifts factorizations of polynomials from F_p to Z/p^n with
// doubled precision, factors monic polynomials over Z in this way, and counts
// zeros of congruences, for Chapter 3 of T5.
package hensel

import (
	"math/big"
	"math/rand"
)

// Poly is a polynomial with integer coefficients, the constant term first.
// The last coefficient is not 0, and the zero polynomial has length 0.
type Poly []*big.Int

// New returns the polynomial with the coefficients c, the constant term first.
func New(c ...int64) Poly {
	f := make(Poly, len(c))
	for i, a := range c {
		f[i] = big.NewInt(a)
	}
	return f.trim()
}

func (f Poly) trim() Poly {
	for len(f) > 0 && f[len(f)-1].Sign() == 0 {
		f = f[:len(f)-1]
	}
	return f
}

// Deg returns the degree, and -1 for the zero polynomial.
func (f Poly) Deg() int { return len(f) - 1 }

func (f Poly) at(i int) *big.Int {
	if i < len(f) {
		return f[i]
	}
	return new(big.Int)
}

// Add returns f + s g.
func (f Poly) Add(g Poly, s int64) Poly {
	h := make(Poly, max(len(f), len(g)))
	for i := range h {
		h[i] = new(big.Int).Mul(g.at(i), big.NewInt(s))
		h[i].Add(h[i], f.at(i))
	}
	return h.trim()
}

// Mul returns f g.
func (f Poly) Mul(g Poly) Poly {
	if len(f) == 0 || len(g) == 0 {
		return nil
	}
	h := make(Poly, len(f)+len(g)-1)
	for i := range h {
		h[i] = new(big.Int)
	}
	for i, a := range f {
		for j, b := range g {
			h[i+j].Add(h[i+j], new(big.Int).Mul(a, b))
		}
	}
	return h.trim()
}

// Mod returns f with coefficients in 0, ..., q-1.
func (f Poly) Mod(q *big.Int) Poly {
	h := make(Poly, len(f))
	for i, a := range f {
		h[i] = new(big.Int).Mod(a, q)
	}
	return h.trim()
}

// Centered returns f modulo q with coefficients between -q/2 and q/2.
func (f Poly) Centered(q *big.Int) Poly {
	h := f.Mod(q)
	for _, a := range h {
		if new(big.Int).Lsh(a, 1).Cmp(q) > 0 {
			a.Sub(a, q)
		}
	}
	return h.trim()
}

// DivMod returns s and r with f = s g + r and deg r < deg g, for monic g.
// If q is not nil, it computes modulo q.
func (f Poly) DivMod(g Poly, q *big.Int) (s, r Poly) {
	r = f.Add(nil, 1)
	if q != nil {
		r = r.Mod(q)
	}
	if len(r) < len(g) {
		return nil, r
	}
	s = make(Poly, len(r)-len(g)+1)
	for i := len(s) - 1; i >= 0; i-- {
		c := new(big.Int).Set(r[i+len(g)-1])
		s[i] = c
		for j, b := range g {
			a := r[i+j]
			a.Sub(a, new(big.Int).Mul(c, b))
			if q != nil {
				a.Mod(a, q)
			}
		}
	}
	return s.trim(), r.trim()
}

// Equal reports if f = g.
func (f Poly) Equal(g Poly) bool { return len(f.Add(g, -1)) == 0 }

// monic divides f by its leading coefficient modulo the prime p.
func (f Poly) monic(p *big.Int) (Poly, *big.Int) {
	c := new(big.Int).ModInverse(f[len(f)-1], p)
	return f.Mul(Poly{c}).Mod(p), c
}

// GCD returns the monic greatest common divisor d of f and g modulo the prime
// p, and a, b with a f + b g = d.
func GCD(f, g Poly, p *big.Int) (d, a, b Poly) {
	one := New(1)
	r0, a0, b0 := f.Mod(p), one, Poly(nil)
	r1, a1, b1 := g.Mod(p), Poly(nil), one
	for len(r1) > 0 {
		m, c := r1.monic(p)
		s, r := r0.DivMod(m, p)
		s = s.Mul(Poly{c}).Mod(p)
		r0, r1 = r1, r
		a0, a1 = a1, a0.Add(s.Mul(a1), -1).Mod(p)
		b0, b1 = b1, b0.Add(s.Mul(b1), -1).Mod(p)
	}
	d, c := r0.monic(p)
	return d, a0.Mul(Poly{c}).Mod(p), b0.Mul(Poly{c}).Mod(p)
}

// region lift

// Lift takes f = g h modulo the prime p with g monic and g, h coprime, and
// returns the lifted factors modulo p^n.
func Lift(f, g, h Poly, p int64, n int) (Poly, Poly) {
	q := big.NewInt(p)
	_, a, b := GCD(g, h, q) // a g + b h = 1 modulo p
	for e := 1; e < n; e *= 2 {
		q = new(big.Int).Mul(q, q)
		r := f.Add(g.Mul(h), -1)
		s, u := b.Mul(r).DivMod(g, q)
		g, h = g.Add(u, 1).Mod(q), h.Add(a.Mul(r), 1).Add(s.Mul(h), 1).Mod(q)
		d := a.Mul(g).Add(b.Mul(h), 1).Add(New(1), -1)
		s, u = b.Mul(d).DivMod(g, q)
		a, b = a.Add(a.Mul(d), -1).Add(s.Mul(h), -1).Mod(q), b.Add(u, -1).Mod(q)
	}
	q = new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(n)), nil)
	return g.Mod(q), h.Mod(q)
}

// endregion

// LiftAll lifts monic pairwise coprime factors of the monic f to modulo p^n.
func LiftAll(f Poly, fs []Poly, p int64, n int) []Poly {
	if len(fs) == 1 {
		q := new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(n)), nil)
		return []Poly{f.Mod(q)}
	}
	h := New(1)
	for _, g := range fs[1:] {
		h = h.Mul(g).Mod(big.NewInt(p))
	}
	g, h := Lift(f, fs[0], h, p, n)
	return append([]Poly{g}, LiftAll(h, fs[1:], p, n)...)
}

// Bound returns a number that is larger than each coefficient of each monic
// factor of the monic polynomial f.
func Bound(f Poly) *big.Int {
	m := new(big.Int)
	for _, a := range f[:len(f)-1] {
		if a.CmpAbs(m) > 0 {
			m.Abs(a)
		}
	}
	return m.Exp(m.Add(m, big.NewInt(2)), big.NewInt(int64(f.Deg())), nil)
}

// region recombine

// Recombine returns the irreducible monic factors over Z of the monic f. The
// list fs holds its factors modulo q, and q is larger than twice each
// coefficient of a factor over Z.
func Recombine(f Poly, fs []Poly, q *big.Int) (out []Poly) {
	for size := 1; 2*size <= len(fs); {
		g, rest := pick(f, fs, size, New(1), nil, q)
		if g == nil {
			size++
			continue
		}
		out, fs = append(out, g), rest
		f, _ = f.DivMod(g, nil)
	}
	return append(out, f)
}

// pick looks for size factors from fs whose product with g divides f over Z.
func pick(f Poly, fs []Poly, size int, g Poly, skipped []Poly, q *big.Int) (Poly, []Poly) {
	if size == 0 {
		g = g.Centered(q)
		if _, r := f.DivMod(g, nil); len(r) > 0 {
			return nil, nil
		}
		return g, append(append([]Poly{}, skipped...), fs...)
	}
	for i := 0; i+size <= len(fs); i++ {
		left := append(append([]Poly{}, skipped...), fs[:i]...)
		if d, rest := pick(f, fs[i+1:], size-1, g.Mul(fs[i]).Mod(q), left, q); d != nil {
			return d, rest
		}
	}
	return nil, nil
}

// endregion

func derivative(f Poly) Poly {
	if len(f) < 2 {
		return nil
	}
	h := make(Poly, len(f)-1)
	for i := range h {
		h[i] = new(big.Int).Mul(f[i+1], big.NewInt(int64(i+1)))
	}
	return h.trim()
}

// Squarefree reports if the reduction of f modulo p has no multiple factor.
func Squarefree(f Poly, p int64) bool {
	q := big.NewInt(p)
	d, _, _ := GCD(f, derivative(f), q)
	return d.Deg() == 0
}

func powMod(g Poly, e *big.Int, f Poly, p *big.Int) Poly {
	r := New(1)
	for i := e.BitLen() - 1; i >= 0; i-- {
		_, r = r.Mul(r).DivMod(f, p)
		if e.Bit(i) == 1 {
			_, r = r.Mul(g).DivMod(f, p)
		}
	}
	return r
}

// FactorMod returns the monic irreducible factors modulo the odd prime p of a
// monic polynomial f whose reduction has no multiple factor.
func FactorMod(f Poly, p int64) (out []Poly) {
	q, rng := big.NewInt(p), rand.New(rand.NewSource(1))
	f = f.Mod(q)
	x := New(0, 1)
	for d, y := 1, x; f.Deg() > 0; d++ {
		_, y = y.DivMod(f, q)
		y = powMod(y, q, f, q)
		g, _, _ := GCD(f, y.Add(x, -1), q) // the product of the factors of degree d
		if g.Deg() > 0 {
			out = append(out, split(g, d, q, rng)...)
			f, _ = f.DivMod(g, q)
		}
	}
	return out
}

func split(f Poly, d int, p *big.Int, rng *rand.Rand) []Poly {
	if f.Deg() == d {
		return []Poly{f}
	}
	e := new(big.Int).Exp(p, big.NewInt(int64(d)), nil)
	e.Rsh(e, 1)
	for {
		r := make(Poly, f.Deg())
		for i := range r {
			r[i] = new(big.Int).Rand(rng, p)
		}
		if r = r.trim(); r.Deg() < 1 {
			continue
		}
		g, _, _ := GCD(f, powMod(r, e, f, p).Add(New(1), -1), p)
		if g.Deg() > 0 && g.Deg() < f.Deg() {
			h, _ := f.DivMod(g, p)
			return append(split(g, d, p, rng), split(h, d, p, rng)...)
		}
	}
}

// Factor returns the irreducible factors over Z of a monic polynomial f with
// no multiple factor, the prime p that it used, and the number of factors
// modulo p.
func Factor(f Poly) (out []Poly, p int64, r int) {
	for p = 3; !big.NewInt(p).ProbablyPrime(10) || !Squarefree(f, p); p += 2 {
	}
	two, q, n := new(big.Int).Lsh(Bound(f), 1), big.NewInt(p), 1
	for ; q.Cmp(two) <= 0; n++ {
		q.Mul(q, big.NewInt(p))
	}
	fs := FactorMod(f, p)
	return Recombine(f, LiftAll(f, fs, p, n), q), p, len(fs)
}

// Zeros returns the number of zeros modulo m of a polynomial in two unknowns.
func Zeros(f func(x, y int64) int64, m int64) (n int) {
	for x := int64(0); x < m; x++ {
		for y := int64(0); y < m; y++ {
			if f(x, y)%m == 0 {
				n++
			}
		}
	}
	return n
}
