package surface

import "math"

// region curvatures

// Curvatures returns the Gauss curvature K = (eg - f^2) / (EG - F^2) and the mean curvature
// H = (eG - 2fF + gE) / (2(EG - F^2)) of x at (u, v), for the chart normal x_u x x_v / |x_u x x_v|. The six
// coefficients come from FirstForm and SecondForm with the step h. K does not depend on the normal; H changes sign
// with it.
func Curvatures(x Patch, u, v, h float64) (K, H float64) {
	E, F, G := FirstForm(x, u, v, h)
	e, f, g := SecondForm(x, u, v, h)
	det := E*G - F*F
	return (e*g - f*f) / det, (e*G - 2*f*F + g*E) / (2 * det)
}

// endregion

// Catenoid returns the chart (cosh v cos u, cosh v sin u, v) of the catenoid.
func Catenoid(u, v float64) Vec {
	return Vec{math.Cosh(v) * math.Cos(u), math.Cosh(v) * math.Sin(u), v}
}

// Helicoid returns the chart (v cos u, v sin u, u) of the helicoid.
func Helicoid(u, v float64) Vec {
	return Vec{v * math.Cos(u), v * math.Sin(u), u}
}
