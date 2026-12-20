// Package frobenius tests plane fields for involutivity and follows them, for G4, Chapter 11: the test
// theta ∧ d theta = 0 for a polynomial 1-form on R^3, the test det(X, Y, [X, Y]) = 0 for two polynomial fields,
// the four moves of the parking car whose gap is t^2 times the bracket of drive and steer, and the solution of a
// total equation u_x = f, u_y = g along x then y and along y then x, which agree when the plane field is
// involutive and differ when it is not.
package frobenius

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G4/flow"
	"github.com/tamnd/math3-handbook/examples/G4/forms"
)

// region involutive

// PField is a vector field on R^n with polynomial components.
type PField []forms.Poly

// Bracket returns the Lie bracket [X, Y] = DY X - DX Y of two polynomial fields, with exact integer arithmetic.
func Bracket(X, Y PField) PField {
	out := make(PField, len(X))
	for i := range X {
		s := forms.Poly{}
		for j := range X {
			s = s.Add(Y[i].Deriv(j).Mul(X[j]))
			s = s.Add(X[i].Deriv(j).Mul(Y[j]).Scale(-1))
		}
		out[i] = s
	}
	return out
}

// Det3 returns the determinant of the 3 x 3 matrix with the columns X, Y and Z, a polynomial on R^3.
func Det3(X, Y, Z PField) forms.Poly {
	term := func(a, b, c forms.Poly) forms.Poly { return a.Mul(b).Mul(c) }
	d := term(X[0], Y[1], Z[2]).Add(term(Y[0], Z[1], X[2])).Add(term(Z[0], X[1], Y[2]))
	d = d.Add(term(Z[0], Y[1], X[2]).Scale(-1)).Add(term(X[0], Z[1], Y[2]).Scale(-1))
	return d.Add(term(Y[0], X[1], Z[2]).Scale(-1))
}

// FieldsInvolutive reports whether the plane field spanned by X and Y on R^3 is involutive: [X, Y] lies in the
// span of X and Y wherever they are independent, which for polynomials means that det(X, Y, [X, Y]) is 0.
func FieldsInvolutive(X, Y PField) bool {
	return len(Det3(X, Y, Bracket(X, Y))) == 0
}

// ThetaDTheta returns the 3-form theta ∧ d theta of a 1-form theta on R^3.
func ThetaDTheta(theta forms.Form) forms.Form {
	return theta.Wedge(theta.D())
}

// FormInvolutive reports whether the plane field ker theta of a nowhere zero 1-form theta on R^3 is involutive,
// by the criterion theta ∧ d theta = 0.
func FormInvolutive(theta forms.Form) bool {
	return len(ThetaDTheta(theta).C) == 0
}

// endregion

// region parking

// Drive and Steer are the two motions of the car on R^2 x S^1 with the coordinates (x, y, phi):
// drive is V = cos phi d/dx + sin phi d/dy and steer is S = d/dphi.
func Drive(p []float64) []float64 { return []float64{math.Cos(p[2]), math.Sin(p[2]), 0} }

// Steer turns the car in place.
func Steer(p []float64) []float64 { return []float64{0, 0, 1} }

// DriveFlow and SteerFlow are the exact flows of the two fields.
func DriveFlow(p []float64, t float64) []float64 {
	return []float64{p[0] + t*math.Cos(p[2]), p[1] + t*math.Sin(p[2]), p[2]}
}

// SteerFlow turns the car by the angle t.
func SteerFlow(p []float64, t float64) []float64 { return []float64{p[0], p[1], p[2] + t} }

// Park returns the gap of the four moves drive t, steer t, drive -t, steer -t from p. By @prop:vff-bracket-gap it
// is t^2 [V, S](p) + O(t^3), and [V, S] = sin phi d/dx - cos phi d/dy is the sideways motion.
func Park(p []float64, t float64) []float64 {
	q := SteerFlow(DriveFlow(SteerFlow(DriveFlow(p, t), t), -t), -t)
	return []float64{q[0] - p[0], q[1] - p[1], q[2] - p[2]}
}

// Sideways returns [V, S](p) = (sin phi, -cos phi, 0).
func Sideways(p []float64) []float64 { return []float64{math.Sin(p[2]), -math.Cos(p[2]), 0} }

// endregion

// region surface

// Slope is the right side f(x, y, u) or g(x, y, u) of the total equation u_x = f, u_y = g.
type Slope func(x, y, u float64) float64

// lift returns the field (1, 0, f) or (0, 1, g) on R^3 whose integral curves run along x or along y and stay
// tangent to the plane field du = f dx + g dy.
func lift(h Slope, alongX bool) flow.Field {
	return func(p []float64) []float64 {
		v := h(p[0], p[1], p[2])
		if alongX {
			return []float64{1, 0, v}
		}
		return []float64{0, 1, v}
	}
}

// SolveXY returns u(a, b) from u(0, 0) = u0 by following the plane field first along the x-axis to (a, 0) and then
// along the line x = a to (a, b), with n Runge-Kutta steps on each leg.
func SolveXY(f, g Slope, u0, a, b float64, n int) float64 {
	p := flow.Flow(lift(f, true), []float64{0, 0, u0}, a, n)
	return flow.Flow(lift(g, false), p, b, n)[2]
}

// SolveYX returns u(a, b) by following the plane field first along the y-axis and then along the line y = b.
func SolveYX(f, g Slope, u0, a, b float64, n int) float64 {
	p := flow.Flow(lift(g, false), []float64{0, 0, u0}, b, n)
	return flow.Flow(lift(f, true), p, a, n)[2]
}

// endregion
