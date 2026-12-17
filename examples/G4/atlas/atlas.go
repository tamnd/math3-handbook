// Package atlas checks the charts of the examples of G4, Chapter 1: the stereographic and the graph atlases of the
// sphere S^2, and the rotation group SO(3) with its picture as a ball and its Cayley chart.
package atlas

import "math"

// This file serves G4, Chapter 1: charts of S^2 and the numerical test of their transition maps (alg:smf-transition).

// Vec2 is a point of R^2, and Vec3 a point of R^3.
type (
	Vec2 [2]float64
	Vec3 [3]float64
)

// region charts

// Chart is a chart of S^2: its domain as a test on points of S^2, the map Phi to R^2, the inverse Inv, and a test
// for the points of R^2 in the image.
type Chart struct {
	Name  string
	In    func(p Vec3) bool
	Phi   func(p Vec3) Vec2
	Inv   func(u Vec2) Vec3
	Image func(u Vec2) bool
}

// North is the stereographic projection from the north pole (0, 0, 1), defined on S^2 minus that pole.
var North = Chart{
	Name: "north",
	In:   func(p Vec3) bool { return p[2] < 1-1e-9 },
	Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 - p[2]), p[1] / (1 - p[2])} },
	Inv: func(u Vec2) Vec3 {
		r := u[0]*u[0] + u[1]*u[1]
		return Vec3{2 * u[0] / (r + 1), 2 * u[1] / (r + 1), (r - 1) / (r + 1)}
	},
	Image: func(u Vec2) bool { return true },
}

// South is the stereographic projection from the south pole (0, 0, -1), defined on S^2 minus that pole.
var South = Chart{
	Name: "south",
	In:   func(p Vec3) bool { return p[2] > -1+1e-9 },
	Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 + p[2]), p[1] / (1 + p[2])} },
	Inv: func(u Vec2) Vec3 {
		r := u[0]*u[0] + u[1]*u[1]
		return Vec3{2 * u[0] / (r + 1), 2 * u[1] / (r + 1), (1 - r) / (r + 1)}
	},
	Image: func(u Vec2) bool { return true },
}

// Graph returns the graph chart of S^2 on the open hemisphere where the coordinate i has the sign s (+1 or -1). The
// chart forgets the coordinate i, and the inverse puts it back as s sqrt(1 - |u|^2).
func Graph(i int, s float64) Chart {
	keep := [2]int{(i + 1) % 3, (i + 2) % 3}
	if keep[0] > keep[1] {
		keep[0], keep[1] = keep[1], keep[0]
	}
	name := [3]string{"x", "y", "z"}[i]
	if s > 0 {
		name += "+"
	} else {
		name += "-"
	}
	return Chart{
		Name: name,
		In:   func(p Vec3) bool { return s*p[i] > 1e-9 },
		Phi:  func(p Vec3) Vec2 { return Vec2{p[keep[0]], p[keep[1]]} },
		Inv: func(u Vec2) Vec3 {
			var p Vec3
			p[keep[0]], p[keep[1]] = u[0], u[1]
			p[i] = s * math.Sqrt(1-u[0]*u[0]-u[1]*u[1])
			return p
		},
		Image: func(u Vec2) bool { return u[0]*u[0]+u[1]*u[1] < 1 },
	}
}

// GraphAtlas returns the six graph charts of S^2.
func GraphAtlas() []Chart {
	var out []Chart
	for i := 0; i < 3; i++ {
		out = append(out, Graph(i, 1), Graph(i, -1))
	}
	return out
}

// Inversion is the closed form u / |u|^2 of the transition map from the north chart to the south chart.
func Inversion(u Vec2) Vec2 {
	r := u[0]*u[0] + u[1]*u[1]
	return Vec2{u[0] / r, u[1] / r}
}

// endregion

// region transition

// Transition returns the transition map from chart a to chart b, u -> b.Phi(a.Inv(u)), and reports whether u lies
// in the image under a of the overlap of the two domains.
func Transition(a, b Chart, u Vec2) (Vec2, bool) {
	if !a.Image(u) {
		return Vec2{}, false
	}
	p := a.Inv(u)
	if !a.In(p) || !b.In(p) {
		return Vec2{}, false
	}
	return b.Phi(p), true
}

// Jacobian returns the 2 by 2 Jacobian matrix of the transition from a to b at u, by central differences with the
// step h, and its determinant.
func Jacobian(a, b Chart, u Vec2, h float64) (j [2][2]float64, det float64) {
	for c := 0; c < 2; c++ {
		up, um := u, u
		up[c] += h
		um[c] -= h
		fp, _ := Transition(a, b, up)
		fm, _ := Transition(a, b, um)
		for r := 0; r < 2; r++ {
			j[r][c] = (fp[r] - fm[r]) / (2 * h)
		}
	}
	return j, j[0][0]*j[1][1] - j[0][1]*j[1][0]
}

// Report is the result of a test of one transition map.
type Report struct {
	From, To   string
	Samples    int     // the sample points that lie in the overlap
	MaxRoundup float64 // the largest |a.Phi(a.Inv(u)) - u|
	MinAbsDet  float64 // the smallest |det| of the Jacobian at the samples
}

// Check evaluates the transition map from a to b at the n by n points of the grid [-L, L]^2 that lie in the image of
// the overlap, at a distance at least margin from the edge of that image. It checks that a.Inv is a right inverse of
// a.Phi there, and records the smallest |det| of the Jacobian of the transition map.
func Check(a, b Chart, n int, L, margin float64) Report {
	rep := Report{From: a.Name, To: b.Name, MinAbsDet: math.Inf(1)}
	for i := 0; i < n; i++ {
		for k := 0; k < n; k++ {
			u := Vec2{-L + 2*L*(float64(i)+0.5)/float64(n), -L + 2*L*(float64(k)+0.5)/float64(n)}
			if !inside(a, b, u, margin) {
				continue
			}
			rep.Samples++
			back := a.Phi(a.Inv(u))
			rep.MaxRoundup = math.Max(rep.MaxRoundup, math.Hypot(back[0]-u[0], back[1]-u[1]))
			_, det := Jacobian(a, b, u, 1e-6)
			rep.MinAbsDet = math.Min(rep.MinAbsDet, math.Abs(det))
		}
	}
	return rep
}

// inside reports whether the disc of radius margin about u lies in the image of the overlap, tested at its centre
// and eight points of its edge.
func inside(a, b Chart, u Vec2, margin float64) bool {
	if _, ok := Transition(a, b, u); !ok {
		return false
	}
	for k := 0; k < 8; k++ {
		t := float64(k) * math.Pi / 4
		if _, ok := Transition(a, b, Vec2{u[0] + margin*math.Cos(t), u[1] + margin*math.Sin(t)}); !ok {
			return false
		}
	}
	return true
}

// endregion
