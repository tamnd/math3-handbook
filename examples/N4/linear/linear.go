// Package linear has the exponential of a 2 by 2 matrix in closed form and
// the classification of planar linear systems x' = Ax by the trace and the
// determinant (N4 Chapter 2, alg:lsys-expm2 and alg:lsys-classify).
package linear

import "math"

// M2 is a real 2 by 2 matrix, stored by rows.
type M2 [2][2]float64

// Expm2 returns e^{tA}. With tau = tr A / 2 and q = tau^2 - det A, the matrix
// B = A - tau I satisfies B^2 = q I by the Cayley-Hamilton theorem, so
// e^{tA} = e^{tau t} (c(t) I + s(t) B), where c and s are cosh and sinh/w for
// q = w^2 > 0, cos and sin/w for q = -w^2 < 0, and 1 and t for q = 0.
func Expm2(a M2, t float64) M2 {
	// region expm2
	tau := (a[0][0] + a[1][1]) / 2
	q := tau*tau - (a[0][0]*a[1][1] - a[0][1]*a[1][0])
	var c, s float64
	switch w := math.Sqrt(math.Abs(q)); {
	case w*math.Abs(t) < 1e-8:
		c, s = 1+q*t*t/2, t*(1+q*t*t/6) // the series, for small |q t^2|
	case q > 0:
		c, s = math.Cosh(w*t), math.Sinh(w*t)/w
	default:
		c, s = math.Cos(w*t), math.Sin(w*t)/w
	}
	e := math.Exp(tau * t)
	return M2{
		{e * (c + s*(a[0][0]-tau)), e * s * a[0][1]},
		{e * s * a[1][0], e * (c + s*(a[1][1]-tau))},
	}
	// endregion
}

// Kind is the type of the equilibrium 0 of a planar system x' = Ax.
type Kind int

// The kinds of equilibria. Degenerate means det A = 0.
const (
	Saddle Kind = iota
	Node
	DegenerateNode
	Focus
	Center
	Degenerate
)

func (k Kind) String() string {
	return [...]string{"saddle", "node", "degenerate node", "focus", "center", "degenerate"}[k]
}

// Classify returns the kind of x' = Ax from tr A and det A, and whether the
// solutions tend to 0 as t -> infinity. Values within eps of a boundary of
// the trace-determinant plane count as on it.
func Classify(tr, det, eps float64) (Kind, bool) {
	// region classify
	disc := tr*tr - 4*det
	switch {
	case math.Abs(det) <= eps:
		return Degenerate, false
	case det < 0:
		return Saddle, false
	case math.Abs(tr) <= eps:
		return Center, false
	case math.Abs(disc) <= eps:
		return DegenerateNode, tr < 0
	case disc > 0:
		return Node, tr < 0
	default:
		return Focus, tr < 0
	}
	// endregion
}
