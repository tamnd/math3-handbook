// Package flow integrates vector fields on manifolds and computes Lie brackets, for G4, Chapter 5: the flow of a
// field by the classical Runge-Kutta method, the fields of the chapter on S^2, S^3 and the torus, the Lie bracket in
// coordinates, and the gap of the four flows that the bracket measures.
package flow

import "math"

// region flow

// Field is a vector field on an open set of R^n, or on a manifold in R^n: it gives the vector X(x) at the point x.
type Field func(x []float64) []float64

// axpy returns x + a*v.
func axpy(x []float64, a float64, v []float64) []float64 {
	out := make([]float64, len(x))
	for i := range x {
		out[i] = x[i] + a*v[i]
	}
	return out
}

// Step returns one step of the classical Runge-Kutta method of order 4 for x' = X(x), from x with the step h.
func Step(X Field, x []float64, h float64) []float64 {
	k1 := X(x)
	k2 := X(axpy(x, h/2, k1))
	k3 := X(axpy(x, h/2, k2))
	k4 := X(axpy(x, h, k3))
	out := make([]float64, len(x))
	for i := range x {
		out[i] = x[i] + h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6
	}
	return out
}

// Flow returns theta_t(x), the point at the time t on the integral curve of X that starts at x, by n steps of
// Step. A negative t runs the curve backwards.
func Flow(X Field, x []float64, t float64, n int) []float64 {
	h := t / float64(n)
	y := append([]float64(nil), x...)
	for k := 0; k < n; k++ {
		y = Step(X, y, h)
	}
	return y
}

// endregion

// region bracket

// Bracket returns the Lie bracket [X, Y](x) = DY(x) X(x) - DX(x) Y(x) in coordinates, with the derivatives of the
// fields along X(x) and Y(x) by central differences with the step h.
func Bracket(X, Y Field, x []float64, h float64) []float64 {
	dyx := directional(Y, x, X(x), h)
	dxy := directional(X, x, Y(x), h)
	out := make([]float64, len(x))
	for i := range x {
		out[i] = dyx[i] - dxy[i]
	}
	return out
}

// directional returns DF(x) v = (F(x + hv) - F(x - hv))/(2h) for a field F.
func directional(F Field, x, v []float64, h float64) []float64 {
	p, m := F(axpy(x, h, v)), F(axpy(x, -h, v))
	out := make([]float64, len(x))
	for i := range x {
		out[i] = (p[i] - m[i]) / (2 * h)
	}
	return out
}

// Gap returns the point reached from x by following X, Y, -X and -Y for the time t each, minus x: the gap
// theta^Y_{-t} theta^X_{-t} theta^Y_t theta^X_t (x) - x, which is t^2 [X, Y](x) + O(t^3). Each flow takes n steps.
func Gap(X, Y Field, x []float64, t float64, n int) []float64 {
	y := Flow(X, x, t, n)
	y = Flow(Y, y, t, n)
	y = Flow(X, y, -t, n)
	y = Flow(Y, y, -t, n)
	return axpy(y, -1, x)
}

// endregion

// region fields

// Rotation returns the field x -> a x x on R^3, the velocity of the rotation about the axis a. It is tangent to
// every sphere about 0. Rotation([]float64{0, 0, 1}) is (-y, x, 0).
func Rotation(a []float64) Field {
	return func(x []float64) []float64 {
		return []float64{a[1]*x[2] - a[2]*x[1], a[2]*x[0] - a[0]*x[2], a[0]*x[1] - a[1]*x[0]}
	}
}

// Hopf is the field (-x2, x1, -x4, x3) on R^4, which is tangent to S^3 and has no zero there: it is
// multiplication by i on C^2.
func Hopf(x []float64) []float64 {
	return []float64{-x[1], x[0], -x[3], x[2]}
}

// Torus returns the field d/dtheta + alpha d/dphi on the torus of revolution with the radii a > b, as a field on
// R^3: at the point with the angles (theta, phi) it is the derivative of the parametrization along (1, alpha).
func Torus(a, b, alpha float64) Field {
	return func(x []float64) []float64 {
		theta := math.Atan2(x[1], x[0])
		r := math.Hypot(x[0], x[1])
		phi := math.Atan2(x[2], r-a)
		st, ct, sp, cp := math.Sin(theta), math.Cos(theta), math.Sin(phi), math.Cos(phi)
		R := a + b*cp
		return []float64{-R*st - alpha*b*sp*ct, R*ct - alpha*b*sp*st, alpha * b * cp}
	}
}

// TorusPoint is the point of the torus of revolution with the radii a > b at the angles theta and phi.
func TorusPoint(a, b, theta, phi float64) []float64 {
	R := a + b*math.Cos(phi)
	return []float64{R * math.Cos(theta), R * math.Sin(theta), b * math.Sin(phi)}
}

// endregion
