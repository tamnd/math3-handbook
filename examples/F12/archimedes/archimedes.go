// Package archimedes holds the computations of F12, Chapter 4: the perimeters of the regular polygons that
// Archimedes doubles from the hexagon to the 96-gon, his chain of rational bounds in Measurement of a Circle,
// Proposition 3, the finite sum of Quadrature of the Parabola, Proposition 23, the triangles that exhaust a
// segment of the parabola y = x^2, and the symptoms of the sections of a right circular cone. The chains of
// bounds and the finite sums use exact rational arithmetic.
package archimedes

import (
	"errors"
	"math"
	"math/big"
)

// Perimeters holds the perimeters of the regular n-gons about (Outer) and in (Inner) a circle of diameter 1.
type Perimeters struct {
	N            int
	Outer, Inner float64
}

// Doubling starts from the hexagons, with outer perimeter 2*sqrt(3) and inner perimeter 3, and doubles the
// number of sides steps times. It returns the perimeters for 6, 12, ..., 6*2^steps sides.
func Doubling(steps int) []Perimeters {
	out := []Perimeters{{6, 2 * math.Sqrt(3), 3}}
	// region doubling
	for i := 0; i < steps; i++ {
		last := out[len(out)-1]
		P := 2 * last.Inner * last.Outer / (last.Inner + last.Outer) // harmonic mean
		p := math.Sqrt(last.Inner * P)                               // geometric mean
		out = append(out, Perimeters{2 * last.N, P, p})
	}
	// endregion
	return out
}

// Exact returns n*tan(pi/n) and n*sin(pi/n), the perimeters of the regular n-gons about and in a circle of
// diameter 1.
func Exact(n int) (outer, inner float64) {
	x := math.Pi / float64(n)
	return float64(n) * math.Tan(x), float64(n) * math.Sin(x)
}

// Step is one line of a chain of Archimedes: bounds for the cotangent and the cosecant of an angle, each the
// number of units in the text over the unit (153, 780, 240 or 66).
type Step struct {
	Cot, Csc *big.Rat
}

func q(a, b int64) *big.Rat { return big.NewRat(a, b) }

// Outer is Archimedes' chain for the circumscribed polygons, with the unit 153: lower bounds of cot and csc of
// 30, 15, 7 1/2, 3 3/4 and 1 7/8 degrees. The last line has no csc, which the text does not need.
func Outer() []Step {
	u := int64(153)
	return []Step{
		{q(265, u), q(306, u)},
		{q(571, u), q(4729, 8*u)},    // 591 1/8
		{q(9297, 8*u), q(9377, 8*u)}, // 1162 1/8, 1172 1/8
		{q(9337, 4*u), q(9357, 4*u)}, // 2334 1/4, 2339 1/4
		{q(9347, 2*u), nil},          // 4673 1/2
	}
}

// Inner is Archimedes' chain for the inscribed polygons: upper bounds of cot and csc of the same angles, with the
// units 780, 780, 240, 66 and 66.
func Inner() []Step {
	return []Step{
		{q(1351, 780), q(1560, 780)},
		{q(2911, 780), q(12055, 4*780)},  // 3013 3/4
		{q(1823, 240), q(20227, 11*240)}, // 1838 9/11
		{q(1007, 66), q(6055, 6*66)},     // 1009 1/6
		{q(12097, 6*66), q(8069, 4*66)},  // 2016 1/6, 2017 1/4
	}
}

// CheckOuter checks that each line of a chain of lower bounds follows from the one before. With exact values,
// cot(x/2) = cot x + csc x and csc^2 = cot^2 + 1. So a lower bound of cot(x/2) must be at most the sum of the
// two bounds, and from the second line on, a lower bound c of csc must satisfy c^2 <= cot^2 + 1 for the bound of cot
// on its line. The first line is checked against the exact values for 30 degrees: cot^2 <= 3 and csc <= 2.
func CheckOuter(ch []Step) error {
	one := q(1, 1)
	if sq(ch[0].Cot).Cmp(q(3, 1)) > 0 || ch[0].Csc.Cmp(q(2, 1)) > 0 {
		return errors.New("archimedes: first line is not a lower bound")
	}
	for k, s := range ch {
		if k > 0 && s.Csc != nil && sq(s.Csc).Cmp(new(big.Rat).Add(sq(s.Cot), one)) > 0 {
			return errors.New("archimedes: a bound of csc is too large")
		}
		if k > 0 && s.Cot.Cmp(new(big.Rat).Add(ch[k-1].Cot, ch[k-1].Csc)) > 0 {
			return errors.New("archimedes: a bound of cot is too large")
		}
	}
	return nil
}

