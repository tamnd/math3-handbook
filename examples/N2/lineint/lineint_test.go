package lineint

import (
	"fmt"
	"math"
	"testing"
)

func circle(m int) []Vec {
	p := make([]Vec, m+1)
	for k := range p {
		t := 2 * math.Pi * float64(k) / float64(m)
		p[k] = Vec{math.Cos(t), math.Sin(t)}
	}
	return p
}

func TestSimpsonGradient(t *testing.T) {
	// The gradient field of f(x, y) = x^2 y along a helix-like curve:
	// the integral is f(end) - f(start).
	grad := func(p Vec) Vec { return Vec{2 * p.X * p.Y, p.X * p.X} }
	gamma := func(t float64) Vec { return Vec{t * math.Cos(t), t * math.Sin(t)} }
	dgamma := func(t float64) Vec {
		return Vec{math.Cos(t) - t*math.Sin(t), math.Sin(t) + t*math.Cos(t)}
	}
	f := func(p Vec) float64 { return p.X * p.X * p.Y }
	got := Simpson(grad, gamma, dgamma, 0, 3, 200)
	want := f(gamma(3)) - f(gamma(0))
	if math.Abs(got-want) > 1e-6 {
		t.Errorf("Simpson = %v, want %v", got, want)
	}
}

func TestPolylineCircle(t *testing.T) {
	rot := func(p Vec) Vec { return Vec{-p.Y, p.X} }
	for _, m := range []int{10, 100, 1000} {
		got := Polyline(rot, circle(m))
		// The chords of the circle give exactly m sin(2 pi / m).
		want := float64(m) * math.Sin(2*math.Pi/float64(m))
		if math.Abs(got-want) > 1e-12 {
			t.Errorf("m=%d: Polyline = %v, want %v", m, got, want)
		}
	}
}

// The solution of exr:li-compute: line integrals from sample points.
func Example_samples() {
	// region samples
	rot := func(p Vec) Vec { return Vec{-p.Y, p.X} }
	for _, m := range []int{10, 100, 1000} {
		s := Polyline(rot, circle(m))
		fmt.Printf("m=%-5d estimate %.8f  error %.1e\n", m, s, s-2*math.Pi)
	}
	// The limacon r = 1/2 + cos t and three points.
	m := 2000
	p := make([]Vec, m+1)
	for k := range p {
		t := 2 * math.Pi * float64(k) / float64(m)
		r := 0.5 + math.Cos(t)
		p[k] = Vec{r * math.Cos(t), r * math.Sin(t)}
	}
	for _, c := range []Vec{{0.25, 0}, {1, 0}, {-0.6, 0}} {
		w := Winding(p, c)
		fmt.Printf("around (%5.2f, %4.2f): estimate %+.6f  rounded %d\n", c.X, c.Y, w, int(math.Round(w)))
	}
	// endregion

	// Output:
	// m=10    estimate 5.87785252  error -4.1e-01
	// m=100   estimate 6.27905195  error -4.1e-03
	// m=1000  estimate 6.28314397  error -4.1e-05
	// around ( 0.25, 0.00): estimate +2.000007  rounded 2
	// around ( 1.00, 0.00): estimate +1.000002  rounded 1
	// around (-0.60, 0.00): estimate -0.000000  rounded 0
}
