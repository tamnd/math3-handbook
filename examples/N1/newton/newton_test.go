package newton

import (
	"errors"
	"fmt"
	"math"
	"testing"
)

const plastic = 1.324717957244746 // the real root of x^3 - x - 1

func cubic(x float64) float64  { return x*x*x - x - 1 }
func dcubic(x float64) float64 { return 3*x*x - 1 }

// The error is squared at each step, up to the factor f2(p)/(2 f1(p)) = 0.93, with f1 and f2
// the first and second derivatives.
func TestQuadratic(t *testing.T) {
	xs := Trace(cubic, dcubic, 1.5, 4)
	for k := 1; k+1 < len(xs); k++ {
		e0, e1 := xs[k]-plastic, xs[k+1]-plastic
		if r := e1 / (e0 * e0); r < 0.85 || r > 0.95 {
			t.Errorf("step %d: e_{n+1}/e_n^2 = %v", k, r)
		}
	}
}

func TestStop(t *testing.T) {
	x, n, err := Newton(cubic, dcubic, 1.5, 1e-10, 50)
	if err != nil || math.Abs(x-plastic) > 1e-15 || n != 5 {
		t.Errorf("x = %v, n = %d, err %v", x, n, err)
	}
	// Heron's iteration for the square root of 2 is Newton's method for x^2 - 2.
	x, _, err = Newton(func(x float64) float64 { return x*x - 2 }, func(x float64) float64 { return 2 * x }, 1, 1e-12, 50)
	if err != nil || math.Abs(x-math.Sqrt2) > 0x1p-52 {
		t.Errorf("sqrt 2: x = %v, err %v", x, err)
	}
}

// From the convex side the iterates decrease to the root (Section 13.4).
func TestMonotone(t *testing.T) {
	xs := Trace(cubic, dcubic, 2, 5)
	for k := 1; k < len(xs); k++ {
		if !(plastic <= xs[k] && xs[k] < xs[k-1]) {
			t.Errorf("step %d: %v after %v", k, xs[k], xs[k-1])
		}
	}
}

func TestFailures(t *testing.T) {
	// A cycle: x^3 - 2x + 2 from 0 goes 0, 1, 0, 1, ...
	f := func(x float64) float64 { return x*x*x - 2*x + 2 }
	df := func(x float64) float64 { return 3*x*x - 2 }
	xs := Trace(f, df, 0, 6)
	for k, x := range xs {
		if x != float64(k%2) {
			t.Errorf("cycle: x_%d = %v", k, x)
		}
	}
	if _, _, err := Newton(f, df, 0, 1e-10, 100); !errors.Is(err, ErrNoConvergence) {
		t.Errorf("cycle: err = %v", err)
	}
	// A flat tangent: f'(1/sqrt 3) = 0 for x^3 - x - 1.
	if _, _, err := Newton(cubic, func(float64) float64 { return 0 }, 1, 1e-10, 10); !errors.Is(err, ErrFlat) {
		t.Errorf("flat: err = %v", err)
	}
	// A runaway: for the cube root each step doubles |x| and changes the sign.
	cb := func(x float64) float64 { return math.Cbrt(x) }
	dcb := func(x float64) float64 { return 1 / (3 * math.Cbrt(x*x)) }
	xs = Trace(cb, dcb, 1, 5)
	for k := 1; k < len(xs); k++ {
		if math.Abs(xs[k]+2*xs[k-1]) > 1e-9*math.Abs(xs[k]) {
			t.Errorf("runaway: x_%d = %v", k, xs[k])
		}
	}
}

// At the double root of (x - 1)^2 the error is halved at each step: linear
// convergence with rate 1/2.
func TestDoubleRoot(t *testing.T) {
	f := func(x float64) float64 { return (x - 1) * (x - 1) }
	df := func(x float64) float64 { return 2 * (x - 1) }
	xs := Trace(f, df, 2, 20)
	for k := 1; k < len(xs); k++ {
		if r := (xs[k] - 1) / (xs[k-1] - 1); math.Abs(r-0.5) > 1e-12 {
			t.Errorf("step %d: ratio %v", k, r)
		}
	}
}

func ExampleTrace() {
	for n, x := range Trace(cubic, dcubic, 1.5, 5) {
		fmt.Printf("%d  %.16f  %.1e\n", n, x, math.Abs(x-plastic))
	}
	// Output:
	// 0  1.5000000000000000  1.8e-01
	// 1  1.3478260869565217  2.3e-02
	// 2  1.3252003989509069  4.8e-04
	// 3  1.3247181739990537  2.2e-07
	// 4  1.3247179572447898  4.4e-14
	// 5  1.3247179572447461  0.0e+00
}
