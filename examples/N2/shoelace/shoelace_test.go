package shoelace

import (
	"math"
	"testing"
)

// ellipse returns m corners of a polygon inscribed in the ellipse with the
// semi-axes a and b and the centre (cx, cy), counterclockwise.
func ellipse(a, b, cx, cy float64, m int) ([]float64, []float64) {
	x, y := make([]float64, m), make([]float64, m)
	for i := range x {
		t := 2 * math.Pi * float64(i) / float64(m)
		x[i], y[i] = cx+a*math.Cos(t), cy+b*math.Sin(t)
	}
	return x, y
}

func TestSmallPolygons(t *testing.T) {
	cases := []struct {
		name string
		x, y []float64
		want float64
	}{
		{"unit square", []float64{0, 1, 1, 0}, []float64{0, 0, 1, 1}, 1},
		{"triangle", []float64{0, 1, 0}, []float64{0, 0, 1}, 0.5},
		{"pentagon", []float64{0, 4, 5, 2, -1}, []float64{0, 0, 3, 5, 2}, 20},
		{"clockwise square", []float64{0, 0, 1, 1}, []float64{0, 1, 1, 0}, -1},
		{"L shape", []float64{0, 2, 2, 1, 1, 0}, []float64{0, 0, 1, 1, 2, 2}, 3},
		// a figure eight: the right loop runs counterclockwise, the left loop clockwise
		{"figure eight", []float64{0, 2, 2, 0, -1, -1}, []float64{0, -1, 1, 0, -1, 1}, 1},
	}
	for _, c := range cases {
		if got := Area(c.x, c.y); math.Abs(got-c.want) > 1e-12 {
			t.Errorf("%s: area %v, want %v", c.name, got, c.want)
		}
	}
}

// The regular n-gon inscribed in the unit circle has the area (n/2) sin(2 pi/n).
func TestRegularPolygons(t *testing.T) {
	t.Logf("%5s %14s %10s", "n", "area", "pi - area")
	for _, n := range []int{6, 12, 96, 1000} {
		x, y := ellipse(1, 1, 0, 0, n)
		got := Area(x, y)
		want := float64(n) / 2 * math.Sin(2*math.Pi/float64(n))
		if math.Abs(got-want) > 1e-12 {
			t.Errorf("n=%d: area %v, want %v", n, got, want)
		}
		t.Logf("%5d %14.10f %10.2e", n, got, math.Pi-got)
	}
	x, y := ellipse(1, 1, 0, 0, 12)
	if math.Abs(Area(x, y)-3) > 1e-12 {
		t.Errorf("the regular 12-gon should have area 3")
	}
}

// The area does not depend on the position of the origin.
func TestTranslation(t *testing.T) {
	x, y := ellipse(3, 2, 0, 0, 50)
	a := Area(x, y)
	for i := range x {
		x[i] += 7.5
		y[i] -= 4.25
	}
	if math.Abs(Area(x, y)-a) > 1e-10 {
		t.Errorf("translated area %v, want %v", Area(x, y), a)
	}
}

// The planimeter on an ellipse with semi-axes 2 and 1: roll times L is the area 2 pi.
func TestPlanimeterEllipse(t *testing.T) {
	const L = 4.0
	want := 2 * math.Pi
	t.Logf("%6s %14s %10s", "m", "L * roll", "error")
	prev := math.Inf(1)
	for _, m := range []int{16, 64, 256, 1024} {
		x, y := ellipse(2, 1, 3, 0.5, m)
		got := L * Planimeter(x, y, L)
		err := math.Abs(got - want)
		t.Logf("%6d %14.10f %10.2e", m, got, err)
		if err > prev {
			t.Errorf("m=%d: the error %g did not fall", m, err)
		}
		prev = err
	}
	if prev > 1e-4 {
		t.Errorf("planimeter error %g for m=1024", prev)
	}
}

// On a polygon, the planimeter measures the area of the polygon once the
// sides are cut into short steps.
func TestPlanimeterSquare(t *testing.T) {
	const L = 3.0
	var x, y []float64
	corners := [][2]float64{{1, -1}, {2, -1}, {2, 0}, {1, 0}}
	const k = 2000 // steps per side
	for i := range corners {
		p, q := corners[i], corners[(i+1)%4]
		for s := 0; s < k; s++ {
			u := float64(s) / k
			x = append(x, p[0]+u*(q[0]-p[0]))
			y = append(y, p[1]+u*(q[1]-p[1]))
		}
	}
	if got := L * Planimeter(x, y, L); math.Abs(got-1) > 1e-6 {
		t.Errorf("square: L * roll = %v, want 1", got)
	}
}
