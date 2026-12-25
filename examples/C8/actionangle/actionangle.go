// Package actionangle computes actions and periods of systems with one degree
// of freedom, or of one separated pair (q, p): the action of a level curve by
// quadrature, the period as 2 pi times the derivative of the action, and the
// complete elliptic integral K by the arithmetic-geometric mean. It belongs to
// Chapter 10 of C8, Classical Mechanics.
package actionangle

import "math"

// K returns the complete elliptic integral of the first kind, the integral of
// 1/sqrt(1 - x^2 sin^2 u) over [0, pi/2], for the modulus 0 <= x < 1, and the
// number of steps of the means. For x = 1 the integral diverges.
func K(x float64) (float64, int) {
	// region agm
	a, b := 1.0, math.Sqrt((1-x)*(1+x))
	n := 0
	for a-b > 1e-15*a && n < 60 {
		a, b = (a+b)/2, math.Sqrt(a*b)
		n++
	}
	return math.Pi / (2 * a), n
	// endregion
}

// Action returns the action of the level curve p^2/(2m) + u(q) = e between its
// turning points a < b, by the midpoint rule with n nodes in the variable s of
// q = (a+b)/2 - (b-a)/2 cos s. It needs u(a) = u(b) = e, u < e between them,
// and u'(a), u'(b) != 0 for the fast convergence.
func Action(u func(float64) float64, m, e, a, b float64, n int) float64 {
	// region action
	c, d := (a+b)/2, (b-a)/2
	sum := 0.0
	for j := 0; j < n; j++ {
		s := (float64(j) + 0.5) * math.Pi / float64(n)
		q := c - d*math.Cos(s)
		p := math.Sqrt(math.Max(0, 2*m*(e-u(q))))
		sum += p * d * math.Sin(s)
	}
	return sum / float64(n)
	// endregion
}

// Period returns the period of the motion on the same level curve, the
// integral of 2m dq/p over [a, b], by the same rule.
func Period(u func(float64) float64, m, e, a, b float64, n int) float64 {
	c, d := (a+b)/2, (b-a)/2
	sum := 0.0
	for j := 0; j < n; j++ {
		s := (float64(j) + 0.5) * math.Pi / float64(n)
		q := c - d*math.Cos(s)
		sum += d * math.Sin(s) * m / math.Sqrt(2*m*(e-u(q)))
	}
	return 2 * math.Pi * sum / float64(n)
}

// PeriodFromAction returns 2 pi times the central difference of the function
// action at e with the step h > 0. The energies e-h and e+h must belong to
// the same family of closed curves as e.
func PeriodFromAction(action func(float64) float64, e, h float64) float64 {
	// region frequency
	return 2 * math.Pi * (action(e+h) - action(e-h)) / (2 * h)
	// endregion
}

// PendulumAction returns the action of the pendulum p^2/2 - cos q: for
// -1 < e <= 1 of the oscillation with the energy e, and for e > 1 of one of
// the two rotations.
func PendulumAction(e float64, n int) float64 {
	u := func(q float64) float64 { return -math.Cos(q) }
	if e > 1 {
		sum := 0.0
		for j := 0; j < n; j++ {
			q := (float64(j) + 0.5) * 2 * math.Pi / float64(n)
			sum += math.Sqrt(2 * (e + math.Cos(q)))
		}
		return sum / float64(n)
	}
	amp := math.Acos(-e)
	return Action(u, 1, e, -amp, amp, n)
}
