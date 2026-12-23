package stone

import (
	"math"
	"math/cmplx"
	"testing"
)

func TestFFTAgainstSum(t *testing.T) {
	n := 16
	x := make([]complex128, n)
	for j := range x {
		x[j] = complex(math.Sin(float64(j*j)), math.Cos(float64(3*j)))
	}
	y := append([]complex128(nil), x...)
	if err := FFT(y, false); err != nil {
		t.Fatal(err)
	}
	for k := 0; k < n; k++ {
		var s complex128
		for j := 0; j < n; j++ {
			s += x[j] * cmplx.Exp(complex(0, -2*math.Pi*float64(j*k)/float64(n)))
		}
		if cmplx.Abs(s-y[k]) > 1e-12 {
			t.Fatalf("k = %d: %v, want %v", k, y[k], s)
		}
	}
}

func TestSize(t *testing.T) {
	if err := FFT(make([]complex128, 12), false); err != ErrSize {
		t.Fatalf("length 12: err = %v", err)
	}
	if _, err := Evolve(make([]complex128, 8), make([]float64, 4), 1, 1, 1, Lie); err != ErrSize {
		t.Fatalf("lengths 8 and 4: err = %v", err)
	}
}

// With V = 0 both steps are the exact multiplier, and on a box of length 160
// with 2048 points the packet agrees with the exact formula on the line.
func TestFreeGaussian(t *testing.T) {
	n, l, tt := 2048, 160.0, 1.0
	x := Points(n, l)
	u := make([]complex128, n)
	for j, xj := range x {
		u[j] = complex(math.Exp(-math.Pi*xj*xj), 0)
	}
	v := make([]float64, n)
	for _, s := range []Splitting{Lie, Strang} {
		w, err := Evolve(u, v, l, tt, 10, s)
		if err != nil {
			t.Fatal(err)
		}
		worst := 0.0
		for j, xj := range x {
			worst = math.Max(worst, cmplx.Abs(w[j]-FreeGaussian(xj, tt)))
		}
		if worst > 1e-9 {
			t.Fatalf("splitting %d: max error %g", s, worst)
		}
	}
}

// A packet in a smooth potential, for the order of the two steps.
func packet() ([]complex128, []float64, float64) {
	n, l := 512, 40.0
	x := Points(n, l)
	u := make([]complex128, n)
	v := make([]float64, n)
	for j, xj := range x {
		u[j] = cmplx.Exp(complex(-xj*xj, 2*xj))
		v[j] = 5 * math.Exp(-(xj-1)*(xj-1))
	}
	return u, v, l
}

func distance(a, b []complex128, l float64) float64 {
	d := make([]complex128, len(a))
	for j := range a {
		d[j] = a[j] - b[j]
	}
	return Norm(d, l)
}

func TestUnitary(t *testing.T) {
	u, v, l := packet()
	for _, s := range []Splitting{Lie, Strang} {
		w, err := Evolve(u, v, l, 1, 37, s)
		if err != nil {
			t.Fatal(err)
		}
		if math.Abs(Norm(w, l)-Norm(u, l)) > 1e-12 {
			t.Fatalf("splitting %d: norm %g, want %g", s, Norm(w, l), Norm(u, l))
		}
	}
}

// Halving the step divides the Strang error by 4 and the Lie error by 2,
// within 5 percent. The reference is the Strang step with 25600 steps.
func TestOrder(t *testing.T) {
	u, v, l := packet()
	ref, err := Evolve(u, v, l, 1, 25600, Strang)
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range []struct {
		s     Splitting
		steps int
		ratio float64
	}{{Strang, 100, 4}, {Lie, 400, 2}} {
		a, _ := Evolve(u, v, l, 1, c.steps, c.s)
		b, _ := Evolve(u, v, l, 1, 2*c.steps, c.s)
		ea, eb := distance(a, ref, l), distance(b, ref, l)
		t.Logf("splitting %d: errors %.3e at %d steps, %.3e at %d steps, ratio %.4f", c.s, ea, c.steps, eb, 2*c.steps, ea/eb)
		if math.Abs(ea/eb/c.ratio-1) > 0.05 {
			t.Fatalf("splitting %d: ratio %g, want %g", c.s, ea/eb, c.ratio)
		}
	}
}

// For H = -d^2/dx^2 + 4 pi^2 x^2 the eigenvalues are 2 pi (2n + 1), so
// e^{-iH/4} u(x) = -i u(-x). The test prints the errors of exr:ston-harmonic-split.
func TestHarmonic(t *testing.T) {
	n, l, a := 256, 8.0, 1.0
	x := Points(n, l)
	u := make([]complex128, n)
	v := make([]float64, n)
	exact := make([]complex128, n)
	for j, xj := range x {
		u[j] = complex(math.Exp(-math.Pi*(xj-a)*(xj-a)), 0)
		v[j] = 4 * math.Pi * math.Pi * xj * xj
		exact[j] = complex(0, -math.Exp(-math.Pi*(xj+a)*(xj+a)))
	}
	prev := map[Splitting]float64{}
	for _, steps := range []int{50, 100, 200, 400, 800} {
		for _, s := range []Splitting{Lie, Strang} {
			w, err := Evolve(u, v, l, 0.25, steps, s)
			if err != nil {
				t.Fatal(err)
			}
			e := distance(w, exact, l) / Norm(u, l)
			r := 0.0
			if prev[s] > 0 {
				r = prev[s] / e
			}
			t.Logf("steps %4d splitting %d: relative error %.3e, ratio %.3f", steps, s, e, r)
			prev[s] = e
		}
	}
	if prev[Strang] > 1e-3 {
		t.Fatalf("Strang error %g at 800 steps", prev[Strang])
	}
	// At t = 1/8 there is no parity to help, and the Lie error is of order 1.
	ref, _ := Evolve(u, v, l, 0.125, 25600, Strang)
	for _, steps := range []int{50, 100, 200, 400} {
		for _, s := range []Splitting{Lie, Strang} {
			w, _ := Evolve(u, v, l, 0.125, steps, s)
			t.Logf("t = 1/8, steps %4d splitting %d: relative error %.3e", steps, s, distance(w, ref, l)/Norm(u, l))
		}
	}
}

func TestTimeMean(t *testing.T) {
	w := []float64{0.5, 0.5}
	lambda := []float64{2 * math.Pi, 6 * math.Pi}
	for _, T := range []float64{0.25, 0.3, 7.1} {
		got, err := TimeMean(w, lambda, T)
		if err != nil {
			t.Fatal(err)
		}
		// (1/T) int_0^T cos^2(2 pi t) dt
		want := 0.5 + math.Sin(4*math.Pi*T)/(8*math.Pi*T)
		if math.Abs(got-want) > 1e-14 {
			t.Fatalf("T = %g: %g, want %g", T, got, want)
		}
	}
}
