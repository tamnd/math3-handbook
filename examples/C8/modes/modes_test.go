package modes

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g within %g", what, got, want, tol)
	}
}

// solve runs Modes and checks u s = lambda t s and s[j].t s[k] = delta.
func solve(t *testing.T, a, b Matrix) ([]float64, Matrix) {
	t.Helper()
	l, s, err := Modes(a, b)
	if err != nil {
		t.Fatal(err)
	}
	dot := func(m Matrix, x, y []float64) (r float64) {
		for i := range x {
			for j := range y {
				r += x[i] * m[i][j] * y[j]
			}
		}
		return r
	}
	for j := range s {
		for k := range s {
			want := 0.0
			if j == k {
				want = 1
			}
			near(t, "T product", dot(a, s[j], s[k]), want, 1e-12)
			near(t, "U product", dot(b, s[j], s[k]), want*l[k], 1e-12)
		}
	}
	return l, s
}

func TestDoublePendulum(t *testing.T) {
	l, s := solve(t, Matrix{{2, 1}, {1, 1}}, Matrix{{2, 0}, {0, 1}})
	near(t, "slow", math.Sqrt(l[0]), 0.765367, 5e-7)
	near(t, "fast", math.Sqrt(l[1]), 1.847759, 5e-7)
	near(t, "slow squared", l[0], 2-math.Sqrt2, 1e-14)
	near(t, "fast squared", l[1], 2+math.Sqrt2, 1e-14)
	near(t, "slow shape", s[0][1]/s[0][0], math.Sqrt2, 1e-13)
	near(t, "fast shape", s[1][1]/s[1][0], -math.Sqrt2, 1e-13)
}

