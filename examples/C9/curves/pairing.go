package curves

import "math/rand"

// F2 is the element A + Bi of F_{p^2} = F_p(i) with i^2 = -1. This field
// exists for a prime p = 3 mod 4, such as p = 1019.
type F2 struct{ A, B int64 }

// Field2 is F_{p^2} for a prime P = 3 mod 4.
type Field2 struct{ P int64 }

// One is the element 1.
var One = F2{A: 1}

func (F Field2) Add(u, v F2) F2 { return F2{Mod(u.A+v.A, F.P), Mod(u.B+v.B, F.P)} }
func (F Field2) Sub(u, v F2) F2 { return F2{Mod(u.A-v.A, F.P), Mod(u.B-v.B, F.P)} }
func (F Field2) Neg(u F2) F2    { return F2{Mod(-u.A, F.P), Mod(-u.B, F.P)} }

// Mul is (a + bi)(c + di) = (ac - bd) + (ad + bc)i.
func (F Field2) Mul(u, v F2) F2 {
	p := F.P
	return F2{Mod(u.A*v.A-u.B*v.B, p), Mod(u.A*v.B+u.B*v.A, p)}
}

// Inv is 1/(a + bi) = (a - bi)/(a^2 + b^2), and 0 for u = 0.
func (F Field2) Inv(u F2) F2 {
	p := F.P
	r := Inv(Mod(u.A*u.A+u.B*u.B, p), p)
	return F2{u.A * r % p, Mod(-u.B*r, p)}
}

// Pow is u^e for e >= 0.
func (F Field2) Pow(u F2, e int64) F2 {
	r := One
	for ; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = F.Mul(r, u)
		}
		u = F.Mul(u, u)
	}
	return r
}

// Sqrt is a square root of u by the method of Tonelli and Shanks in the
// group of order p^2 - 1, and ok = false if u is not a square.
func (F Field2) Sqrt(u F2) (F2, bool) {
	if u == (F2{}) {
		return u, true
	}
	q1 := F.P*F.P - 1
	if F.Pow(u, q1/2) != One {
		return F2{}, false
	}
	s, t := 0, q1
	for t%2 == 0 {
		s, t = s+1, t/2
	}
	c := F2{A: 1, B: 1} // look for a nonsquare
	for F.Pow(c, q1/2) == One {
		c.A++
	}
	z, x, b := F.Pow(c, t), F.Pow(u, (t+1)/2), F.Pow(u, t)
	for b != One {
		m, bb := 0, b
		for bb != One {
			bb, m = F.Mul(bb, bb), m+1
		}
		g := z
		for j := 0; j < s-m-1; j++ {
			g = F.Mul(g, g)
		}
		x, z = F.Mul(x, g), F.Mul(g, g)
		b, s = F.Mul(b, z), m
	}
	return x, true
}

// Curve2 is y^2 = x^3 + Ax + B with A, B in F_p, read over F_{p^2}.
type Curve2 struct {
	A, B int64
	F    Field2
}

// Point2 is a point over F_{p^2}, or O when Inf is true.
type Point2 struct {
	X, Y F2
	Inf  bool
}

// Over2 is E read over F_{p^2}, for E over F_p with p = 3 mod 4.
func Over2(E Curve) Curve2 { return Curve2{A: E.A, B: E.B, F: Field2{E.M}} }

// Lift is a point of E(F_p) as a point of E(F_{p^2}).
func Lift(P Point) Point2 {
	return Point2{X: F2{A: P.X}, Y: F2{A: P.Y}, Inf: P.Inf}
}

func (E Curve2) rhs(x F2) F2 {
	F := E.F
	x3 := F.Mul(F.Mul(x, x), x)
	return F.Add(F.Add(x3, F.Mul(F2{A: Mod(E.A, F.P)}, x)), F2{A: Mod(E.B, F.P)})
}

// On reports whether P lies on E.
func (E Curve2) On(P Point2) bool {
	return P.Inf || E.F.Mul(P.Y, P.Y) == E.rhs(P.X)
}

// slope is the slope of the chord through R and S, or of the tangent at R
// for R = S. The caller makes sure that the line is not vertical.
func (E Curve2) slope(R, S Point2) F2 {
	F := E.F
	if R == S {
		num := F.Add(F.Mul(F2{A: 3}, F.Mul(R.X, R.X)), F2{A: Mod(E.A, F.P)})
		return F.Mul(num, F.Inv(F.Mul(F2{A: 2}, R.Y)))
	}
	return F.Mul(F.Sub(S.Y, R.Y), F.Inv(F.Sub(S.X, R.X)))
}

func (E Curve2) opposite(R, S Point2) bool {
	return R.X == S.X && E.F.Add(R.Y, S.Y) == F2{}
}

// Add is the chord and tangent sum.
func (E Curve2) Add(R, S Point2) Point2 {
	if R.Inf {
		return S
	}
	if S.Inf {
		return R
	}
	if E.opposite(R, S) {
		return Point2{Inf: true}
	}
	F := E.F
	l := E.slope(R, S)
	x := F.Sub(F.Sub(F.Mul(l, l), R.X), S.X)
	return Point2{X: x, Y: F.Sub(F.Mul(l, F.Sub(R.X, x)), R.Y)}
}

