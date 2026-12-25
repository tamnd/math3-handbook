package transversality

import "math"

// Interval is the closed interval from Lo to Hi. Each operation rounds
// outward, so the result contains the exact result for all points of the
// arguments.
type Interval struct{ Lo, Hi float64 }

func down(x float64) float64 { return math.Nextafter(x, math.Inf(-1)) }
func up(x float64) float64   { return math.Nextafter(x, math.Inf(1)) }

// Point is the interval that contains x only.
func Point(x float64) Interval { return Interval{x, x} }

// Add contains all sums a + b.
func (a Interval) Add(b Interval) Interval {
	return Interval{down(a.Lo + b.Lo), up(a.Hi + b.Hi)}
}

// Neg contains all numbers -a.
func (a Interval) Neg() Interval { return Interval{-a.Hi, -a.Lo} }

// Sub contains all differences a - b.
func (a Interval) Sub(b Interval) Interval { return a.Add(b.Neg()) }

// Mul contains all products a * b.
func (a Interval) Mul(b Interval) Interval {
	p, q, r, s := a.Lo*b.Lo, a.Lo*b.Hi, a.Hi*b.Lo, a.Hi*b.Hi
	return Interval{down(min(p, q, r, s)), up(max(p, q, r, s))}
}

// Widen adds r at both ends.
func (a Interval) Widen(r float64) Interval {
	return Interval{down(a.Lo - r), up(a.Hi + r)}
}

// Mid is a number near the middle of a.
func (a Interval) Mid() float64 { return a.Lo + (a.Hi-a.Lo)/2 }

// Contains reports whether x lies in a.
func (a Interval) Contains(x float64) bool { return a.Lo <= x && x <= a.Hi }

// Inside reports whether a lies in the open interval of b.
func (a Interval) Inside(b Interval) bool { return b.Lo < a.Lo && a.Hi < b.Hi }

// Meets reports whether a and b have a common point.
func (a Interval) Meets(b Interval) bool { return a.Lo <= b.Hi && b.Lo <= a.Hi }

// twoPi contains the number 2 pi, since pi lies between math.Pi and the
// next larger float64.
var twoPi = Interval{2 * math.Pi, 2 * up(math.Pi)}

// cosSin encloses cos(2 pi k t) and sin(2 pi k t) for all t in the interval.
func cosSin(k int, t Interval) (c, s Interval) {
	m := t.Mid()
	u := Point(float64(k)).Mul(Point(m))
	u = u.Sub(Point(math.Floor(u.Lo)))
	a := twoPi.Mul(u).Mul(Point(1.0 / 16))
	c, s = taylor(a)
	for i := 0; i < 4; i++ {
		c, s = c.Mul(c).Sub(s.Mul(s)), Point(2).Mul(s).Mul(c)
	}
	// The angle moves by at most 2 pi k r, and so do cos and sin.
	r := up(math.Max(up(m-t.Lo), up(t.Hi-m)))
	if t.Lo == t.Hi {
		r = 0
	}
	d := Point(float64(k)).Mul(Point(r)).Mul(twoPi).Hi
	return clamp(c.Widen(d)), clamp(s.Widen(d))
}

func clamp(a Interval) Interval {
	return Interval{math.Max(a.Lo, -1), math.Min(a.Hi, 1)}
}

// taylor encloses cos a and sin a for an interval a inside [-0.4, 0.4]. The
// terms up to a^13 are summed, and the rest is less than 1e-15.
func taylor(a Interval) (c, s Interval) {
	c, s = Point(1), Point(0)
	term := Point(1)
	for j := 1; j <= 13; j++ {
		term = term.Mul(a).Mul(Interval{down(1 / float64(j)), up(1 / float64(j))})
		switch j % 4 {
		case 0:
			c = c.Add(term)
		case 1:
			s = s.Add(term)
		case 2:
			c = c.Sub(term)
		case 3:
			s = s.Sub(term)
		}
	}
	return c.Widen(1e-15), s.Widen(1e-15)
}