func TestMolecule(t *testing.T) {
	l, s := solve(t, Matrix{{1, 0, 0}, {0, 0.75, 0}, {0, 0, 1}}, Matrix{{1, -1, 0}, {-1, 2, -1}, {0, -1, 1}})
	near(t, "zero mode", l[0], 0, 1e-14)
	near(t, "symmetric mode", math.Sqrt(l[1]), 1, 1e-14)
	near(t, "ratio", math.Sqrt(l[2]/l[1]), 1.914854, 5e-7)
	near(t, "zero mode moves all masses alike", s[0][1]/s[0][0], 1, 1e-13)
	near(t, "the carbon atom", s[2][1]/s[2][0], -8.0/3, 1e-13)
	l, _ = solve(t, Matrix{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, Matrix{{1, -1, 0}, {-1, 2, -1}, {0, -1, 1}})
	for k, want := range []float64{0, 1, 3} {
		near(t, "free chain of three", l[k], want, 1e-14)
	}
}

func TestChain(t *testing.T) {
	for _, n := range []int{2, 4, 5, 20} {
		l, _ := solve(t, func() Matrix { a, _ := Chain(n); return a }(), func() Matrix { _, b := Chain(n); return b }())
		for j := range l {
			near(t, "chain", math.Sqrt(l[j]), 2*math.Sin(float64(j+1)*math.Pi/float64(2*n+2)), 1e-12)
		}
	}
	a, b := Chain(5)
	l, _ := solve(t, a, b)
	for k, want := range []float64{0.517638, 1, 1.414214, 1.732051, 1.931852} {
		near(t, "chain of five", math.Sqrt(l[k]), want, 5e-7)
	}
	a4, b4 := Chain(4)
	l, _ = solve(t, a4, b4)
	for k, want := range []float64{0.618034, 1.175571, 1.618034, 1.902113} {
		near(t, "chain of four", math.Sqrt(l[k]), want, 5e-7)
	}
	a2, b2 := Chain(2)
	l, _ = solve(t, a2, b2)
	near(t, "two masses, slow", math.Sqrt(l[0]), 1, 1e-14)
	near(t, "two masses, fast", math.Sqrt(l[1]), 1.732051, 5e-7)
	r := Quotient(a, b, []float64{5, 8, 9, 8, 5})
	near(t, "quotient", r, 70.0/259, 1e-15)
	near(t, "estimate", math.Sqrt(r), 0.519875, 5e-7)
	if e := math.Sqrt(r)/0.5176380902 - 1; e > 0.005 || e < 0 {
		t.Errorf("error of the estimate %g", e)
	}
}

func TestBeats(t *testing.T) {
	l, _ := solve(t, Matrix{{1, 0}, {0, 1}}, Matrix{{1.1, -0.1}, {-0.1, 1.1}})
	n1, n2 := math.Sqrt(l[0]), math.Sqrt(l[1])
	near(t, "slow", n1, 1, 1e-14)
	near(t, "fast", n2, 1.095445, 5e-7)
	near(t, "beat period", 2*math.Pi/(n2-n1), 65.83, 0.005)
	near(t, "time to the second pendulum", math.Pi/(n2-n1), 32.92, 0.005)
	near(t, "fast period", 4*math.Pi/(n1+n2), 6.00, 0.005)
}

func TestNotPositive(t *testing.T) {
	if _, _, err := Modes(Matrix{{1, 1}, {1, 1}}, Matrix{{1, 0}, {0, 1}}); err == nil {
		t.Error("a singular kinetic energy must fail")
	}
	// a negative value: the inverted pendulum
	l, _ := solve(t, Matrix{{1}}, Matrix{{-1}})
	near(t, "inverted pendulum", l[0], -1, 0)
}

func TestAmplitude(t *testing.T) {
	near(t, "at resonance", Amplitude(1, 0.1, 1), 10, 1e-12)
	near(t, "below", Amplitude(1, 0.1, 0.9), 4.76, 0.005)
	near(t, "above", Amplitude(1, 0.1, 1.1), 4.22, 0.005)
	near(t, "far", Amplitude(1, 0.1, 2), 0.333, 0.0005)
	peak := math.Sqrt(1 - 0.1*0.1/2)
	near(t, "place of the peak", peak, 0.997497, 5e-7)
	near(t, "peak", Amplitude(1, 0.1, peak), 10.0125, 5e-5)
}

func TestMathieu(t *testing.T) {
	for _, a := range []float64{0.1, 0.25, 0.7, 1, 2.25} {
		tr, det := Mathieu(a, 0, 2000)
		near(t, "b = 0", tr, 2*math.Cos(2*math.Pi*math.Sqrt(a)), 1e-9)
		near(t, "determinant", det, 1, 1e-10)
	}
	tr, det := Mathieu(0.25, 0.05, 2000)
	near(t, "swing", tr, -2.02467, 5e-6)
	near(t, "determinant", det, 1, 1e-12)
	rho := (-tr + math.Sqrt(tr*tr-4)) / 2
	near(t, "factor", rho, 1.17, 0.005)
	if p := math.Log(10) / math.Log(rho); p < 14 || p > 15 {
		t.Errorf("tenfold after %g periods", p)
	}
	tr, _ = Mathieu(0.3, 0.05, 2000)
	near(t, "off the tongue", tr, -1.932, 0.0005)
}

func TestInverted(t *testing.T) {
	table := []float64{2.206, 2.167, 2.134, 2.105, 2.080, 2.058, 2.038, 2.021, 2.005, 1.991, 1.979,
		1.967, 1.957, 1.948, 1.939, 1.931, 1.924, 1.918, 1.912, 1.906, 1.901}
	first := 0.0
	for i, want := range table {
		w := 10 + float64(i)/2
		tr := Inverted(0.1, w, 2000)
		near(t, "trace", tr, want, 0.0005)
		near(t, "step", tr, Inverted(0.1, w, 1000), 1e-9)
		if first == 0 && math.Abs(tr) < 2 {
			first = w
		}
	}
	near(t, "first stable rate", first, 14.5, 0)
	near(t, "threshold", math.Sqrt2/0.1, 14.142, 0.0005)
	near(t, "expansion at 10", 2-4*math.Pi*math.Pi*(0.005-0.01), 2.197, 0.0005)
	near(t, "expansion at 20", 2-4*math.Pi*math.Pi*(0.005-0.0025), 1.901, 0.0005)
	near(t, "crossing", Crossing(0.1), 14.173, 0.0005)
	near(t, "crossing, smaller motion", Crossing(0.05), 28.300, 0.0005)
	near(t, "threshold, smaller motion", math.Sqrt2/0.05, 28.284, 0.0005)
	near(t, "crossing, larger motion", Crossing(0.2), 7.132, 0.0005)
	near(t, "threshold, larger motion", math.Sqrt2/0.2, 7.071, 0.0005)
	near(t, "factor at 10", func() float64 { x := Inverted(0.1, 10, 2000); return (x + math.Sqrt(x*x-4)) / 2 }(), 1.568, 0.0005)
}

func TestRayleighString(t *testing.T) {
	// the squared frequency for the shape 1 - (2x/l)^n, over T1/(rho l^2)
	p2 := func(n float64) float64 { return 2 * (n + 1) * (2*n + 1) / (2*n - 1) }
	best := (math.Sqrt(6) + 1) / 2
	near(t, "n = 1", p2(1), 12, 1e-12)
	near(t, "n = 2", p2(2), 10, 1e-12)
	near(t, "best n", best, 1.72474, 5e-6)
	near(t, "best value", p2(best), 9.8990, 5e-5)
	near(t, "true value", math.Pi*math.Pi, 9.8696, 5e-5)
	near(t, "minimum left", math.Min(p2(best-0.01), p2(best+0.01)), p2(best), 1e-3)
	near(t, "period, n = 2", math.Pi/math.Sqrt(10), 0.9935, 5e-5)
	near(t, "period, best n", math.Pi/math.Sqrt(p2(best)), 0.9985, 5e-5)
	near(t, "period, n = 1", math.Pi/math.Sqrt(12), 0.907, 5e-4)
}

func TestKapitzaNumbers(t *testing.T) {
	// a rod of 20 cm with the amplitude 3 mm, as a mathematical pendulum
	w := math.Sqrt(2*9.81*0.2) / 0.003
	near(t, "rate", w, 660, 1)
	near(t, "turns per minute", w*60/(2*math.Pi), 6305, 5)
}

func TestAnswers(t *testing.T) {
	a, b := DoublePendulum()
	l, _ := solve(t, a, b)
	near(t, "period in seconds", 2*math.Pi/math.Sqrt(l[0]*9.81), 2.62, 0.005)
	r := Quotient(a, b, []float64{1, 1})
	near(t, "trial shape (1, 1)", r, 0.6, 1e-15)
	near(t, "bound", math.Sqrt(r), 0.774597, 5e-7)

	// one rod up: one oscillation and one growing solution
	l, s := solve(t, Matrix{{2, -1}, {-1, 1}}, Matrix{{2, 0}, {0, -1}})
	near(t, "growing", l[0], -math.Sqrt2, 1e-14)
	near(t, "oscillating", l[1], math.Sqrt2, 1e-14)
	near(t, "growing shape", s[0][1]/s[0][0], 2+math.Sqrt2, 1e-13)
	near(t, "oscillating shape", s[1][1]/s[1][0], 2-math.Sqrt2, 1e-13)

	near(t, "beat period, weak spring", 2*math.Pi/0.1, 62.83, 0.005)
	near(t, "best string factor", 5+2*math.Sqrt(6), 9.8990, 5e-5)
	near(t, "error of it in percent", 100*((5+2*math.Sqrt(6))/(math.Pi*math.Pi)-1), 0.3, 0.05)
	expansion := func(w float64) float64 { return 2 - 4*math.Pi*math.Pi*(0.005-1/(w*w)) }
	near(t, "expansion at 14", expansion(14), 2.004, 0.0005)
	near(t, "expansion at 14.5", expansion(14.5), 1.990, 0.0005)
	near(t, "its error at 10", Inverted(0.1, 10, 2000)-expansion(10), 0.008, 0.0005)

	// the molecule with the first atom held keeps none of its roots
	l, _ = solve(t, Matrix{{0.75, 0}, {0, 1}}, Matrix{{2, -1}, {-1, 1}})
	for _, x := range l {
		for _, old := range []float64{0, 1, 11.0 / 3} {
			if math.Abs(x-old) < 0.1 {
				t.Errorf("root %g stays", x)
			}
		}
	}
}
