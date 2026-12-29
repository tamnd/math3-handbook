package conjugate

import (
	"fmt"
	"math"
	"math/rand"
	"testing"
)

func slopes(a, b, h float64) []float64 { return Grid(a, b, h) }

// The conjugate of x^2/2 is s^2/2. On a grid with the step h the discrete conjugate is s^2/2 - min_i (x_i - s)^2/2,
// so the error is at most h^2/8.
func TestLegendreQuadratic(t *testing.T) {
	for _, h := range []float64{0.1, 0.05, 0.025} {
		x := Grid(-3, 3, h)
		s := slopes(-2, 2, 0.013)
		g, err := Legendre(x, Sample(x, func(v float64) float64 { return v * v / 2 }), s)
		if err != nil {
			t.Fatal(err)
		}
		for j, sj := range s {
			if e := sj*sj/2 - g[j]; e < -1e-12 || e > h*h/8+1e-12 {
				t.Fatalf("h=%v s=%v: error %v", h, sj, e)
			}
		}
	}
}

// The conjugate of |x| on [-R, R] is 0 for |s| <= 1 and R(|s| - 1) beyond: the indicator of [-1, 1] when R grows.
func TestLegendreAbs(t *testing.T) {
	R := 4.0
	x := Grid(-R, R, 0.5)
	s := slopes(-3, 3, 0.25)
	g, err := Legendre(x, Sample(x, math.Abs), s)
	if err != nil {
		t.Fatal(err)
	}
	for j, sj := range s {
		want := R * math.Max(math.Abs(sj)-1, 0)
		if math.Abs(g[j]-want) > 1e-12 {
			t.Fatalf("s=%v: got %v, want %v", sj, g[j], want)
		}
	}
}

// The conjugate of the Huber function is s^2/2 on [-1, 1]; the grid contains 0, so the error is at most h^2/8.
func TestLegendreHuber(t *testing.T) {
	h := 0.125
	x := Grid(-5, 5, h)
	s := slopes(-1, 1, 0.01)
	g, err := Legendre(x, Sample(x, Huber), s)
	if err != nil {
		t.Fatal(err)
	}
	for j, sj := range s {
		if e := sj*sj/2 - g[j]; e < -1e-12 || e > h*h/8+1e-12 {
			t.Fatalf("s=%v: error %v", sj, e)
		}
	}
}

func TestLegendreRejectsNonconvex(t *testing.T) {
	x := []float64{0, 1, 2}
	if _, err := Legendre(x, []float64{0, 1, 0}, []float64{0}); err != ErrNotConvex {
		t.Fatalf("got %v", err)
	}
}

// Brute force on random convex data.
func TestLegendreBrute(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for trial := 0; trial < 200; trial++ {
		n := 2 + rng.Intn(30)
		x := make([]float64, n)
		f := make([]float64, n)
		sl := -3 + rng.Float64()
		for i := 1; i < n; i++ {
			h := 0.1 + rng.Float64()
			x[i] = x[i-1] + h
			f[i] = f[i-1] + sl*h
			sl += rng.Float64()
		}
		s := slopes(-5, 30, 0.37)
		g, err := Legendre(x, f, s)
		if err != nil {
			t.Fatal(err)
		}
		for j, sj := range s {
			m := math.Inf(-1)
			for i := range x {
				m = math.Max(m, sj*x[i]-f[i])
			}
			if math.Abs(m-g[j]) > 1e-9 {
				t.Fatalf("trial %d s=%v: got %v, want %v", trial, sj, g[j], m)
			}
		}
	}
}

// |x| on [-R, R] infimal convolution x^2/2 on [-R, R] is the Huber function at the grid points with |t| <= R - 1.
func TestInfConvHuber(t *testing.T) {
	R, h := 4.0, 0.125
	abs := PL{X0: -R, F0: R, Len: []float64{R, R}, Slope: []float64{-1, 1}}
	x := Grid(-R, R, h)
	q, err := FromSamples(x, Sample(x, func(v float64) float64 { return v * v / 2 }))
	if err != nil {
		t.Fatal(err)
	}
	r := InfConv(abs, q)
	if !r.Sorted() {
		t.Fatal("slopes not sorted")
	}
	for _, v := range Grid(-R+1, R-1, h) {
		if d := math.Abs(r.Eval(v) - Huber(v)); d > 1e-12 {
			t.Fatalf("t=%v: got %v, want %v", v, r.Eval(v), Huber(v))
		}
	}
}

