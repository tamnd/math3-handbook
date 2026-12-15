package components

import (
	"math"
	"math/rand"
	"sort"
	"testing"
)

// The ends of the Cantor intervals of step 10 have exactly 2^j ε-components
// for 3^-(j+1) < ε < 3^-j: the gaps between the 2^j pieces of step j have
// length at least 3^-j, and the gaps inside a piece at most 3^-(j+1).
func TestCantor(t *testing.T) {
	xs := Cantor(10)
	if len(xs) != 2048 {
		t.Fatalf("%d ends", len(xs))
	}
	for j := 0; j < 10; j++ {
		for _, eps := range []float64{0.99 * math.Pow(3, -float64(j)), 1.01 * math.Pow(3, -float64(j+1))} {
			if n := Line(xs, eps); n != 1<<j {
				t.Errorf("eps %v: %d components, want %d", eps, n, 1<<j)
			}
		}
	}
}

// On random points of the line, Labels and Line agree.
func TestLabelsLine(t *testing.T) {
	rng := rand.New(rand.NewSource(6))
	xs := make([]float64, 300)
	for i := range xs {
		xs[i] = 10 * rng.Float64()
	}
	sort.Float64s(xs)
	pts := make([][]float64, len(xs))
	for i, x := range xs {
		pts[i] = []float64{x}
	}
	for _, eps := range []float64{0.001, 0.01, 0.03, 0.1, 1} {
		if _, n := Labels(pts, eps); n != Line(xs, eps) {
			t.Errorf("eps %v: %d and %d", eps, n, Line(xs, eps))
		}
	}
}

// Points on two circles of radius 1 with centres 3 apart form two
// ε-components for ε between the step on a circle and the gap of 1.
func TestCircles(t *testing.T) {
	var pts [][]float64
	for k := 0; k < 100; k++ {
		a := 2 * math.Pi * float64(k) / 100
		pts = append(pts, []float64{math.Cos(a), math.Sin(a)}, []float64{3 + math.Cos(a), math.Sin(a)})
	}
	labels, n := Labels(pts, 0.5)
	if n != 2 || labels[0] == labels[1] || labels[0] != labels[198] {
		t.Errorf("%d components", n)
	}
	if _, n := Labels(pts, 1.5); n != 1 {
		t.Errorf("eps 1.5: %d components", n)
	}
}
