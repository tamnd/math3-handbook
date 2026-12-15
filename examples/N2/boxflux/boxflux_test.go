package boxflux

import (
	"fmt"
	"math"
	"testing"
)

// The field of the cylinder example: (x^3, y^3, z^2), with the divergence
// 3x^2 + 3y^2 + 2z. On [0,1] x [0,2] x [0,3] both sides of Gauss's theorem
// are 48.
func cubic(x [3]float64) [3]float64 {
	return [3]float64{x[0] * x[0] * x[0], x[1] * x[1] * x[1], x[2] * x[2]}
}

// A field with no polynomial structure.
func wavy(x [3]float64) [3]float64 {
	return [3]float64{
		math.Sin(x[0]*x[1]) + x[2],
		math.Exp(x[0]) * math.Cos(x[1]+x[2]),
		x[0] * x[1] * x[2] * x[2],
	}
}

// The inverse square field, smooth away from the origin.
func inverseSquare(x [3]float64) [3]float64 {
	r := math.Sqrt(x[0]*x[0] + x[1]*x[1] + x[2]*x[2])
	r3 := r * r * r
	return [3]float64{x[0] / r3, x[1] / r3, x[2] / r3}
}

func TestCubic(t *testing.T) {
	a, b := [3]float64{0, 0, 0}, [3]float64{1, 2, 3}
	fmt.Printf("%4s %14s %14s\n", "m", "flux", "div integral")
	prev := math.Inf(1)
	for _, m := range []int{5, 10, 20, 40} {
		f, d := FluxOut(cubic, a, b, m), DivIntegral(cubic, a, b, m)
		fmt.Printf("%4d %14.8f %14.8f\n", m, f, d)
		if math.Abs(f-48) > 1e-9 {
			t.Errorf("m = %d: flux %v, want 48", m, f)
		}
		e := math.Abs(d - 48)
		if e > 8.0/float64(m*m) || e > prev {
			t.Errorf("m = %d: div integral %v, error %v", m, d, e)
		}
		prev = e
	}
}

func TestWavy(t *testing.T) {
	a, b := [3]float64{-1, 0, 0.5}, [3]float64{1, 1.5, 2}
	m := 80
	f, d := FluxOut(wavy, a, b, m), DivIntegral(wavy, a, b, m)
	fmt.Printf("wavy: flux %.8f, div integral %.8f\n", f, d)
	if math.Abs(f-d) > 1e-3 {
		t.Errorf("flux %v and div integral %v differ", f, d)
	}
}

// Off the origin the inverse square field has divergence 0. The flux out of
// a box that contains the origin is 4 pi, and out of a box that does not
// contain it, 0.
func TestInverseSquare(t *testing.T) {
	m := 400
	in := FluxOut(inverseSquare, [3]float64{-1, -1, -1}, [3]float64{1, 1, 1}, m)
	out := FluxOut(inverseSquare, [3]float64{1, -1, -1}, [3]float64{3, 1, 1}, m)
	fmt.Printf("inverse square: around the origin %.6f (4 pi = %.6f), away %.2e\n", in, 4*math.Pi, out)
	if math.Abs(in-4*math.Pi) > 1e-4 || math.Abs(out) > 1e-4 {
		t.Errorf("fluxes %v and %v", in, out)
	}
	d := DivIntegral(inverseSquare, [3]float64{1, -1, -1}, [3]float64{3, 1, 1}, 20)
	if math.Abs(d) > 1e-4 {
		t.Errorf("div integral %v away from the origin", d)
	}
}
