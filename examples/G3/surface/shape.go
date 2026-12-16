package surface

import "math"

// region second

// SecondForm returns the coefficients e = <N, x_uu>, f = <N, x_uv> and g = <N, x_vv> of the second fundamental
// form at (u, v), with the unit normal N = x_u x x_v / |x_u x x_v| and the second partial derivatives by central
// differences with the step h. The errors are of order h^2 plus rounding errors of order 1e-16 / h^2, so h near
// 1e-4 is a good choice.
func SecondForm(x Patch, u, v, h float64) (e, f, g float64) {
	n, _, _ := Normal(x, u, v, h, 0)
	c := x(u, v)
	xuu := x(u+h, v).Add(x(u-h, v)).Sub(c.Scale(2)).Scale(1 / (h * h))
	xvv := x(u, v+h).Add(x(u, v-h)).Sub(c.Scale(2)).Scale(1 / (h * h))
	xuv := x(u+h, v+h).Sub(x(u+h, v-h)).Sub(x(u-h, v+h)).Add(x(u-h, v-h)).Scale(1 / (4 * h * h))
	return n.Dot(xuu), n.Dot(xuv), n.Dot(xvv)
}

// endregion

// region principal

// Principal returns the principal curvatures k1 >= k2 of x at (u, v) for the normal x_u x x_v, and unit principal
// directions d1 and d2 in R^3. The curvatures are the eigenvalues of M^{-1}B, where M and B are the matrices of
// the first and the second fundamental form, and a direction for k is a nonzero solution of (B - kM)c = 0. At an
// umbilic, where B = kM, every direction is principal, and d1 is x_u / |x_u|.
func Principal(x Patch, u, v, h float64) (k1, k2 float64, d1, d2 Vec) {
	E, F, G := FirstForm(x, u, v, h)
	e, f, g := SecondForm(x, u, v, h)
	det := E*G - F*F
	H := (e*G - 2*f*F + g*E) / (2 * det) // half the trace of M^{-1}B
	K := (e*g - f*f) / det               // the determinant of M^{-1}B
	r := math.Sqrt(math.Max(H*H-K, 0))
	k1, k2 = H+r, H-r
	xu, xv := Partials(x, u, v, h)
	n, _, _ := Normal(x, u, v, h, 0)
	// The two rows of B - k1 M. Each is orthogonal to the solution c, so c is the row turned by a right angle.
	a1, b1 := e-k1*E, f-k1*F
	a2, b2 := f-k1*F, g-k1*G
	if a2*a2+b2*b2 > a1*a1+b1*b1 {
		a1, b1 = a2, b2
	}
	if a1*a1+b1*b1 < 1e-18*(e*e+f*f+g*g+1) {
		d1 = xu.Scale(1 / xu.Norm())
	} else {
		w := xu.Scale(b1).Sub(xv.Scale(a1))
		d1 = w.Scale(1 / w.Norm())
	}
	return k1, k2, d1, n.Cross(d1)
}

// endregion

// Graph returns the chart (u, v, h(u, v)) of the graph of h.
func Graph(h func(u, v float64) float64) Patch {
	return func(u, v float64) Vec { return Vec{u, v, h(u, v)} }
}

// Ellipsoid returns the chart (a cos v cos u, b cos v sin u, c sin v) of the ellipsoid with the semi-axes a, b, c.
func Ellipsoid(a, b, c float64) Patch {
	return func(u, v float64) Vec {
		return Vec{a * math.Cos(v) * math.Cos(u), b * math.Cos(v) * math.Sin(u), c * math.Sin(v)}
	}
}