// Mul is kP by double and add, for k >= 0.
func (E Curve2) Mul(k int64, P Point2) Point2 {
	R := Point2{Inf: true}
	for i := 62; i >= 0; i-- {
		R = E.Add(R, R)
		if k>>uint(i)&1 == 1 {
			R = E.Add(R, P)
		}
	}
	return R
}

// Random is a random point of E(F_{p^2}) other than O.
func (E Curve2) Random(rng *rand.Rand) Point2 {
	p := E.F.P
	for {
		x := F2{rng.Int63n(p), rng.Int63n(p)}
		if y, ok := E.F.Sqrt(E.rhs(x)); ok {
			return Point2{X: x, Y: y}
		}
	}
}

// region miller

// line is the value at Q of the line through R and S, the tangent if
// R = S, written y - lambda x - c; it is x - x(R) when the line is vertical.
func (E Curve2) line(R, S, Q Point2) F2 {
	F := E.F
	if E.opposite(R, S) {
		return F.Sub(Q.X, R.X)
	}
	l := E.slope(R, S)
	return F.Sub(F.Sub(Q.Y, R.Y), F.Mul(l, F.Sub(Q.X, R.X)))
}

// vert is x - x(R) at Q, and 1 for R = O.
func (E Curve2) vert(R, Q Point2) F2 {
	if R.Inf {
		return One
	}
	return E.F.Sub(Q.X, R.X)
}

// Miller returns f_{n,P}(Q) for P of order n. It follows the binary digits
// of n with f_{i+j,P} = f_{i,P} f_{j,P} l_{iP,jP} / v_{(i+j)P}, so it takes
// at most 2 log2(n) steps. It returns ok = false if Q is a zero or a pole
// of a factor, which happens only when Q lies in the group of P.
func (E Curve2) Miller(n int64, P, Q Point2) (f F2, ok bool) {
	F := E.F
	L := 0
	for n>>uint(L+1) > 0 {
		L++
	}
	f, T := One, P
	step := func(S Point2) bool { // multiply f by l_{T,S}/v_{T+S} at Q
		U := E.Add(T, S)
		num, den := E.line(T, S, Q), E.vert(U, Q)
		if num == (F2{}) || den == (F2{}) {
			return false
		}
		f, T = F.Mul(f, F.Mul(num, F.Inv(den))), U
		return true
	}
	for i := L - 1; i >= 0; i-- {
		f = F.Mul(f, f)
		if !step(T) {
			return F2{}, false
		}
		if n>>uint(i)&1 == 1 && !step(P) {
			return F2{}, false
		}
	}
	return f, T.Inf
}

// Weil returns e_n(P, Q) = (-1)^n f_{n,P}(Q) / f_{n,Q}(P), for P and Q of
// order n with Q not in the group of P.
func (E Curve2) Weil(n int64, P, Q Point2) (F2, bool) {
	a, ok1 := E.Miller(n, P, Q)
	b, ok2 := E.Miller(n, Q, P)
	if !ok1 || !ok2 {
		return F2{}, false
	}
	e := E.F.Mul(a, E.F.Inv(b))
	if n%2 == 1 {
		e = E.F.Neg(e)
	}
	return e, true
}

// endregion miller

// region mov

// MOV finds m with Q = mP for a point P of E(F_p) of prime order n, when
// n divides p + 1 and not p - 1, so that the embedding degree is 2. It
// moves the problem into F_{p^2} with the Weil pairing and solves it there
// by search, which only a toy n allows. It also returns the number of
// random points that it tried.
func MOV(E Curve, P, Q Point, n int64, rng *rand.Rand) (m int64, tries int) {
	if Q.Inf {
		return 0, 0
	}
	p, E2 := E.M, Over2(E)
	a := p + 1 - E.Count()
	N := p*p + 1 - (a*a - 2*p) // #E(F_{p^2}), by alpha^2 + conj(alpha)^2 = a^2 - 2p
	h := N
	for h%n == 0 {
		h /= n
	}
	for {
		tries++
		T := E2.Mul(h, E2.Random(rng)) // a point of order a power of n
		if T.Inf {
			continue
		}
		for U := E2.Mul(n, T); !U.Inf; U = E2.Mul(n, T) {
			T = U
		}
		if T.X.B == 0 && T.Y.B == 0 {
			continue // T lies in E(F_p), so in the group of P
		}
		zeta, _ := E2.Weil(n, Lift(P), T) // a primitive n-th root of 1
		eta, _ := E2.Weil(n, Lift(Q), T)  // eta = zeta^m
		z := One
		for m = 0; m < n; m++ {
			if z == eta {
				return m, tries
			}
			z = E2.F.Mul(z, zeta)
		}
		panic("no logarithm: the input is not as required")
	}
}

// endregion mov
