package skew

// P is the prime 10^9 + 9 of the tests. P - 1 = 24 * 41666667, so F_P has elements of order 2, 3 and 4.
const P int64 = 1000000009

// Kx returns the polynomial ring k[x] over F_p.
func Kx(z Zp) Ore[int64] { return Polys[int64](z) }

// Plane returns the quantum plane k_q[x, y] = k[x][y; sigma] with sigma(x) = q x over F_p, so that y x = q x y.
// An element is sum_j r_j(x) y^j.
func Plane(z Zp, q int64) Ore[Poly[int64]] {
	k := Kx(z)
	return Ore[Poly[int64]]{R: k, Sigma: Subst(k, k.Monomial(z.Of(q), 1))}
}

// PlaneMono returns c x^i y^j in the quantum plane o.
func PlaneMono(o Ore[Poly[int64]], c int64, i, j int) Poly[Poly[int64]] {
	k := o.R.(Ore[int64])
	return o.Monomial(k.Monomial(k.R.(Zp).Of(c), i), j)
}

// PlaneCoeff returns the coefficient of x^i y^j.
func PlaneCoeff(o Ore[Poly[int64]], f Poly[Poly[int64]], i, j int) int64 {
	k := o.R.(Ore[int64])
	return k.Coeff(o.Coeff(f, j), i)
}

// QWeyl returns the quantum Weyl algebra k[x][y; sigma, delta] with sigma(x) = q x and delta(x) = 1 over F_p, so
// that y x - q x y = 1. For q = 1 it is the Weyl algebra A_1 with y = d/dx.
func QWeyl(z Zp, q int64) Ore[Poly[int64]] {
	k := Kx(z)
	s := Subst(k, k.Monomial(z.Of(q), 1))
	return Ore[Poly[int64]]{R: k, Sigma: s, Delta: SigmaDerivation(k, s, k.One())}
}

// Shift returns the shift algebra k[y][x; sigma] with sigma(y) = y + 1, so that x y = (y + 1) x.
func Shift(z Zp) Ore[Poly[int64]] {
	k := Kx(z)
	return Ore[Poly[int64]]{R: k, Sigma: Subst(k, k.Add(k.X(), k.One()))}
}

// Square returns k[y][x; sigma] with sigma(y) = y^2, so that x y = y^2 x. Here sigma is injective and not onto.
func Square(z Zp) Ore[Poly[int64]] {
	k := Kx(z)
	return Ore[Poly[int64]]{R: k, Sigma: Subst(k, k.Mul(k.X(), k.X()))}
}

// DerivationOver returns R[x; delta] with sigma = id, for a derivation delta of R.
func DerivationOver[T any](r Ring[T], delta func(T) T) Ore[T] {
	return Ore[T]{R: r, Sigma: func(a T) T { return a }, Delta: delta}
}

// A1Elem, BElem and A2Elem are the elements of A_1, of A_1[x_2] and of A_2.
type (
	A1Elem = Poly[Poly[int64]]
	BElem  = Poly[A1Elem]
	A2Elem = Poly[BElem]
)

// WeylTwo returns A_2 as the iterated extension A_1[x_2][d_2; d/dx_2], with A_1 = k[x_1][d_1; d/dx_1]. An element
// of A_1[x_2] is a polynomial in the central x_2 with coefficients in A_1.
func WeylTwo(z Zp) (a1 Ore[Poly[int64]], b Ore[A1Elem], a2 Ore[BElem]) {
	a1 = QWeyl(z, 1)
	b = Polys[A1Elem](a1)
	deriv := func(f BElem) BElem {
		var out BElem
		for n := 1; n < len(f); n++ {
			c := a1.Zero()
			for range n {
				c = a1.Add(c, f[n])
			}
			out = b.Add(out, b.Monomial(c, n-1))
		}
		return out
	}
	a2 = DerivationOver[BElem](b, deriv)
	return a1, b, a2
}

// ConjPoly returns C[t; conj] over Q(i), with t a = conj(a) t.
func ConjPoly() Ore[GaussRat] { return Ore[GaussRat]{R: QI{}, Sigma: Conj} }
