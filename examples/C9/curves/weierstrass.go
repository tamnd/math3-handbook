package curves

// Curve is y^2 = x^3 + Ax + B over Z/M. M is a prime for curves over F_p,
// and p^2 for the lifts of the anomalous attack.
type Curve struct{ A, B, M int64 }

// Point is an affine point, or the point O when Inf is true.
type Point struct {
	X, Y int64
	Inf  bool
}

// O is the point at infinity.
var O = Point{Inf: true}

// The running curves over F_1019.
var (
	PrimeCurve  = Curve{-3, 41, 1019}
	SuperCurve  = Curve{1, 0, 1019}
	AnomCurve   = Curve{5, 33, 1019}
	RunningP    = int64(1019)
	PrimeOrder  = int64(1021)
	SuperOrder  = int64(1020)
	AnomOrder   = int64(1019)
	PairingBase = Point{X: 568, Y: 136}
)

// On reports whether P lies on E.
func (E Curve) On(P Point) bool {
	if P.Inf {
		return true
	}
	m := E.M
	return Mod(P.Y*P.Y-(P.X*P.X%m*P.X+E.A*P.X+E.B), m) == 0
}

// Count is the number of points of E over F_p with p = E.M prime.
func (E Curve) Count() int64 {
	p := E.M
	n := p + 1
	for x := int64(0); x < p; x++ {
		n += Legendre(x*x%p*x+E.A*x+E.B, p)
	}
	return n
}

// Add is the chord and tangent sum. It returns ok = false when a
// denominator is not invertible modulo M, which can happen only for M = p^2.
func (E Curve) Add(P, Q Point) (Point, bool) {
	m := E.M
	if P.Inf {
		return Q, true
	}
	if Q.Inf {
		return P, true
	}
	var num, den int64
	if Mod(P.X-Q.X, m) == 0 {
		if Mod(P.Y+Q.Y, m) == 0 {
			return O, true
		}
		num, den = 3*P.X%m*P.X+E.A, 2*P.Y
	} else {
		num, den = Q.Y-P.Y, Q.X-P.X
	}
	i := Inv(den, m)
	if i == 0 {
		return O, false
	}
	l := Mod(num, m) * i % m
	x := Mod(l*l-P.X-Q.X, m)
	return Point{X: x, Y: Mod(l*Mod(P.X-x, m)-P.Y, m)}, true
}

// Neg is -P.
func (E Curve) Neg(P Point) Point {
	if P.Inf {
		return P
	}
	return Point{X: P.X, Y: Mod(-P.Y, E.M)}
}

// Mul is kP by double and add, for k >= 0.
func (E Curve) Mul(k int64, P Point) (Point, bool) {
	R := O
	for i := 62; i >= 0; i-- {
		var ok bool
		if R, ok = E.Add(R, R); !ok {
			return O, false
		}
		if k>>uint(i)&1 == 1 {
			if R, ok = E.Add(R, P); !ok {
				return O, false
			}
		}
	}
	return R, true
}

// Order is the order of P in a group of points over F_p, by search.
func (E Curve) Order(P Point) int64 {
	k, R := int64(1), P
	for !R.Inf {
		R, _ = E.Add(R, P)
		k++
	}
	return k
}

// Points lists the affine points of E over F_p, with x increasing.
func (E Curve) Points() []Point {
	p := E.M
	var pts []Point
	for x := int64(0); x < p; x++ {
		r, ok := Sqrt(x*x%p*x+E.A*x+E.B, p)
		if !ok {
			continue
		}
		pts = append(pts, Point{X: x, Y: r})
		if r != 0 {
			pts = append(pts, Point{X: x, Y: p - r})
		}
	}
	return pts
}
