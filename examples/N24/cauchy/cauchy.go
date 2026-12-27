// Package cauchy computes Cauchy integrals over closed curves and arcs, their
// limits on the curve, and the singular integral operator S. It has the
// methods of volume N24, Chapter 6.
package cauchy

import (
	"math"
	"math/cmplx"
)

// A Curve is a closed curve with the period 2 pi in its parameter. The inside
// is on the left. G is the point and D its derivative.
type Curve struct {
	G, D func(s float64) complex128
}

// A Density is a function on a curve, as a function of the point.
type Density func(t complex128) complex128

// Ellipse returns the ellipse (a cos s, b sin s).
func Ellipse(a, b float64) Curve {
	return Curve{
		G: func(s float64) complex128 { return complex(a*math.Cos(s), b*math.Sin(s)) },
		D: func(s float64) complex128 { return complex(-a*math.Sin(s), b*math.Cos(s)) },
	}
}

// Kite returns the curve (cos s + .65 cos 2s - .65, 1.5 sin s), which has a dent.
func Kite() Curve {
	return Curve{
		G: func(s float64) complex128 {
			return complex(math.Cos(s)+0.65*math.Cos(2*s)-0.65, 1.5*math.Sin(s))
		},
		D: func(s float64) complex128 { return complex(-math.Sin(s)-1.3*math.Sin(2*s), 1.5*math.Cos(s)) },
	}
}

// Integral returns the Cauchy integral of phi at a point z off the curve, by
// the trapezoid rule with n nodes.
func Integral(c Curve, phi Density, z complex128, n int) complex128 {
	h := 2 * math.Pi / float64(n)
	sum := 0i
	for j := 0; j < n; j++ {
		s := float64(j) * h
		sum += phi(c.G(s)) * c.D(s) / (c.G(s) - z)
	}
	return sum * complex(h, 0) / (2i * math.Pi)
}

// Near returns the Cauchy integral of phi at a point z close to t = G(s0).
// The value phi(t) is taken out of the density. The number index is 1 for z
// inside the curve and 0 for z outside.
func Near(c Curve, phi Density, z complex128, s0, index float64, n int) complex128 {
	// region near
	at := phi(c.G(s0))
	rest := func(t complex128) complex128 { return phi(t) - at }
	return complex(index, 0)*at + Integral(c, rest, z, n)
	// endregion
}

// S returns the values of S phi at the n nodes with the parameters 2 pi i/n,
// where n is even. For the node i the sum takes only the nodes j for which
// j - i is odd. They lie symmetrically around the singular point.
func S(c Curve, phi Density, n int) []complex128 {
	// region singular
	h := 2 * math.Pi / float64(n)
	t, w := make([]complex128, n), make([]complex128, n)
	for j := range t {
		s := float64(j) * h
		t[j] = c.G(s)
		w[j] = phi(t[j]) * c.D(s) * complex(2*h, 0) / (1i * math.Pi)
	}
	out := make([]complex128, n)
	for i := range out {
		for j := 0; j < n; j++ {
			if (j+i)%2 == 1 {
				out[i] += w[j] / (t[j] - t[i])
			}
		}
	}
	return out
	// endregion
}

// Cut returns the integral of phi(tau)/(tau - t) over the curve without the
// parameters between s0 - left and s0 + right, for t = G(s0). It uses Simpson's
// rule in the logarithm of the distance of the parameters on both sides.
func Cut(c Curve, phi Density, s0, left, right float64, n int) complex128 {
	t := c.G(s0)
	side := func(sign, from float64) complex128 {
		lo, hi := math.Log(from), math.Log(math.Pi)
		h := (hi - lo) / float64(2*n)
		sum := 0i
		for j := 0; j <= 2*n; j++ {
			u := math.Exp(lo + float64(j)*h)
			w := 2.0
			if j%2 == 1 {
				w = 4
			}
			if j == 0 || j == 2*n {
				w = 1
			}
			p := c.G(s0 + sign*u)
			sum += complex(w*u*h/3, 0) * phi(p) * c.D(s0+sign*u) / (p - t)
		}
		return sum
	}
	return side(1, right) + side(-1, left)
}

// Segment returns the Cauchy integral of phi(t) = psi(t) (1 - t^2)^(1/2) over
// the segment from -1 to 1 at a point z off the segment.
func Segment(psi func(t float64) complex128, z complex128, n int) complex128 {
	h := math.Pi / float64(n)
	sum := 0i
	for j := 0; j < n; j++ {
		x := (float64(j) + 0.5) * h
		sum += psi(math.Cos(x)) * complex(math.Sin(x)*math.Sin(x)*h, 0) / (complex(math.Cos(x), 0) - z)
	}
	return sum / (2i * math.Pi)
}

// Power returns the Cauchy integral of t^(-gamma) over the segment from 0 to 1
// at a point z off the segment. The substitution t = e^x and n steps on each
// unit of x see the scale of z.
func Power(gamma float64, z complex128, n int) complex128 {
	lo := math.Log(cmplx.Abs(z)) - 40/(1-gamma)
	m := int(-lo*float64(n)) + 1
	h := -lo / float64(m)
	sum := 0i
	for j := 0; j < m; j++ {
		t := math.Exp(lo + (float64(j)+0.5)*h)
		sum += complex(math.Pow(t, 1-gamma)*h, 0) / (complex(t, 0) - z)
	}
	return sum / (2i * math.Pi)
}

// PowerFactors returns the numbers with which (t - a)^(-gamma) has to be
// multiplied at the first end a of an arc: for the limit from the left, for
// the limit from the right, and for S on the arc.
func PowerFactors(gamma float64) (left, right, arc complex128) {
	cot := complex(0, -1/math.Tan(math.Pi*gamma))
	return (1 + cot) / 2, (-1 + cot) / 2, cot
}
