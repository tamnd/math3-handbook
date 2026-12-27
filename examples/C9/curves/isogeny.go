package curves

// region cgl

// IsoCurve is y^2 = x^3 + Ax + B over F_{p^2}, with the first coordinates
// R[0], R[1], R[2] of its three points of order 2. After a step, (R[0], 0)
// spans the kernel of the step back, and R[1] comes before R[2] in the
// order of less.
type IsoCurve struct {
	F    Field2
	A, B F2
	R    [3]F2
}

// less orders F_{p^2} by the pair (A, B).
func less(u, v F2) bool { return u.A < v.A || (u.A == v.A && u.B < v.B) }

// c is the integer n as an element of F_{p^2}.
func (E IsoCurve) c(n int64) F2 { return F2{A: Mod(n, E.F.P)} }

// J is the j-invariant 1728 * 4A^3 / (4A^3 + 27B^2).
func (E IsoCurve) J() F2 {
	F := E.F
	a3 := F.Mul(E.c(4), F.Mul(E.A, F.Mul(E.A, E.A)))
	d := F.Add(a3, F.Mul(E.c(27), F.Mul(E.B, E.B)))
	return F.Mul(F.Mul(E.c(1728), a3), F.Inv(d))
}

// Step is the 2-isogeny with kernel {O, (x0, 0)}, x0 = R[k], by the
// formulas of Velu: v = 3x0^2 + A, A' = A - 5v and B' = B - 7 x0 v. The
// point (R[i], 0) with i = k + 1 mod 3 goes to (X, 0), X = R[i] +
// v/(R[i] - x0), which spans the kernel of the dual isogeny. The other
// roots of x^3 + A'x + B' = (x - X)(x^2 + Xx + X^2 + A') are
// (-X + s)/2 and (-X - s)/2, with s^2 = -3X^2 - 4A'.
func (E IsoCurve) Step(k int) IsoCurve {
	F := E.F
	x0, ri := E.R[k], E.R[(k+1)%3]
	v := F.Add(F.Mul(E.c(3), F.Mul(x0, x0)), E.A)
	A := F.Sub(E.A, F.Mul(E.c(5), v))
	B := F.Sub(E.B, F.Mul(E.c(7), F.Mul(x0, v)))
	X := F.Add(ri, F.Mul(v, F.Inv(F.Sub(ri, x0))))
	s, ok := F.Sqrt(F.Neg(F.Add(F.Mul(E.c(3), F.Mul(X, X)), F.Mul(E.c(4), A))))
	if !ok {
		panic("the points of order 2 are not defined over F_{p^2}")
	}
	h := F.Inv(E.c(2))
	r1, r2 := F.Mul(F.Sub(s, X), h), F.Mul(F.Neg(F.Add(s, X)), h)
	if less(r2, r1) {
		r1, r2 = r2, r1
	}
	return IsoCurve{F: F, A: A, B: B, R: [3]F2{X, r1, r2}}
}

// Hash is the hash of Charles, Goren and Lauter on the bits m (each 0 or
// 1). For each bit b it takes the step with kernel (R[1 + b], 0), so it
// never takes the step back, and it returns the j-invariant at the end.
func (E IsoCurve) Hash(m []byte) F2 {
	for _, b := range m {
		E = E.Step(1 + int(b))
	}
	return E.J()
}

// endregion cgl

// Start is y^2 = x^3 - x over F_{p^2} for a prime p = 3 mod 4, with
// R = (0, 1, -1). The step with kernel (0, 0) is the endomorphism
// 1 + [i], so it counts as the step back.
func Start(p int64) IsoCurve {
	return IsoCurve{F: Field2{p}, A: F2{A: p - 1}, R: [3]F2{{}, {A: 1}, {A: p - 1}}}
}

// Graph is the 2-isogeny graph of the j-invariants that can be reached
// from E. It returns the j-invariants in the order of a search by
// breadth, a curve for each, and for each the three ends of the steps
// from that curve.
func (E IsoCurve) Graph() (js []F2, curve map[F2]IsoCurve, next map[F2][3]F2) {
	curve, next = map[F2]IsoCurve{E.J(): E}, map[F2][3]F2{}
	js = []F2{E.J()}
	for i := 0; i < len(js); i++ {
		C := curve[js[i]]
		var ends [3]F2
		for k := 0; k < 3; k++ {
			D := C.Step(k)
			j := D.J()
			ends[k] = j
			if _, ok := curve[j]; !ok {
				curve[j] = D
				js = append(js, j)
			}
		}
		next[js[i]] = ends
	}
	return js, curve, next
}
