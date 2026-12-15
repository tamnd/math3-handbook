// Package peano computes Euler polygons for the initial value problem
// y' = f(t, y), y(a) = y0, as in N3 Chapter 10 (alg:asc-euler-polygon). The
// proof of Peano's theorem halves the step again and again. The polygons
// share one Lipschitz bound, so they form an equicontinuous family, and the
// theorem of Arzela and Ascoli gives a convergent subsequence.
package peano

import (
	"errors"
	"math"
	"sort"
)

// Field is the right side f(t, y) of the equation.
type Field func(t, y float64) float64

// Polygon is a function on [T[0], T[m]], linear between the nodes T[i].
type Polygon struct {
	T []float64 // the nodes a = t_0 < t_1 < ... < t_m = b
	Y []float64 // the values at the nodes
}

// ErrBox reports a polygon that leaves the box |y - y0| <= r.
var ErrBox = errors.New("peano: the polygon leaves the box")

// ErrSlope reports a segment steeper than the bound M.
var ErrSlope = errors.New("peano: a slope exceeds the bound M")

// Euler returns the Euler polygon with m equal steps on [a, b]:
// y_{i+1} = y_i + h f(t_i, y_i) with h = (b - a)/m.
func Euler(f Field, a, b, y0 float64, m int) Polygon {
	h := (b - a) / float64(m)
	p := Polygon{T: make([]float64, m+1), Y: make([]float64, m+1)}
	p.T[0], p.Y[0] = a, y0
	// region step
	for i := 0; i < m; i++ {
		p.T[i+1] = a + float64(i+1)*h
		p.Y[i+1] = p.Y[i] + h*f(p.T[i], p.Y[i])
	}
	// endregion
	p.T[m] = b
	return p
}

// At returns the value of the polygon at s, for s in [T[0], T[m]].
func (p Polygon) At(s float64) float64 {
	m := len(p.T) - 1
	i := sort.SearchFloat64s(p.T, s)
	if i == 0 {
		return p.Y[0]
	}
	if i > m {
		return p.Y[m]
	}
	u := (s - p.T[i-1]) / (p.T[i] - p.T[i-1])
	return p.Y[i-1] + u*(p.Y[i]-p.Y[i-1])
}

// MaxSlope returns the largest absolute slope of the segments. It is a
// Lipschitz constant of the polygon.
func (p Polygon) MaxSlope() float64 {
	s := 0.0
	for i := 1; i < len(p.T); i++ {
		s = math.Max(s, math.Abs(p.Y[i]-p.Y[i-1])/(p.T[i]-p.T[i-1]))
	}
	return s
}

// Dist returns the sup distance between two polygons on the same interval.
// The difference is linear between the nodes of p and q, so its largest
// absolute value is at a node of one of them.
func Dist(p, q Polygon) float64 {
	d := 0.0
	for i, s := range p.T {
		d = math.Max(d, math.Abs(p.Y[i]-q.At(s)))
	}
	for i, s := range q.T {
		d = math.Max(d, math.Abs(q.Y[i]-p.At(s)))
	}
	return d
}

// Report holds the results of Refine, one entry for each polygon.
type Report struct {
	Steps []int     // the numbers of steps m0, 2 m0, 4 m0, ...
	Slope []float64 // the largest slope of each polygon
	End   []float64 // the value of each polygon at b
	Gap   []float64 // the sup distance to the polygon before; Gap[0] = 0
	Last  Polygon   // the last polygon
}

// Refine computes the Euler polygons with m0, 2 m0, ..., 2^(levels-1) m0
// steps on [a, b]. It checks that each polygon stays in the box
// |y - y0| <= r and has slopes at most M, where M bounds |f| on the box
// [a, b] x [y0 - r, y0 + r] and b - a <= r/M, as in the proof of Peano's
// theorem.
func Refine(f Field, a, b, y0, r, bound float64, m0, levels int) (Report, error) {
	var rep Report
	var prev Polygon
	for l := 0; l < levels; l++ {
		m := m0 << l
		// region refine
		p := Euler(f, a, b, y0, m)
		for _, y := range p.Y {
			if math.Abs(y-y0) > r {
				return rep, ErrBox
			}
		}
		slope := p.MaxSlope()
		if slope > bound {
			return rep, ErrSlope
		}
		gap := 0.0
		if l > 0 {
			gap = Dist(p, prev)
		}
		// endregion
		rep.Steps = append(rep.Steps, m)
		rep.Slope = append(rep.Slope, slope)
		rep.End = append(rep.End, p.Y[m])
		rep.Gap = append(rep.Gap, gap)
		rep.Last, prev = p, p
	}
	return rep, nil
}
