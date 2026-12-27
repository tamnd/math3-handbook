package curves

// Edwards is x^2 + y^2 = 1 + D x^2 y^2 over F_P.
type Edwards struct{ D, P int64 }

// EPoint is a point of an Edwards curve. The neutral element is (0, 1).
type EPoint struct{ X, Y int64 }

// Ed34 is the Edwards curve of the chapter, with 1004 = 4 * 251 points.
var Ed34 = Edwards{D: 34, P: 1019}

// On reports whether Q lies on E.
func (E Edwards) On(Q EPoint) bool {
	p, x, y := E.P, Q.X, Q.Y
	return Mod(x*x+y*y-1-E.D*x%p*x%p*y%p*y, p) == 0
}

// region edwards-add
// Add is the Edwards sum. It has no case: the same formula adds two
// different points, doubles a point and adds the neutral element. It
// returns ok = false if a denominator is 0, which cannot happen when D is
// not a square.
func (E Edwards) Add(Q1, Q2 EPoint) (EPoint, bool) {
	p := E.P
	e := E.D * Q1.X % p * Q2.X % p * Q1.Y % p * Q2.Y % p
	i, j := Inv(1+e, p), Inv(1-e, p)
	if i == 0 || j == 0 {
		return EPoint{}, false
	}
	x := Mod(Q1.X*Q2.Y+Q1.Y*Q2.X, p) * i % p
	y := Mod(Q1.Y*Q2.Y-Q1.X*Q2.X, p) * j % p
	return EPoint{x, y}, true
}

// endregion edwards-add

// Points lists the points of E.
func (E Edwards) Points() []EPoint {
	p := E.P
	var pts []EPoint
	for x := int64(0); x < p; x++ {
		den := Inv(1-E.D*x%p*x, p)
		if den == 0 {
			continue
		}
		r, ok := Sqrt(Mod(1-x*x, p)*den, p)
		if !ok {
			continue
		}
		pts = append(pts, EPoint{x, r})
		if r != 0 {
			pts = append(pts, EPoint{x, p - r})
		}
	}
	return pts
}

// Order is the order of Q, by search.
func (E Edwards) Order(Q EPoint) int64 {
	k, R := int64(1), Q
	for R != (EPoint{0, 1}) {
		R, _ = E.Add(R, Q)
		k++
	}
	return k
}

// Montgomery is B v^2 = u^3 + A u^2 + u over F_P.
type Montgomery struct{ A, B, P int64 }

// MontgomeryOf is the Montgomery curve of E, with A = 2(1+d)/(1-d) and
// B = 4/(1-d).
func MontgomeryOf(E Edwards) Montgomery {
	p := E.P
	i := Inv(1-E.D, p)
	return Montgomery{A: 2 * (1 + E.D) % p * i % p, B: 4 * i % p, P: p}
}

// Psi is the map from E to its Montgomery curve.
func (E Edwards) Psi(Q EPoint) Point {
	p := E.P
	if Q.X == 0 && Q.Y == 1 {
		return O
	}
	if Q.X == 0 {
		return Point{X: 0, Y: 0}
	}
	u := (1 + Q.Y) * Inv(1-Q.Y, p) % p
	return Point{X: u, Y: u * Inv(Q.X, p) % p}
}

// On reports whether Q lies on M.
func (M Montgomery) On(Q Point) bool {
	if Q.Inf {
		return true
	}
	p, u := M.P, Q.X
	return Mod(M.B*Q.Y%p*Q.Y-(u*u%p*u+M.A*u%p*u+u), p) == 0
}

// Add is the chord and tangent sum on M.
func (M Montgomery) Add(Q1, Q2 Point) Point {
	p := M.P
	if Q1.Inf {
		return Q2
	}
	if Q2.Inf {
		return Q1
	}
	var l int64
	if Q1.X == Q2.X {
		if Mod(Q1.Y+Q2.Y, p) == 0 {
			return O
		}
		l = Mod(3*Q1.X*Q1.X+2*M.A*Q1.X+1, p) * Inv(2*M.B*Q1.Y, p) % p
	} else {
		l = Mod(Q2.Y-Q1.Y, p) * Inv(Q2.X-Q1.X, p) % p
	}
	u := Mod(M.B*l%p*l-M.A-Q1.X-Q2.X, p)
	return Point{X: u, Y: Mod(l*Mod(Q1.X-u, p)-Q1.Y, p)}
}

// Mul is kQ on M by double and add.
func (M Montgomery) Mul(k int64, Q Point) Point {
	R := O
	for i := 62; i >= 0; i-- {
		R = M.Add(R, R)
		if k>>uint(i)&1 == 1 {
			R = M.Add(R, Q)
		}
	}
	return R
}

// region xladder
// XLadder is u(nP) from u = u(P) by the ladder on one coordinate. The
// registers hold R0 = mP and R1 = (m+1)P as pairs (X : Z), and every digit
// costs one doubling and one addition. It returns ok = false if nP = O.
func (M Montgomery) XLadder(n, u int64) (un int64, ok bool) {
	p, a := M.P, M.A
	dbl := func(x, z int64) (int64, int64) {
		s, t := Mod(x*x-z*z, p), Mod(x*x+a*x%p*z+z*z, p)
		return s * s % p, 4 * x % p * z % p * t % p
	}
	add := func(x0, z0, x1, z1 int64) (int64, int64) {
		f := Mod(x0-z0, p) * Mod(x1+z1, p) % p
		g := Mod(x0+z0, p) * Mod(x1-z1, p) % p
		return (f + g) * (f + g) % p, u * Mod(f-g, p) % p * Mod(f-g, p) % p
	}
	x0, z0, x1, z1 := int64(1), int64(0), Mod(u, p), int64(1)
	for i := 62; i >= 0; i-- {
		if n>>uint(i)&1 == 0 {
			x1, z1 = add(x0, z0, x1, z1)
			x0, z0 = dbl(x0, z0)
		} else {
			x0, z0 = add(x0, z0, x1, z1)
			x1, z1 = dbl(x1, z1)
		}
	}
	if z0 == 0 {
		return 0, false
	}
	return x0 * Inv(z0, p) % p, true
}

// endregion xladder