// CheckInner checks a chain of upper bounds in the same way, with every inequality turned round.
func CheckInner(ch []Step) error {
	one := q(1, 1)
	if sq(ch[0].Cot).Cmp(q(3, 1)) < 0 || ch[0].Csc.Cmp(q(2, 1)) < 0 {
		return errors.New("archimedes: first line is not an upper bound")
	}
	for k, s := range ch {
		if k > 0 && sq(s.Csc).Cmp(new(big.Rat).Add(sq(s.Cot), one)) < 0 {
			return errors.New("archimedes: a bound of csc is too small")
		}
		if k > 0 && s.Cot.Cmp(new(big.Rat).Add(ch[k-1].Cot, ch[k-1].Csc)) < 0 {
			return errors.New("archimedes: a bound of cot is too small")
		}
	}
	return nil
}

func sq(x *big.Rat) *big.Rat { return new(big.Rat).Mul(x, x) }

// Bounds returns the bounds n/cot and n/csc of the perimeters of the regular n-gons about and in a circle of
// diameter 1 that line k of the chains gives, with n = 6*2^k. The outer perimeter is n*tan, so a lower bound of cot
// gives an upper bound of it; the inner perimeter is n*sin, so an upper bound of csc gives a lower bound of it.
func Bounds(k int) (upper, lower *big.Rat) {
	n := q(int64(6)<<k, 1)
	upper = new(big.Rat).Quo(n, Outer()[k].Cot)
	lower = new(big.Rat).Quo(n, Inner()[k].Csc)
	return upper, lower
}

// Prop23 returns a + a/4 + ... + a/4^n + (1/3)(a/4^n), the left side of Quadrature of the Parabola,
// Proposition 23. The proposition says that it equals (4/3)a.
func Prop23(a *big.Rat, n int) *big.Rat {
	sum := new(big.Rat)
	term := new(big.Rat).Set(a)
	for k := 0; k <= n; k++ {
		sum.Add(sum, term)
		if k < n {
			term.Quo(term, q(4, 1))
		}
	}
	return sum.Add(sum, new(big.Rat).Quo(term, q(3, 1)))
}

// Triangle returns the area of the triangle with the vertices (a, a^2), (b, b^2) and ((a+b)/2, ((a+b)/2)^2) on the
// parabola y = x^2, computed from the coordinates.
func Triangle(a, b *big.Rat) *big.Rat {
	m := new(big.Rat).Quo(new(big.Rat).Add(a, b), q(2, 1))
	// twice the signed area: (b - a)(m^2 - a^2) - (m - a)(b^2 - a^2)
	t1 := new(big.Rat).Mul(new(big.Rat).Sub(b, a), new(big.Rat).Sub(sq(m), sq(a)))
	t2 := new(big.Rat).Mul(new(big.Rat).Sub(m, a), new(big.Rat).Sub(sq(b), sq(a)))
	d := new(big.Rat).Sub(t1, t2)
	return new(big.Rat).Abs(d.Quo(d, q(2, 1)))
}

// Polygon returns the area of the polygon inscribed in the segment of y = x^2 under the chord from x = a to
// x = b after k rounds of Archimedes' triangles: round 0 is the one triangle, and each round puts a triangle on
// each new chord.
func Polygon(a, b *big.Rat, k int) *big.Rat {
	type chord struct{ a, b *big.Rat }
	cs := []chord{{a, b}}
	area := new(big.Rat)
	for r := 0; r <= k; r++ {
		var next []chord
		for _, c := range cs {
			area.Add(area, Triangle(c.a, c.b))
			m := new(big.Rat).Quo(new(big.Rat).Add(c.a, c.b), q(2, 1))
			next = append(next, chord{c.a, m}, chord{m, c.b})
		}
		cs = next
	}
	return area
}

// Segment returns (b - a)^3/6, the area between the chord and the parabola y = x^2 from x = a to x = b.
func Segment(a, b *big.Rat) *big.Rat {
	d := new(big.Rat).Sub(b, a)
	return new(big.Rat).Quo(new(big.Rat).Mul(d, sq(d)), q(6, 1))
}

// Symptom returns the coefficients l and c of y^2 = l x + c x^2 for the section of the double cone with vertex at
// the origin, axis the z-axis and half-angle alpha, by the plane through P = (-s sin alpha, 0, s cos alpha) that is
// spanned by u = (sin phi, 0, cos phi) and (0, 1, 0). Here x is the distance from P along u, and y the coordinate
// along (0, 1, 0).
func Symptom(alpha, phi, s float64) (l, c float64) {
	l = 2 * s * math.Sin(alpha) * math.Sin(alpha+phi) / math.Cos(alpha)
	c = math.Sin(alpha-phi) * math.Sin(alpha+phi) / (math.Cos(alpha) * math.Cos(alpha))
	return l, c
}

// OnCone reports how far the point P + x u + y (0, 1, 0) of Symptom is from the cone: the value of
// X^2 + Y^2 - (Z tan alpha)^2, which is zero exactly on the double cone.
func OnCone(alpha, phi, s, x, y float64) float64 {
	X := -s*math.Sin(alpha) + x*math.Sin(phi)
	Z := s*math.Cos(alpha) + x*math.Cos(phi)
	t := math.Tan(alpha)
	return X*X + y*y - Z*Z*t*t
}
