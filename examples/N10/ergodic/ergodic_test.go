package ergodic

import (
	"math"
	"math/big"
	"testing"
)

var golden = (math.Sqrt(5) - 1) / 2

func cos2pi(x float64) float64 { return math.Cos(2 * math.Pi * x) }

// TestRotationAverage checks the bound |A_n| <= 1/(n |sin(pi alpha)|) for
// the averages of cos 2 pi x along an orbit of the golden rotation.
func TestRotationAverage(t *testing.T) {
	rot := func(x float64) float64 { return Frac(x + golden) }
	ns := []int{10, 100, 1000, 10000, 100000}
	a := Average(rot, cos2pi, 0, ns)
	for i, n := range ns {
		if b := 1 / (float64(n) * math.Sin(math.Pi*golden)); math.Abs(a[i]) > b {
			t.Errorf("n = %d: average %v above the bound %v", n, a[i], b)
		}
	}
}

// TestLogisticAverage checks that the average of cos 2 pi x along an orbit of
// the logistic map at mu = 4 is near -J0(pi) = 0.30424, the integral of
// cos 2 pi x against the density 1/(pi sqrt(x(1-x))).
func TestLogisticAverage(t *testing.T) {
	want := -math.J0(math.Pi)
	a := Average(Logistic, cos2pi, 0.3, []int{1000000})
	if math.Abs(a[0]-want) > 0.005 {
		t.Errorf("average %v, want %v", a[0], want)
	}
}

// TestTwoIntegrals checks that the averages of x along orbits of
// x -> 3x^2 - 2x^3 tend to 0 below 1/2 and to 1 above it.
func TestTwoIntegrals(t *testing.T) {
	id := func(x float64) float64 { return x }
	lo := Average(Smooth, id, 0.45, []int{10000})[0]
	hi := Average(Smooth, id, 0.55, []int{10000})[0]
	if lo > 0.01 || hi < 0.99 {
		t.Errorf("averages %v and %v", lo, hi)
	}
}

// TestCompensated adds 0.1 ten million times. The compensated sum is
// within 1e-9 of 10^6; a plain sum misses by more than 1e-6.
func TestCompensated(t *testing.T) {
	n := 10000000
	tenth := func(float64) float64 { return 0.1 }
	id := func(x float64) float64 { return x }
	a := Average(id, tenth, 0, []int{n})[0] * float64(n)
	plain := 0.0
	for k := 0; k < n; k++ {
		plain += 0.1
	}
	if math.Abs(a-1e6) > 1e-9 || math.Abs(plain-1e6) < 1e-6 {
		t.Errorf("compensated %v, plain %v", a, plain)
	}
}

// brute is the star discrepancy from its definition, with t at each point
// and just above it.
func brute(xs []float64) float64 {
	n := float64(len(xs))
	d := 0.0
	for _, t := range xs {
		below, atOrBelow := 0, 0
		for _, x := range xs {
			if x < t {
				below++
			}
			if x <= t {
				atOrBelow++
			}
		}
		d = math.Max(d, math.Max(math.Abs(float64(below)/n-t), math.Abs(float64(atOrBelow)/n-t)))
	}
	return math.Max(d, 0)
}

// TestDiscrepancy compares the sorting formula with the definition, checks
// the value 1/(2N) of the midpoints (2i-1)/(2N), and checks the golden
// rotation against the three gap theorem: at most three gap lengths, the
// largest the sum of the other two when there are three, and D* at least
// half the largest gap.
func TestDiscrepancy(t *testing.T) {
	for _, n := range []int{1, 2, 7, 50, 300} {
		xs := Rotation(math.Sqrt2, 0.1, n)
		if a, b := Discrepancy(xs), brute(xs); math.Abs(a-b) > 1e-12 {
			t.Errorf("N = %d: sorting %v, definition %v", n, a, b)
		}
		mid := make([]float64, n)
		for i := range mid {
			mid[i] = (2*float64(i) + 1) / (2 * float64(n))
		}
		if d := Discrepancy(mid); math.Abs(d-1/(2*float64(n))) > 1e-12 {
			t.Errorf("midpoints N = %d: %v", n, d)
		}
	}
	for n := 2; n <= 3000; n++ {
		xs := Rotation(golden, 0, n)
		g := DistinctLengths(Gaps(xs), 1e-9)
		if len(g) > 3 || (len(g) == 3 && math.Abs(g[2]-g[0]-g[1]) > 1e-9) {
			t.Fatalf("N = %d: gaps %v", n, g)
		}
		if d := Discrepancy(xs); d < g[len(g)-1]/2-1e-12 {
			t.Fatalf("N = %d: D* = %v below half the largest gap %v", n, d, g[len(g)-1])
		}
	}
}

