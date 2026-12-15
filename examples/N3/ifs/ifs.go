// Package ifs draws the attractor of an iterated function system of affine
// contractions of the plane, as in N3 Chapter 8. ChaosGame applies maps
// chosen at random (alg:cmap-chaos-game). Iterate applies the Hutchinson
// operator to a set of pixels until the set stops changing
// (alg:cmap-set-iteration).
package ifs

import (
	"math"
	"math/rand"
)

// Point is a point of the plane.
type Point [2]float64

// Affine is the map x -> Ax + B of the plane.
type Affine struct {
	A [2][2]float64
	B [2]float64
}

// Apply returns f(p).
func (f Affine) Apply(p Point) Point {
	return Point{
		f.A[0][0]*p[0] + f.A[0][1]*p[1] + f.B[0],
		f.A[1][0]*p[0] + f.A[1][1]*p[1] + f.B[1],
	}
}

// Lip returns the norm of A for the Euclidean norm, the least contraction
// constant of f. It is the square root of the largest eigenvalue of A^T A.
func (f Affine) Lip() float64 {
	a, b, c, d := f.A[0][0], f.A[0][1], f.A[1][0], f.A[1][1]
	p := a*a + c*c
	q := a*b + c*d
	r := b*b + d*d
	return math.Sqrt((p + r + math.Hypot(p-r, 2*q)) / 2)
}

// System is a list of maps with the probabilities of the chaos game.
type System struct {
	Maps []Affine
	P    []float64
}

// Lip returns the largest contraction constant of the maps, the constant of
// the Hutchinson operator for the Hausdorff distance.
func (s System) Lip() float64 {
	l := 0.0
	for _, f := range s.Maps {
		l = math.Max(l, f.Lip())
	}
	return l
}

func (s System) pick(rng *rand.Rand) int {
	u := rng.Float64()
	for i, p := range s.P {
		if u < p {
			return i
		}
		u -= p
	}
	return len(s.P) - 1
}

// ChaosGame returns the points x_{skip+1}, ..., x_{skip+n} of the chaos game
// from x0. Each step applies one map, chosen with the probabilities P.
func ChaosGame(s System, x0 Point, n, skip int, rng *rand.Rand) []Point {
	out := make([]Point, 0, n)
	x := x0
	for k := 1; k <= n+skip; k++ {
		// region chaos
		i := s.pick(rng)
		x = s.Maps[i].Apply(x)
		if k > skip {
			out = append(out, x)
		}
		// endregion
	}
	return out
}

// Grid is a set of pixels of the window [X0, X1] x [Y0, Y1], divided into
// NX by NY pixels. On[j*NX+i] reports whether pixel (i, j) is in the set.
type Grid struct {
	X0, Y0, X1, Y1 float64
	NX, NY         int
	On             []bool
}

// NewGrid returns the grid with all pixels in the set when full is true,
// and with no pixels otherwise.
func NewGrid(x0, y0, x1, y1 float64, nx, ny int, full bool) Grid {
	g := Grid{X0: x0, Y0: y0, X1: x1, Y1: y1, NX: nx, NY: ny, On: make([]bool, nx*ny)}
	for k := range g.On {
		g.On[k] = full
	}
	return g
}

// Centre returns the centre of pixel (i, j).
func (g Grid) Centre(i, j int) Point {
	return Point{
		g.X0 + (float64(i)+0.5)*(g.X1-g.X0)/float64(g.NX),
		g.Y0 + (float64(j)+0.5)*(g.Y1-g.Y0)/float64(g.NY),
	}
}

// Mark puts the pixel that contains p into the set. Points outside the
// window are dropped.
func (g Grid) Mark(p Point) {
	i := int(math.Floor((p[0] - g.X0) / (g.X1 - g.X0) * float64(g.NX)))
	j := int(math.Floor((p[1] - g.Y0) / (g.Y1 - g.Y0) * float64(g.NY)))
	if i >= 0 && i < g.NX && j >= 0 && j < g.NY {
		g.On[j*g.NX+i] = true
	}
}

// Count returns the number of pixels in the set.
func (g Grid) Count() int {
	n := 0
	for _, on := range g.On {
		if on {
			n++
		}
	}
	return n
}

// Step applies the Hutchinson operator to the centres of the pixels of g,
// and returns the set of the pixels that the images hit.
func (s System) Step(g Grid) Grid {
	next := NewGrid(g.X0, g.Y0, g.X1, g.Y1, g.NX, g.NY, false)
	// region sets
	for j := 0; j < g.NY; j++ {
		for i := 0; i < g.NX; i++ {
			if !g.On[j*g.NX+i] {
				continue
			}
			c := g.Centre(i, j)
			for _, f := range s.Maps {
				next.Mark(f.Apply(c))
			}
		}
	}
	// endregion
	return next
}

// Iterate applies Step until the set stops changing, or maxSteps times. It
// returns the last set and the number of steps.
func (s System) Iterate(g Grid, maxSteps int) (Grid, int) {
	for n := 1; n <= maxSteps; n++ {
		next := s.Step(g)
		same := true
		for k := range g.On {
			if g.On[k] != next.On[k] {
				same = false
				break
			}
		}
		g = next
		if same {
			return g, n
		}
	}
	return g, maxSteps
}

// Hausdorff returns the Hausdorff distance between two finite sets.
func Hausdorff(a, b []Point) float64 {
	return math.Max(oneSided(a, b), oneSided(b, a))
}

func oneSided(a, b []Point) float64 {
	worst := 0.0
	for _, p := range a {
		best := math.Inf(1)
		for _, q := range b {
			best = math.Min(best, math.Hypot(p[0]-q[0], p[1]-q[1]))
		}
		worst = math.Max(worst, best)
	}
	return worst
}

// Sierpinski returns the system of the three maps x -> (x + v)/2 for the
// corners v = (0, 0), (1, 0), (0, 1), with equal probabilities.
func Sierpinski() System {
	h := [2][2]float64{{0.5, 0}, {0, 0.5}}
	return System{
		Maps: []Affine{{h, [2]float64{0, 0}}, {h, [2]float64{0.5, 0}}, {h, [2]float64{0, 0.5}}},
		P:    []float64{1.0 / 3, 1.0 / 3, 1.0 / 3},
	}
}

// Fern returns the four maps of Barnsley's fern, with his probabilities.
func Fern() System {
	return System{
		Maps: []Affine{
			{[2][2]float64{{0, 0}, {0, 0.16}}, [2]float64{0, 0}},
			{[2][2]float64{{0.85, 0.04}, {-0.04, 0.85}}, [2]float64{0, 1.6}},
			{[2][2]float64{{0.20, -0.26}, {0.23, 0.22}}, [2]float64{0, 1.6}},
			{[2][2]float64{{-0.15, 0.28}, {0.26, 0.24}}, [2]float64{0, 0.44}},
		},
		P: []float64{0.01, 0.85, 0.07, 0.07},
	}
}
