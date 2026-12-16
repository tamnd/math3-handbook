// Package projective computes with points and lines of the projective plane
// over the field F_p of integers modulo a prime p. It finds the line through
// two points and the meet of two lines by the cross product, lists the points
// and lines of P^2(F_p), and checks the theorems of Desargues and Pappus on
// all their configurations. It goes with G2, Chapter 8, Section 8.7.
package projective

// A Vec is a nonzero vector of F_p^3. It stands for a point [x : y : z] or for
// the line ax + by + cz = 0 with coefficients [a : b : c].
type Vec [3]int

// A Plane is the projective plane over F_p, for a prime P.
type Plane struct {
	P int
}

func (pl Plane) mod(a int) int {
	a %= pl.P
	if a < 0 {
		a += pl.P
	}
	return a
}

// inv returns the inverse of a nonzero a modulo P, by Fermat: a^(P-2).
func (pl Plane) inv(a int) int {
	r, b, e := 1, pl.mod(a), pl.P-2
	for e > 0 {
		if e&1 == 1 {
			r = r * b % pl.P
		}
		b = b * b % pl.P
		e >>= 1
	}
	return r
}

// region join-meet
// Cross returns the cross product of u and v modulo P. For two distinct points
// it is the line through them; for two distinct lines it is their common
// point. It is the zero vector exactly when u and v are the same point.
func (pl Plane) Cross(u, v Vec) Vec {
	return Vec{
		pl.mod(u[1]*v[2] - u[2]*v[1]),
		pl.mod(u[2]*v[0] - u[0]*v[2]),
		pl.mod(u[0]*v[1] - u[1]*v[0]),
	}
}

// Dot returns u . v modulo P. A point x lies on a line l when Dot(l, x) = 0.
func (pl Plane) Dot(u, v Vec) int {
	return pl.mod(u[0]*v[0] + u[1]*v[1] + u[2]*v[2])
}

// Normalize scales v so that its last nonzero coordinate is 1. Two vectors
// give the same point exactly when they normalize to the same vector.
func (pl Plane) Normalize(v Vec) Vec {
	for i := 2; i >= 0; i-- {
		if pl.mod(v[i]) != 0 {
			s := pl.inv(v[i])
			return Vec{pl.mod(v[0] * s), pl.mod(v[1] * s), pl.mod(v[2] * s)}
		}
	}
	return Vec{}
}

// endregion join-meet

// IsZero reports whether v is the zero vector modulo P.
func (pl Plane) IsZero(v Vec) bool {
	return pl.mod(v[0]) == 0 && pl.mod(v[1]) == 0 && pl.mod(v[2]) == 0
}

// Collinear reports whether the points a, b, c lie on one line, that is
// whether the determinant with rows a, b, c is 0 modulo P.
func (pl Plane) Collinear(a, b, c Vec) bool {
	return pl.Dot(pl.Cross(a, b), c) == 0
}

// region enumerate
// Points lists the P^2 + P + 1 points of P^2(F_p), each normalized:
// [x : y : 1], then [x : 1 : 0], then [1 : 0 : 0].
func (pl Plane) Points() []Vec {
	var pts []Vec
	for x := 0; x < pl.P; x++ {
		for y := 0; y < pl.P; y++ {
			pts = append(pts, Vec{x, y, 1})
		}
	}
	for x := 0; x < pl.P; x++ {
		pts = append(pts, Vec{x, 1, 0})
	}
	return append(pts, Vec{1, 0, 0})
}

// Lines lists the lines of P^2(F_p). Each line has the same coefficient
// vectors as a point, so the lines are listed by Points too; LineOf gives the
// points on each.
func (pl Plane) Lines() []Vec {
	return pl.Points()
}

// LineOf returns the points of the line l.
func (pl Plane) LineOf(l Vec) []Vec {
	var on []Vec
	for _, x := range pl.Points() {
		if pl.Dot(l, x) == 0 {
			on = append(on, x)
		}
	}
	return on
}

// endregion enumerate

// region pappus
// Pappus checks Pappus's theorem for the points a1, a2, a3 on one line and
// b1, b2, b3 on another, all six different from the common point. It
// returns true when the three cross points ai bj . aj bi are collinear.
func (pl Plane) Pappus(a, b [3]Vec) bool {
	x := func(i, j int) Vec {
		return pl.Cross(pl.Cross(a[i], b[j]), pl.Cross(a[j], b[i]))
	}
	return pl.Collinear(x(0, 1), x(0, 2), x(1, 2))
}

// endregion pappus

// Desargues checks Desargues's theorem for the triangles a and b, which are
// in perspective from a point: the lines a[i] b[i] meet at one point. It
// returns true when the three points where corresponding sides meet are
// collinear.
func (pl Plane) Desargues(a, b [3]Vec) bool {
	side := func(t [3]Vec, i, j int) Vec { return pl.Cross(t[i], t[j]) }
	p := pl.Cross(side(a, 0, 1), side(b, 0, 1))
	q := pl.Cross(side(a, 0, 2), side(b, 0, 2))
	r := pl.Cross(side(a, 1, 2), side(b, 1, 2))
	return pl.Collinear(p, q, r)
}
