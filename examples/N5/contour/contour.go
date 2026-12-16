// Package contour computes contour integrals over circles and polygons by
// the trapezoid rule, and the index of a closed polygon about a point, as in
// N5 Chapter 3 (alg:cint-trapezoid and alg:cint-index). For a function that
// is holomorphic on a disc larger than the circle, the error of the rule
// falls geometrically with the number of points.
package contour

import (
	"errors"
	"math"
	"math/cmplx"
)

// Func is a complex function of a complex variable.
type Func func(z complex128) complex128

// ErrOnCurve reports a point that lies on the polygon, where the index is not
// defined.
var ErrOnCurve = errors.New("contour: the point lies on the polygon")

// Circle returns the trapezoid sum with n points for the integral of f over
// the circle C(c, r), run once counterclockwise. With z_k = c + r e^{2 pi i k/n}
// the sum is (2 pi i / n) sum_k f(z_k) (z_k - c).
func Circle(f Func, c complex128, r float64, n int) complex128 {
	// region circle
	var s complex128
	for k := 0; k < n; k++ {
		w := cmplx.Rect(r, 2*math.Pi*float64(k)/float64(n))
		s += f(c+w) * w
	}
	return s * complex(0, 2*math.Pi/float64(n))
	// endregion
}

// Segment returns the composite trapezoid sum with m pieces for the integral
// of f over the segment [z0, z1].
func Segment(f Func, z0, z1 complex128, m int) complex128 {
	d := z1 - z0
	s := (f(z0) + f(z1)) / 2
	for j := 1; j < m; j++ {
		s += f(z0 + d*complex(float64(j)/float64(m), 0))
	}
	return s * d / complex(float64(m), 0)
}

// Polygon returns the sum of the trapezoid sums over the segments
// [v[0], v[1]], ..., [v[len-2], v[len-1]], with m pieces on each segment.
func Polygon(f Func, v []complex128, m int) complex128 {
	var s complex128
	for j := 1; j < len(v); j++ {
		s += Segment(f, v[j-1], v[j], m)
	}
	return s
}

// Index returns the index of the closed polygon [v[0], ..., v[len-1], v[0]]
// about a, from the sum of the angles through which the polygon turns as
// seen from a. Each angle is the principal argument of (v[j+1] - a)/(v[j] - a),
// which lies in (-pi, pi), since no segment passes through a.
func Index(v []complex128, a complex128) (int, error) {
	n := len(v)
	// region index
	total := 0.0
	for j := 0; j < n; j++ {
		p, q := v[j]-a, v[(j+1)%n]-a
		if onSegment(p, q) {
			return 0, ErrOnCurve
		}
		total += cmplx.Phase(q / p)
	}
	return int(math.Round(total / (2 * math.Pi))), nil
	// endregion
}

// onSegment reports whether 0 lies on the segment [p, q].
func onSegment(p, q complex128) bool {
	cross := real(p)*imag(q) - imag(p)*real(q)
	if math.Abs(cross) > 1e-14*(cmplx.Abs(p)+cmplx.Abs(q)) {
		return false
	}
	return real(p)*real(q)+imag(p)*imag(q) <= 0
}
