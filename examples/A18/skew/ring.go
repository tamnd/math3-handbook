// Package skew has the programs of A18 Chapter 7. It computes normal forms in a skew polynomial ring
// R[x; sigma, delta] with the coefficients on the left, for a coefficient ring R that is given by its operations.
// A skew polynomial ring is again such a ring, so the programs also compute in iterated extensions: the quantum
// plane k_q[x, y] = k[x][y; sigma], the quantum Weyl algebra and the Weyl algebras A_1 and A_2. The base fields
// are the fields F_p of integers modulo a prime p and the field Q(i) of Gaussian rationals. The package also has
// the quantum torus, the Gaussian binomials as polynomials in q, and null spaces of matrices over F_p.
package skew

// Ring is a ring with 1, given by its operations. The zero ring is allowed: there One() is zero.
type Ring[T any] interface {
	Zero() T
	One() T
	Add(a, b T) T
	Neg(a T) T
	Mul(a, b T) T
	IsZero(a T) bool
}

// DivRing is a division ring: Inv(a) is the inverse of a nonzero a.
type DivRing[T any] interface {
	Ring[T]
	Inv(a T) T
}

// Sub returns a - b.
func Sub[T any](r Ring[T], a, b T) T { return r.Add(a, r.Neg(b)) }

// Equal reports whether a = b.
func Equal[T any](r Ring[T], a, b T) bool { return r.IsZero(Sub(r, a, b)) }

// Pow returns a^n for n >= 0.
func Pow[T any](r Ring[T], a T, n int) T {
	out := r.One()
	for range n {
		out = r.Mul(out, a)
	}
	return out
}

// Bracket returns a b - b a.
func Bracket[T any](r Ring[T], a, b T) T { return Sub(r, r.Mul(a, b), r.Mul(b, a)) }

// Zp is the ring of integers modulo P. For a prime P it is the field F_P; P = 1 gives the zero ring.
type Zp struct{ P int64 }

func (z Zp) norm(a int64) int64 {
	a %= z.P
	if a < 0 {
		a += z.P
	}
	return a
}

func (z Zp) Zero() int64          { return 0 }
func (z Zp) One() int64           { return z.norm(1) }
func (z Zp) Add(a, b int64) int64 { return z.norm(z.norm(a) + z.norm(b)) }
func (z Zp) Neg(a int64) int64    { return z.norm(-a) }
func (z Zp) Mul(a, b int64) int64 { return z.norm(z.norm(a) * z.norm(b)) }
func (z Zp) IsZero(a int64) bool  { return z.norm(a) == 0 }
func (z Zp) Inv(a int64) int64    { return z.PowInt(a, z.P-2) }
func (z Zp) Of(a int64) int64     { return z.norm(a) }
func (z Zp) Eq(a, b int64) bool   { return z.norm(a-b) == 0 }
func (z Zp) Div(a, b int64) int64 { return z.Mul(a, z.Inv(b)) }

// PowInt returns a^e for an integer e; a negative e uses the inverse of a.
func (z Zp) PowInt(a, e int64) int64 {
	if e < 0 {
		return z.PowInt(z.Inv(a), -e)
	}
	out, b := z.norm(1), z.norm(a)
	for e > 0 {
		if e&1 == 1 {
			out = z.Mul(out, b)
		}
		b = z.Mul(b, b)
		e >>= 1
	}
	return out
}

// OrderAtMost returns the multiplicative order of a if it is at most limit, and 0 otherwise.
func (z Zp) OrderAtMost(a int64, limit int) int {
	b := z.norm(a)
	if b == 0 {
		return 0
	}
	c := b
	for n := 1; n <= limit; n++ {
		if c == z.norm(1) {
			return n
		}
		c = z.Mul(c, b)
	}
	return 0
}

// ElementOfOrder returns an element of order exactly l, or 0 when it finds none; l must divide P - 1.
func (z Zp) ElementOfOrder(l int) int64 {
	if (z.P-1)%int64(l) != 0 {
		return 0
	}
	for a := int64(2); a < z.P && a < 1000; a++ {
		b := z.PowInt(a, (z.P-1)/int64(l))
		if z.OrderAtMost(b, l) == l {
			return b
		}
	}
	return 0
}
