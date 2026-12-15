package arclength

import (
	"fmt"
	"math"
	"testing"
)

// The ellipse (2 cos t, sin t) on [0, 2 pi] and its speed.
func ellipse(t float64) []float64 { return []float64{2 * math.Cos(t), math.Sin(t)} }

func ellipseSpeed(t float64) float64 { return math.Hypot(2*math.Sin(t), math.Cos(t)) }

// ellipseLength is the perimeter of the ellipse with semi-axes 2 and 1.
const ellipseLength = 9.688448220547647

func circle(t float64) []float64 { return []float64{math.Cos(t), math.Sin(t)} }

func cycloid(t float64) []float64 { return []float64{t - math.Sin(t), 1 - math.Cos(t)} }

func helix(t float64) []float64 { return []float64{math.Cos(t), math.Sin(t), 0.25 * t} }

// The regular n-gon inscribed in the unit circle has perimeter 2n sin(pi/n).
func TestCircle(t *testing.T) {
	for _, n := range []int{3, 6, 12, 96} {
		got := PolygonLength(circle, 0, 2*math.Pi, n)
		want := 2 * float64(n) * math.Sin(math.Pi/float64(n))
		if math.Abs(got-want) > 1e-12 {
			t.Errorf("n=%d: polygon %v, want %v", n, got, want)
		}
	}
}

// One arch of the cycloid has length 8, and the helix with c = 0.25 has
// length 4 pi sqrt(1.0625) over two turns.
func TestKnownLengths(t *testing.T) {
	cycSpeed := func(t float64) float64 { return 2 * math.Abs(math.Sin(t/2)) }
	if e := math.Abs(SimpsonLength(cycSpeed, 0, 2*math.Pi, 64) - 8); e > 1e-6 {
		t.Errorf("cycloid Simpson error %g", e)
	}
	if e := math.Abs(PolygonLength(cycloid, 0, 2*math.Pi, 4096) - 8); e > 1e-5 {
		t.Errorf("cycloid polygon error %g", e)
	}
	want := 4 * math.Pi * math.Sqrt(1.0625)
	if e := math.Abs(PolygonLength(helix, 0, 4*math.Pi, 4096) - want); e > 1e-5 {
		t.Errorf("helix polygon error %g", e)
	}
}

// Refining the partition makes the polygon longer, never longer than the
// curve, and for a C^2 curve the error falls by about 4 when m doubles.
func TestPolygonRefinement(t *testing.T) {
	prev := 0.0
	for m := 4; m <= 1024; m *= 2 {
		p := PolygonLength(ellipse, 0, 2*math.Pi, m)
		if p < prev || p > ellipseLength {
			t.Fatalf("m=%d: polygon %v after %v", m, p, prev)
		}
		if m >= 32 {
			ratio := (ellipseLength - prev) / (ellipseLength - p)
			if math.Abs(ratio-4) > 0.1 {
				t.Errorf("m=%d: error ratio %v", m, ratio)
			}
		}
		prev = p
	}
}

func ExamplePolygonLength() {
	for m := 8; m <= 64; m *= 2 {
		p := PolygonLength(ellipse, 0, 2*math.Pi, m)
		s := SimpsonLength(ellipseSpeed, 0, 2*math.Pi, m)
		fmt.Printf("m=%d  %.10f  %.1e  %.10f  %.1e\n", m, p, ellipseLength-p, s, s-ellipseLength)
	}
	// Output:
	// m=8  9.4498195444  2.4e-01  9.7646514975  7.6e-02
	// m=16  9.6263503568  6.2e-02  9.6913221492  2.9e-03
	// m=32  9.6728923825  1.6e-02  9.6884601615  1.2e-05
	// m=64  9.6845578547  3.9e-03  9.6884482212  6.2e-10
}
