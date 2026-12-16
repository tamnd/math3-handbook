// Package planecurve computes, for a closed polygon that samples a closed plane curve, the turning angles, a
// continuous angle function and a signed curvature (G3 Chapter 2, alg:gpc-angle), the rotation index
// (alg:gpc-rotation-index), and the area, the length and the isoperimetric ratio (alg:gpc-isoperimetric).
package planecurve

import "math"

// Pt is a point of the plane.
type Pt struct{ X, Y float64 }

// Sub returns p - q.
func (p Pt) Sub(q Pt) Pt { return Pt{p.X - q.X, p.Y - q.Y} }

// Norm returns the length of p.
func (p Pt) Norm() float64 { return math.Hypot(p.X, p.Y) }

// Sample returns the n points f(2 pi i / n), i = 0, ..., n-1, of a curve f on [0, 2 pi].
func Sample(f func(t float64) Pt, n int) []Pt {
	pts := make([]Pt, n)
	for i := range pts {
		pts[i] = f(2 * math.Pi * float64(i) / float64(n))
	}
	return pts
}

// region angle
// Turns returns the turning angles of the closed polygon p[0], ..., p[n-1]: turn[i] is the signed angle in
// (-pi, pi] from the edge that ends at p[i] to the edge that starts at p[i].
func Turns(p []Pt) []float64 {
	n := len(p)
	turn := make([]float64, n)
	for i := range p {
		a := p[i].Sub(p[(i+n-1)%n])
		b := p[(i+1)%n].Sub(p[i])
		turn[i] = math.Atan2(a.X*b.Y-a.Y*b.X, a.X*b.X+a.Y*b.Y)
	}
	return turn
}

// Angles returns a continuous angle function along the edges: theta[i] is an angle of the edge from p[i] to
// p[i+1], with theta[0] in (-pi, pi] and theta[i] = theta[i-1] + turn[i].
func Angles(p []Pt) []float64 {
	n := len(p)
	turn := Turns(p)
	theta := make([]float64, n)
	e := p[1%n].Sub(p[0])
	theta[0] = math.Atan2(e.Y, e.X)
	for i := 1; i < n; i++ {
		theta[i] = theta[i-1] + turn[i]
	}
	return theta
}

// Curvature returns the signed curvature at each vertex: the turning angle divided by the mean length of the
// two edges at the vertex.
func Curvature(p []Pt) []float64 {
	n := len(p)
	turn := Turns(p)
	k := make([]float64, n)
	for i := range p {
		a := p[i].Sub(p[(i+n-1)%n]).Norm()
		b := p[(i+1)%n].Sub(p[i]).Norm()
		k[i] = turn[i] / ((a + b) / 2)
	}
	return k
}

// endregion

// region rotation
// RotationIndex returns the sum of the turning angles divided by 2 pi, and the nearest integer. For a closed
// polygon the sum is an integer multiple of 2 pi, so the two agree up to rounding.
func RotationIndex(p []Pt) (float64, int) {
	sum := 0.0
	for _, a := range Turns(p) {
		sum += a
	}
	r := sum / (2 * math.Pi)
	return r, int(math.Round(r))
}

// endregion

// region iso
// Area returns the signed area of the closed polygon by the shoelace formula; it is positive when the polygon
// runs counterclockwise.
func Area(p []Pt) float64 {
	n := len(p)
	s := 0.0
	for i := range p {
		q := p[(i+1)%n]
		s += p[i].X*q.Y - q.X*p[i].Y
	}
	return s / 2
}

// Length returns the length of the closed polygon.
func Length(p []Pt) float64 {
	n := len(p)
	s := 0.0
	for i := range p {
		s += p[(i+1)%n].Sub(p[i]).Norm()
	}
	return s
}

// IsoRatio returns 4 pi |A| / L^2, which is at most 1 for a simple closed polygon.
func IsoRatio(p []Pt) float64 {
	l := Length(p)
	return 4 * math.Pi * math.Abs(Area(p)) / (l * l)
}

// endregion

// Vertices returns the indices i at which k[i] is larger than both cyclic neighbours or smaller than both.
func Vertices(k []float64) []int {
	n := len(k)
	var out []int
	for i := range k {
		a, b := k[(i+n-1)%n], k[(i+1)%n]
		if (k[i] > a && k[i] > b) || (k[i] < a && k[i] < b) {
			out = append(out, i)
		}
	}
	return out
}