// On the integers the merge agrees with the brute force minimum over all pairs.
func TestInfConvBrute(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	conv := func(n int) []float64 {
		a := make([]float64, n)
		d := -5 + 3*rng.Float64()
		for i := 1; i < n; i++ {
			a[i] = a[i-1] + d
			d += rng.Float64()
		}
		return a
	}
	for trial := 0; trial < 200; trial++ {
		a, b := conv(1+rng.Intn(20)), conv(1+rng.Intn(20))
		ia := make([]float64, len(a))
		ib := make([]float64, len(b))
		for i := range ia {
			ia[i] = float64(i)
		}
		for i := range ib {
			ib[i] = float64(i)
		}
		var pa, pb PL
		var err error
		if pa, err = FromSamples(ia, a); err != nil {
			t.Fatal(err)
		}
		if pb, err = FromSamples(ib, b); err != nil {
			t.Fatal(err)
		}
		r := InfConv(pa, pb)
		for k, want := range InfConvBrute(a, b) {
			if math.Abs(r.Eval(float64(k))-want) > 1e-9 {
				t.Fatalf("trial %d k=%d: got %v, want %v", trial, k, r.Eval(float64(k)), want)
			}
		}
	}
}

// The numbers of the opening: the conjugate at y_n = 1/n is sum 1/(4 n^3) = zeta(3)/4.
func ExampleOpeningConjugate() {
	y := make([]float64, 100000)
	for i := range y {
		y[i] = 1 / float64(i+1)
	}
	s := OpeningConjugate(y)
	fmt.Printf("%.6f %.6f %.6f %.6f %.6f\n", s[0], s[1], s[2], s[9], s[len(s)-1])
	// Output: 0.250000 0.281250 0.290509 0.299383 0.300514
}

// The largest error of the discrete conjugate of x^4/4 on [-2, 2], against (3/4)|s|^(4/3), at slopes in [-1, 1].
// Halving h divides the error by about 4.
func ExampleGridError() {
	f := func(x float64) float64 { return x * x * x * x / 4 }
	fs := func(s float64) float64 { return 0.75 * math.Pow(math.Abs(s), 4.0/3) }
	s := Grid(-1, 1, 0.001)
	for _, h := range []float64{0.1, 0.05, 0.025, 0.0125} {
		fmt.Printf("%.4f %.3e\n", h, GridError(f, fs, -2, 2, h, s))
	}
	// Output:
	// 0.1000 3.375e-03
	// 0.0500 8.796e-04
	// 0.0250 2.270e-04
	// 0.0125 5.540e-05
}

// The Huber values, the distances of the worked examples, the recession quotient of log-sum-exp, and the tail of
// the function with no minimizer.
func Example_numbers() {
	fmt.Printf("huber %.4f %.4f\n", Huber(0.5), Huber(3))
	p := [2]float64{3, 4}
	fmt.Printf("halfspace %.4f ball %.4f line %.4f\n", math.Max(p[0]-1, 0),
		math.Max(math.Hypot(p[0], p[1])-1, 0), math.Abs(p[0]-p[1])/math.Sqrt2)
	for _, t := range []float64{1, 2, 5} {
		fmt.Printf("lse t=%v %.4f\n", t, (LogSumExp([]float64{t, -2 * t})-LogSumExp([]float64{0, 0}))/t)
	}
	fmt.Printf("lse0 %.4f\n", LogSumExp([]float64{0, 0}))
	fmt.Printf("tail %.6f\n", math.Ldexp(1, -10))
	fmt.Printf("entropy %.4f\n", (1+math.Exp(-1))/2)
	fmt.Printf("log2 %.4f\n", math.Log(2))
	// Output:
	// huber 0.1250 2.5000
	// halfspace 2.0000 ball 4.0000 line 0.7071
	// lse t=1 0.3554
	// lse t=2 0.6547
	// lse t=5 0.8614
	// lse0 0.6931
	// tail 0.000977
	// entropy 0.6839
	// log2 0.6931
}
