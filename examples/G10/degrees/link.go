package degrees

import (
	"errors"
	"math"
	"math/cmplx"
)

// Vec is a point or a vector of R^3.
type Vec [3]float64

func sub(p, q Vec) Vec { return Vec{p[0] - q[0], p[1] - q[1], p[2] - q[2]} }
func dot(p, q Vec) float64 {
	return p[0]*q[0] + p[1]*q[1] + p[2]*q[2]
}
func cross(p, q Vec) Vec {
	return Vec{p[1]*q[2] - p[2]*q[1], p[2]*q[0] - p[0]*q[2], p[0]*q[1] - p[1]*q[0]}
}

// GaussLink returns the Gauss integral of the closed polygons p and q,
//
//	(1/4 pi) sum over the edges of p and q of (x - y) . (dx x dy) / |x - y|^3,
//
// with the midpoints x, y and the edge vectors dx, dy. It approximates the
// double integral, and fine polygons give a number near an integer.
func GaussLink(p, q []Vec) float64 {
	// region gauss
	sum := 0.0
	for i := range p {
		a, b := p[i], p[(i+1)%len(p)]
		x := Vec{(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2}
		dx := sub(b, a)
		for j := range q {
			c, d := q[j], q[(j+1)%len(q)]
			y := Vec{(c[0] + d[0]) / 2, (c[1] + d[1]) / 2, (c[2] + d[2]) / 2}
			r := sub(x, y)
			n := math.Sqrt(dot(r, r))
			sum += dot(r, cross(dx, sub(d, c))) / (n * n * n)
		}
	}
	return sum / (4 * math.Pi)
	// endregion
}

// ErrNotGeneric reports two edges whose shadows in the plane z = 0 touch at
// an end or run parallel, so that a crossing has no clear sign.
var ErrNotGeneric = errors.New("degrees: the projection is not generic")

// CrossLink returns half the sum of the signs of the crossings of p with q in
// the projection to the plane z = 0, seen from z = +infinity. At a crossing,
// let u be the direction of the strand in front (the larger z) and v that of
// the strand behind. The sign is the sign of u_x v_y - u_y v_x.
func CrossLink(p, q []Vec) (int, error) {
	// region crossings
	sum := 0
	for i := range p {
		a, b := p[i], p[(i+1)%len(p)]
		u := sub(b, a)
		for j := range q {
			c, d := q[j], q[(j+1)%len(q)]
			v := sub(d, c)
			det := u[0]*v[1] - u[1]*v[0]
			w := sub(c, a)
			if math.Abs(det) < 1e-14 {
				if math.Abs(w[0]*u[1]-w[1]*u[0]) < 1e-12 {
					return 0, ErrNotGeneric // the shadows lie on one line
				}
				continue
			}
			s := (w[0]*v[1] - w[1]*v[0]) / det // a + s u meets c + t v
			t := (w[0]*u[1] - w[1]*u[0]) / det
			if s < 0 || s >= 1 || t < 0 || t >= 1 {
				continue
			}
			if s < 1e-12 || t < 1e-12 {
				return 0, ErrNotGeneric
			}
			zp, zq := a[2]+s*u[2], c[2]+t*v[2]
			sign := 1
			if det < 0 {
				sign = -1
			}
			if zp < zq { // q is in front: u and v change parts
				sign = -sign
			}
			sum += sign
		}
	}
	if sum%2 != 0 {
		return 0, ErrNotGeneric
	}
	return sum / 2, nil
	// endregion
}

// Stereo maps the point (z, w) of S^3 to R^3 by the stereographic projection
// from (0, -i): with z = x1 + i x2 and w = x3 + i x4, it is
// (x1, x2, x3) / (1 + x4).
func Stereo(z, w complex128) Vec {
	d := 1 + imag(w)
	return Vec{real(z) / d, imag(z) / d, real(w) / d}
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Fibre returns the preimage of [c : 1], with c != 0, under the map
// (z, w) -> [z^a : w^b] of S^3, for a, b >= 1, as polygons with m vertices
// each. The preimage lies on the torus |z| = r, |w| = s with r^a = |c| s^b and
// r^2 + s^2 = 1. On it, z = r e^(i alpha) and w = s e^(i beta) with
// a alpha - b beta = arg c mod 2 pi. This set has g = gcd(a, b) components.
// The k-th component is t -> (alpha_k + 2 pi b' t, 2 pi a' t), with
// a' = a/g, b' = b/g and alpha_k = (arg c + 2 pi k)/a, for k < g.
func Fibre(a, b int, c complex128, m int) [][]Vec {
	// region fibre
	lo, hi := 0.0, 1.0 // r^a / s^b increases from 0 to infinity on (0, 1)
	for range 200 {
		r := (lo + hi) / 2
		if math.Pow(r, float64(a)) < cmplx.Abs(c)*math.Pow(1-r*r, float64(b)/2) {
			lo = r
		} else {
			hi = r
		}
	}
	r := (lo + hi) / 2
	s := math.Sqrt(1 - r*r)
	g := gcd(a, b)
	ap, bp := a/g, b/g
	curves := make([][]Vec, g)
	for k := range curves {
		alpha := (cmplx.Phase(c) + 2*math.Pi*float64(k)) / float64(a)
		curves[k] = make([]Vec, m)
		for j := range curves[k] {
			t := 2 * math.Pi * float64(j) / float64(m)
			z := cmplx.Rect(r, alpha+float64(bp)*t)
			w := cmplx.Rect(s, float64(ap)*t)
			curves[k][j] = Stereo(z, w)
		}
	}
	return curves
	// endregion
}

// Tilt turns the polygon p by the angle 0.37 about the x axis and then by
// 0.23 about the y axis. It moves a curve that lies in a vertical plane, whose
// shadow is a segment, to a curve with a generic shadow. A rotation changes
// neither the Gauss integral nor the linking number.
func Tilt(p []Vec) []Vec {
	c1, s1 := math.Cos(0.37), math.Sin(0.37)
	c2, s2 := math.Cos(0.23), math.Sin(0.23)
	q := make([]Vec, len(p))
	for i, x := range p {
		y := Vec{x[0], c1*x[1] - s1*x[2], s1*x[1] + c1*x[2]}
		q[i] = Vec{c2*y[0] + s2*y[2], y[1], -s2*y[0] + c2*y[2]}
	}
	return q
}

// FibreLink returns the linking number of the preimages of [c1 : 1] and
// [c2 : 1] under (z, w) -> [z^a : w^b], by the Gauss integral and by
// crossings, summed over the pairs of components. The curves are tilted
// before the crossings are counted.
func FibreLink(a, b int, c1, c2 complex128, m int) (float64, int, error) {
	F1, F2 := Fibre(a, b, c1, m), Fibre(a, b, c2, m)
	gauss, count := 0.0, 0
	for _, p := range F1 {
		p = Tilt(p)
		for _, q := range F2 {
			q = Tilt(q)
			gauss += GaussLink(p, q)
			n, err := CrossLink(p, q)
			if err != nil {
				return 0, 0, err
			}
			count += n
		}
	}
	return gauss, count, nil
}
