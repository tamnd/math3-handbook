package stiff

import (
	"math"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C1/ode"
)

// The values of Robertson's problem at t = 40, from a run of Radau IIA with the tolerance 1e-10.
var robertson40 = []float64{0.7158270687193267, 9.185534764529382e-6, 0.2841637459658862}

func TestStabilityFunctions(t *testing.T) {
	want := map[string]func(z complex128) complex128{
		"implicit Euler": func(z complex128) complex128 { return 1 / (1 - z) },
		"trapezoid":      func(z complex128) complex128 { return (1 + z/2) / (1 - z/2) },
		"RK4":            func(z complex128) complex128 { return 1 + z + z*z/2 + z*z*z/6 + z*z*z*z/24 },
		"Gauss2":         func(z complex128) complex128 { return (1 + z/2 + z*z/12) / (1 - z/2 + z*z/12) },
		"Radau2":         func(z complex128) complex128 { return (1 + z/3) / (1 - 2*z/3 + z*z/6) },
		"Radau3": func(z complex128) complex128 {
			return (1 + 2*z/5 + z*z/20) / (1 - 3*z/5 + 3*z*z/20 - z*z*z/60)
		},
	}
	methods := map[string]RK{"implicit Euler": ImplicitEuler, "trapezoid": Trapezoid, "RK4": RK4,
		"Gauss2": Gauss2, "Radau2": Radau2, "Radau3": Radau3}
	for name, m := range methods {
		for _, z := range []complex128{-1 + 0.5i, 0.3i, -3, 2 - 1i} {
			if d := cmplx.Abs(Stability(m, z) - want[name](z)); d > 1e-13 {
				t.Errorf("%s: R(%v) off by %g", name, z, d)
			}
		}
	}
}

func TestBoundaryLocus(t *testing.T) {
	// BDF1 = implicit Euler: the locus 1 - e^{-i theta} is the circle |z - 1| = 1.
	for _, z := range BoundaryLocus([]float64{-1, 1}, []float64{0, 1}, 64) {
		if math.Abs(cmplx.Abs(z-1)-1) > 1e-14 {
			t.Errorf("BDF1 locus point %v is not on the circle", z)
		}
	}
	// BDF2 and its roots: z = -1 is stable, z = 1 is not (the locus reaches 4 on the real axis).
	a, b := []float64{1.0 / 3, -4.0 / 3, 1}, []float64{0, 0, 2.0 / 3}
	if r := MaxRoot(a, b, -1); r > 1 {
		t.Errorf("BDF2 at z = -1: largest root %g", r)
	}
	if r := MaxRoot(a, b, 1); r < 1 {
		t.Errorf("BDF2 at z = 1: largest root %g", r)
	}
	// AB2 is stable at z = -0.5 and not at z = -1.5.
	a, b = []float64{0, -1, 1}, []float64{-0.5, 1.5, 0}
	if MaxRoot(a, b, -0.5) > 1 || MaxRoot(a, b, -1.5) < 1 {
		t.Error("AB2: wrong stability on the real axis")
	}
	g := RegionGrid(func(z complex128) bool { return cmplx.Abs(Stability(Euler, z)) <= 1 }, -2, 0, -1, 1, 21, 21)
	if !g[10][10] || g[0][0] {
		t.Error("the region of Euler's method is wrong on the grid")
	}
}

func TestRadauOrder(t *testing.T) {
	f := func(t float64, y []float64) []float64 { return []float64{y[0] * math.Cos(t)} }
	jac := func(t float64, y []float64) [][]float64 { return [][]float64{{math.Cos(t)}} }
	errAt := func(n int) float64 {
		h, y := 1/float64(n), []float64{1}
		for i := 0; i < n; i++ {
			y, _, _ = RadauStep(f, jac, float64(i)*h, y, h)
		}
		return math.Abs(y[0] - math.Exp(math.Sin(1)))
	}
	p := math.Log2(errAt(5) / errAt(10))
	if math.Abs(p-5) > 0.3 {
		t.Errorf("Radau IIA order %.2f, want 5", p)
	}
}

func TestRobertson(t *testing.T) {
	r := Radau(Robertson, RobertsonJac, 0, 40, []float64{1, 0, 0}, 1e-10, 1e-14, 1e-6)
	y := r.Y[len(r.Y)-1]
	for i := range y {
		if math.Abs(y[i]-robertson40[i]) > 1e-9*math.Max(1e-4, robertson40[i]) {
			t.Errorf("Radau y%d(40) = %.12g, want %.12g", i+1, y[i], robertson40[i])
		}
	}
	if s := y[0] + y[1] + y[2]; math.Abs(s-1) > 1e-12 {
		t.Errorf("Radau loses mass: sum %g", s)
	}
	b := BDF2(Robertson, RobertsonJac, 0, 40, []float64{1, 0, 0}, 1e-6, 1e-10, 1e-6)
	z := b.Y[len(b.Y)-1]
	for i := range z {
		if math.Abs(z[i]-robertson40[i]) > 1e-3*robertson40[i] {
			t.Errorf("BDF2 y%d(40) = %.8g, want %.8g", i+1, z[i], robertson40[i])
		}
	}
	if b.Steps > 2000 || r.Steps > 200 {
		t.Errorf("too many steps: BDF2 %d, Radau %d", b.Steps, r.Steps)
	}
	// An explicit solver needs thousands of steps for the same interval.
	d := ode.DoPri(Robertson, 0, 40, []float64{1, 0, 0}, 1e-6, 1e-6)
	if len(d.T) < 10000 {
		t.Errorf("Dormand-Prince took only %d steps", len(d.T)-1)
	}
	t.Logf("steps: Radau %d, BDF2 %d, Dormand-Prince %d", r.Steps, b.Steps, len(d.T)-1)
}
