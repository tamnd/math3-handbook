package surface

import "math"

// This file computes the first fundamental form of a patch, the length of a curve on it and the area of a
// rectangle of parameters (G3 Chapter 4, alg:ffm-coefficients).

// region coefficients

// FirstForm returns the coefficients E = x_u.x_u, F = x_u.x_v and G = x_v.x_v at (u, v), from the central
// differences of Partials with the step h.
func FirstForm(x Patch, u, v, h float64) (e, f, g float64) {
	xu, xv := Partials(x, u, v, h)
	return xu.Dot(xu), xu.Dot(xv), xv.Dot(xv)
}

// endregion

// region length

// CurveLength returns the length of the curve t -> x(u(t), v(t)) for a <= t <= b by the midpoint rule with n
// steps, with the integrand sqrt(E u'^2 + 2F u'v' + G v'^2) and u', v' by central differences.
func CurveLength(x Patch, c func(t float64) (u, v float64), a, b float64, n int, h float64) float64 {
	dt := (b - a) / float64(n)
	sum := 0.0
	for i := 0; i < n; i++ {
		t := a + (float64(i)+0.5)*dt
		u, v := c(t)
		u1, v1 := c(t + h)
		u0, v0 := c(t - h)
		du, dv := (u1-u0)/(2*h), (v1-v0)/(2*h)
		e, f, g := FirstForm(x, u, v, h)
		sum += math.Sqrt(e*du*du + 2*f*du*dv + g*dv*dv)
	}
	return sum * dt
}

// endregion

// region area

// Area returns the area of x on [u0, u1] x [v0, v1] by the midpoint rule on an nu x nv grid, with the integrand
// sqrt(EG - F^2).
func Area(x Patch, u0, u1, v0, v1 float64, nu, nv int, h float64) float64 {
	du, dv := (u1-u0)/float64(nu), (v1-v0)/float64(nv)
	sum := 0.0
	for i := 0; i < nu; i++ {
		for j := 0; j < nv; j++ {
			e, f, g := FirstForm(x, u0+(float64(i)+0.5)*du, v0+(float64(j)+0.5)*dv, h)
			sum += math.Sqrt(math.Max(e*g-f*f, 0))
		}
	}
	return sum * du * dv
}

// endregion

// Loxodrome returns the loxodrome on the unit sphere that crosses the meridians at the angle beta, as a curve in
// the chart Sphere by longitude and latitude, with the latitude t as its parameter and longitude 0 on the
// equator.
func Loxodrome(beta float64) func(t float64) (u, v float64) {
	return func(t float64) (float64, float64) {
		return math.Tan(beta) * math.Log(math.Tan(math.Pi/4+t/2)), t
	}
}
