package fixedpoint

import (
	"errors"
	"fmt"
	"math"
	"testing"
)

// The fixed point of g(x) = 1/(1+x^2) is the real root of x^3 + x - 1.
const root = 0.6823278038280193

func g(x float64) float64 { return 1 / (1 + x*x) }

// On [1/2, 1] the map g has |g'| <= 3*sqrt(3)/8 < 0.65 (Section 13.3).
const lip = 0.65

func TestIterateBound(t *testing.T) {
	for _, tol := range []float64{1e-3, 1e-6, 1e-12} {
		x, bound, n, err := Iterate(g, lip, 1, tol, 1000)
		if err != nil {
			t.Fatal(err)
		}
		if bound > tol || math.Abs(x-root) > bound {
			t.Errorf("tol %g: x = %v, bound %g, error %g after %d steps", tol, x, bound, math.Abs(x-root), n)
		}
		if n > StepsFor(lip, 0.5, tol) {
			t.Errorf("tol %g: %d steps, more than the a priori %d", tol, n, StepsFor(lip, 0.5, tol))
		}
	}
}

// The error ratio tends to g'(p) = -2p^3, about -0.635: linear convergence.
func TestLinearRate(t *testing.T) {
	x := 1.0
	prev := x - root
	for k := 1; k <= 25; k++ {
		x = g(x)
		e := x - root
		if r := e / prev; k >= 15 && math.Abs(r-(-2*root*root*root)) > 0.01 {
			t.Errorf("step %d: ratio %v", k, r)
		}
		prev = e
	}
}

func TestCubeRoot(t *testing.T) {
	// x = cbrt(x + 1) has the fixed point 1.3247..., the root of x^3 - x - 1.
	h := func(x float64) float64 { return math.Cbrt(x + 1) }
	x, bound, n, err := Iterate(h, 0.21, 1.5, 1e-12, 100)
	if err != nil || math.Abs(x-1.324717957244746) > bound || n > 20 {
		t.Errorf("x = %v, bound %g, n = %d, err %v", x, bound, n, err)
	}
}

func TestErrors(t *testing.T) {
	if _, _, _, err := Iterate(g, 1, 1, 1e-6, 10); !errors.Is(err, ErrBadInput) {
		t.Errorf("err = %v", err)
	}
	if _, _, _, err := Iterate(g, lip, 1, 1e-12, 5); !errors.Is(err, ErrNoConvergence) {
		t.Errorf("err = %v", err)
	}
}

func ExampleIterate() {
	x, bound, n, _ := Iterate(func(x float64) float64 { return 1 / (1 + x*x) }, 0.65, 1, 1e-6, 1000)
	fmt.Printf("x = %.10f after %d steps, |x - p| <= %.2g\n", x, n, bound)
	fmt.Println("a priori steps:", StepsFor(0.65, 0.5, 1e-6))
	// Output:
	// x = 0.6823279450 after 32 steps, |x - p| <= 6.7e-07
	// a priori steps: 33
}