// TestBenford checks the exact counts against math/big for N = 2000, and the
// counts from log10 2 against the exact ones for N = 100000.
func TestBenford(t *testing.T) {
	var c [10]int
	p := big.NewInt(1)
	for n := 1; n <= 2000; n++ {
		p.Lsh(p, 1)
		c[p.String()[0]-'0']++
	}
	if LeadingDigits(2000) != c {
		t.Errorf("limbs %v, math/big %v", LeadingDigits(2000), c)
	}
	if a, b := LeadingDigits(100000), LeadingDigitsLog(100000); a != b {
		t.Errorf("exact %v, log %v", a, b)
	}
}

// TestReport logs the numbers that the chapter quotes. Run it with -v.
func TestReport(t *testing.T) {
	rot := func(x float64) float64 { return Frac(x + golden) }
	ns := []int{10, 100, 1000, 10000, 100000, 1000000}
	t.Logf("rotation cos: %v", Average(rot, cos2pi, 0, ns))
	t.Logf("logistic cos from 0.3: %v (want %v)", Average(Logistic, cos2pi, 0.3, ns), -math.J0(math.Pi))
	id := func(x float64) float64 { return x }
	t.Logf("logistic x from 0.3: %v", Average(Logistic, id, 0.3, ns))
	t.Logf("smooth x from 0.45, 0.55: %v %v", Average(Smooth, id, 0.45, []int{10, 100}), Average(Smooth, id, 0.55, []int{10, 100}))
	for _, n := range []int{10, 100, 1000, 10000, 100000} {
		xs := Rotation(golden, 0, n)
		d := Discrepancy(xs)
		g := DistinctLengths(Gaps(xs), 1e-9)
		t.Logf("golden N = %d: D* = %.6g, N D* = %.4f, N D*/log N = %.4f, gaps %v", n, d, float64(n)*d, float64(n)*d/math.Log(float64(n)), g)
	}
	for _, n := range []int{10, 100, 1000, 10000, 100000} {
		xs := Rotation(math.Sqrt2, 0, n)
		t.Logf("sqrt2 N = %d: D* = %.6g", n, Discrepancy(xs))
	}
	seven := make([]float64, 70)
	for i := range seven {
		seven[i] = Frac(float64(i+1) / 7)
	}
	t.Logf("n/7, n = 1..70: D* = %v", Discrepancy(seven))
	for _, n := range []int{100, 1000, 10000, 100000} {
		c := LeadingDigits(n)
		t.Logf("benford N = %d: %v", n, c)
	}
	for d := 1; d <= 9; d++ {
		t.Logf("log10(1+1/%d) = %.5f", d, math.Log10(1+1/float64(d)))
	}
	// closest approach of frac(n log10 2) to the boundaries log10 d, n <= 1e5
	l := math.Log10(2)
	best := 1.0
	for n := 4; n <= 100000; n++ {
		f := Frac(float64(n) * l)
		for d := 1; d <= 10; d++ {
			best = math.Min(best, math.Abs(f-math.Log10(float64(d))))
		}
	}
	t.Logf("closest frac(n log10 2) to a log10 d, 4 <= n <= 1e5: %.3g", best)
	t.Logf("J0(pi) = %.6f", math.J0(math.Pi))
	t.Logf("golden: 1/sin(pi alpha) = %.4f", 1/math.Sin(math.Pi*golden))
	// the average of the constant 0.1 over 1e7 steps, plain and compensated
	cst := func(float64) float64 { return 0.1 }
	plain := 0.0
	for k := 0; k < 10000000; k++ {
		plain += 0.1
	}
	t.Logf("sum of 1e7 copies of 0.1: plain error %.3g, compensated error %.3g", plain-1e6, 1e7*Average(id, cst, 0, []int{10000000})[0]-1e6)
}
