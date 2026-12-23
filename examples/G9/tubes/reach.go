// Package tubes bounds the reach of curves and surfaces from samples and
// moves a circle by an ambient isotopy, for Chapter 5 of volume G9.
package tubes

import "math"

// Vec is a point or a vector of space. The last component is 0 in the plane.
type Vec [3]float64

// Sub returns a - b.
func (a Vec) Sub(b Vec) Vec { return a.Add(-1, b) }

// Add returns a + s b.
func (a Vec) Add(s float64, b Vec) Vec {
	return Vec{a[0] + s*b[0], a[1] + s*b[1], a[2] + s*b[2]}
}

// Dot returns the inner product of a and b.
func (a Vec) Dot(b Vec) float64 { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] }

// Norm returns the length of a.
func (a Vec) Norm() float64 { return math.Sqrt(a.Dot(a)) }

// region reach

// Sample is a point of a submanifold with an orthonormal basis of the
// tangent space at this point.
type Sample struct {
	Point   Vec
	Tangent []Vec
}

// Federer returns |y - x|^2 / (2 d), where d is the distance from y - x to
// the tangent space at the point x of p.
func Federer(p Sample, y Vec) float64 {
	w := y.Sub(p.Point)
	normal := w
	for _, e := range p.Tangent {
		normal = normal.Add(-w.Dot(e), e)
	}
	return w.Dot(w) / (2 * normal.Norm())
}

// Reach returns the smallest quotient over all ordered pairs, and the pair.
func Reach(s []Sample) (tau float64, i, j int) {
	tau = math.Inf(1)
	for k, p := range s {
		for l, q := range s {
			if k == l {
				continue
			}
			if r := Federer(p, q.Point); r < tau {
				tau, i, j = r, k, l
			}
		}
	}
	return tau, i, j
}

// endregion

// Curve is a closed curve with its first two derivatives, for the parameter
// t in [0, 2 pi].
type Curve func(t float64) (x, dx, ddx Vec)

// Points takes m points of the curve at equal steps of the parameter.
func (c Curve) Points(m int) []Sample {
	s := make([]Sample, m)
	for k := range s {
		x, dx, _ := c(2 * math.Pi * float64(k) / float64(m))
		s[k] = Sample{x, []Vec{Vec{}.Add(1/dx.Norm(), dx)}}
	}
	return s
}

// Bend returns the largest curvature at m points of the curve.
func (c Curve) Bend(m int) float64 {
	k := 0.0
	for i := 0; i < m; i++ {
		_, d, dd := c(2 * math.Pi * float64(i) / float64(m))
		v := d.Dot(d)
		k = max(k, dd.Add(-dd.Dot(d)/v, d).Norm()/v)
	}
	return k
}

// Ellipse has the half axes a and b.
func Ellipse(a, b float64) Curve {
	return func(t float64) (x, dx, ddx Vec) {
		s, c := math.Sincos(t)
		return Vec{a * c, b * s}, Vec{-a * s, b * c}, Vec{-a * c, -b * s}
	}
}

// Flower is the plane curve r = 1 + a cos(k t) in polar coordinates.
func Flower(a, k float64) Curve {
	return func(t float64) (x, dx, ddx Vec) {
		s, c := math.Sincos(t)
		sk, ck := math.Sincos(k * t)
		r, dr, ddr := 1+a*ck, -a*k*sk, -a*k*k*ck
		return Vec{r * c, r * s},
			Vec{dr*c - r*s, dr*s + r*c},
			Vec{(ddr-r)*c - 2*dr*s, (ddr-r)*s + 2*dr*c}
	}
}

// Knot runs p times the long way and q times the short way around the torus
// with the radii 2 and 1.
func Knot(p, q float64) Curve {
	return func(t float64) (x, dx, ddx Vec) {
		s, c := math.Sincos(p * t)
		sq, cq := math.Sincos(q * t)
		r, dr, ddr := 2+cq, -q*sq, -q*q*cq
		return Vec{r * c, r * s, sq},
			Vec{dr*c - p*r*s, dr*s + p*r*c, q * cq},
			Vec{(ddr-p*p*r)*c - 2*p*dr*s, (ddr-p*p*r)*s + 2*p*dr*c, -q * q * sq}
	}
}

// Torus takes m times k points of the torus with the radii R and r.
func Torus(R, r float64, m, k int) []Sample {
	var out []Sample
	for i := 0; i < m; i++ {
		s, c := math.Sincos(2 * math.Pi * float64(i) / float64(m))
		for j := 0; j < k; j++ {
			sv, cv := math.Sincos(2 * math.Pi * float64(j) / float64(k))
			out = append(out, Sample{
				Vec{(R + r*cv) * c, (R + r*cv) * s, r * sv},
				[]Vec{{-s, c, 0}, {-sv * c, -sv * s, cv}},
			})
		}
	}
	return out
}
