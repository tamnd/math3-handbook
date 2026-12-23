package oscillatory

import (
	"fmt"
	"math"
	"math/cmplx"
	"testing"
)

// fresnel returns the integral of exp(i*t*t) over [0, u] for u >= 0: by the
// power series for u <= 4.5 and by the expansion at infinity for larger u.
func fresnel(u float64) complex128 {
	if u <= 4.5 {
		sum, term := complex(0, 0), complex(u, 0)
		for k := 0; k < 120; k++ {
			sum += term / complex(float64(2*k+1), 0)
			term *= complex(0, u*u/float64(k+1))
		}
		return sum
	}
	// The integral over [u, infinity) is exp(i*u*u)/(-2i*u) * sum of c_k,
	// c_0 = 1 and c_(k+1) = c_k*(2k+1)/(2i*u*u).
	sum, term := complex(0, 0), complex(1, 0)
	for k := 0; k < 20; k++ {
		sum += term
		term *= complex(float64(2*k+1), 0) / complex(0, 2*u*u)
	}
	tail := cmplx.Exp(complex(0, u*u)) / complex(0, -2*u) * sum
	return cmplx.Rect(math.Sqrt(math.Pi)/2, math.Pi/4) - tail
}

func one(float64) complex128   { return 1 }
func square(x float64) float64 { return x * x }
func twice(x float64) float64  { return 2 * x }

// fresnelInt returns the integral of exp(i*l*x*x) over [0, 1].
func fresnelInt(l float64) complex128 {
	return fresnel(math.Sqrt(l)) / complex(math.Sqrt(l), 0)
}

func TestFresnelBranches(t *testing.T) {
	// Both formulas satisfy F(b) - F(a) = integral over [a, b].
	n := 20000
	h := 1.0 / float64(n)
	var s complex128
	for k := 0; k < n; k++ {
		x := 4 + (float64(k)+0.5)*h
		for _, d := range []float64{-math.Sqrt(0.6), 0, math.Sqrt(0.6)} {
			w := 5.0 / 9
			if d == 0 {
				w = 8.0 / 9
			}
			y := x + d*h/2
			s += complex(w*h/2, 0) * wave(y*y)
		}
	}
	if d := cmplx.Abs(fresnel(5) - fresnel(4) - s); d > 1e-10 {
		t.Fatalf("branches differ by %g", d)
	}
}

func TestFilon(t *testing.T) {
	for _, l := range []float64{1, 10, 100, 1000, 1e4, 1e5} {
		got := Filon(one, square, twice, 0, 1, l, 40000)
		d := cmplx.Abs(got - fresnelInt(l))
		t.Logf("lambda = %g: error %.2g", l, d)
		if d > 1e-9 {
			t.Errorf("lambda = %g: error %g", l, d)
		}
	}
	for _, m := range []int{1000, 2000, 4000, 8000} {
		d := cmplx.Abs(Filon(one, square, twice, 0, 1, 1e5, m) - fresnelInt(1e5))
		t.Logf("lambda = 1e5, %d parts: error %.2g", m, d)
		if m == 8000 && d > 1e-9 {
			t.Errorf("%d parts: error %g", m, d)
		}
	}
	// A smooth amplitude and a linear phase: exp(x)*exp(i*l*x) on [0, 1].
	exp := func(x float64) complex128 { return complex(math.Exp(x), 0) }
	id := func(x float64) float64 { return x }
	un := func(float64) float64 { return 1 }
	for _, l := range []float64{3, 1e3, 1e6} {
		z := complex(1, l)
		want := (cmplx.Exp(z) - 1) / z
		if d := cmplx.Abs(Filon(exp, id, un, 0, 1, l, 200) - want); d > 1e-9 {
			t.Errorf("linear, lambda = %g: error %g", l, d)
		}
	}
}

func TestMoments(t *testing.T) {
	a0, a1, a2 := moments(1 - 1e-13)
	b0, b1, b2 := moments(1)
	if cmplx.Abs(a0-b0)+cmplx.Abs(a1-b1)+cmplx.Abs(a2-b2) > 1e-11 {
		t.Fatal("the two branches do not agree")
	}
}

func check(t *testing.T, name string, x float64, format, want string) {
	t.Helper()
	if got := fmt.Sprintf(format, x); got != want {
		t.Errorf("%s = %s, want %s", name, got, want)
	}
}

// ex:hos-constant and ex:hos-size.
func TestConstant(t *testing.T) {
	best, at := 0.0, 0.0
	for u := 0.5; u < 6; u += 1e-4 {
		if v := 2 * cmplx.Abs(fresnel(u)); v > best {
			best, at = v, u*u
		}
	}
	check(t, "largest value", best, "%.3f", "2.379")
	check(t, "place", at, "%.2f", "2.30")
	check(t, "limit", math.Sqrt(math.Pi), "%.3f", "1.772")
	check(t, "bound of the lemma", 8/math.Sqrt2, "%.3f", "5.657")
	check(t, "main term", math.Sqrt(math.Pi/100), "%.4f", "0.1772")
	check(t, "linear phase", 2*math.Abs(math.Sin(100))/100, "%.4f", "0.0101")
	check(t, "bound for Ai", 18/(2*math.Pi)*math.Pow(2, -1.0/3), "%.3f", "2.274")
	// exr:hos-best-constant: the largest distance of two points of the curve.
	pts := []complex128{}
	for i := -1200; i <= 1200; i++ {
		u := float64(i) / 200
		f := fresnel(math.Abs(u))
		if u < 0 {
			f = -f
		}
		pts = append(pts, f)
	}
	far := 0.0
	for i := range pts {
		for j := 0; j < i; j++ {
			far = math.Max(far, cmplx.Abs(pts[i]-pts[j]))
		}
	}
	t.Logf("diameter %.5f, twice the largest modulus %.5f, constant %.4f", far, best, math.Sqrt2*best)
	if far > best+1e-9 || far < best-1e-4 {
		t.Errorf("the diameter is %g", far)
	}
	check(t, "best constant", math.Sqrt2*best, "%.3f", "3.364")
}

func TestAiryBessel(t *testing.T) {
	for _, c := range []struct{ got, want float64 }{
		{Airy(0), 0.355028053887817239},
		{Airy(1), 0.135292416312881416},
		{Airy(-2), 0.227407428201685576},
		{Airy(-5), 0.350761009024114320},
		{BesselJ0(1), 0.765197686557966552},
		{BesselJ0(10), -0.245935764451348335},
		{BesselJ0(100), 0.0199858503042231224},
	} {
		if math.Abs(c.got-c.want) > 1e-10 {
			t.Errorf("got %.15f, want %.15f", c.got, c.want)
		}
	}
	mainA := func(r float64) float64 {
		return math.Cos(2.0/3*math.Pow(r, 1.5)-math.Pi/4) / (math.Sqrt(math.Pi) * math.Pow(r, 0.25))
	}
	mainJ := func(r float64) float64 { return math.Sqrt(2/(math.Pi*r)) * math.Cos(r-math.Pi/4) }
	check(t, "Ai(-5)", Airy(-5), "%.5f", "0.35076")
	check(t, "main term", mainA(5), "%.5f", "0.34968")
	check(t, "Ai(-2)", Airy(-2), "%.5f", "0.22741")
	check(t, "main term", mainA(2), "%.5f", "0.21510")
	check(t, "J_0(10)", BesselJ0(10), "%.5f", "-0.24594")
	check(t, "main term", mainJ(10), "%.5f", "-0.24676")
	check(t, "J_0(100)", BesselJ0(100), "%.6f", "0.019986")
	check(t, "main term", mainJ(100), "%.6f", "0.020083")
}

func TestCountDisc(t *testing.T) {
	want := map[int64]int64{0: 1, 1: 5, 2: 13, 10: 317, 100: 31417, 1000: 3141549, 10000: 314159053}
	for r, n := range want {
		if got := CountDisc(r); got != n {
			t.Errorf("CountDisc(%d) = %d, want %d", r, got, n)
		}
	}
	e := func(r int64) float64 { return float64(CountDisc(r)) - math.Pi*float64(r*r) }
	check(t, "error 10", e(10), "%.2f", "2.84")
	check(t, "error 100", e(100), "%.2f", "1.07")
	check(t, "error 1000", e(1000), "%.2f", "-43.65")
	check(t, "error 10000", e(10000), "%.2f", "-212.36")
	worst, at := 0.0, int64(0)
	for r := int64(1); r <= 1000; r++ {
		if q := math.Abs(e(r)) / math.Pow(float64(r), 2.0/3); q > worst {
			worst, at = q, r
		}
	}
	t.Logf("largest |error|/R^(2/3) for R <= 1000: %.3f at R = %d", worst, at)
	brute := int64(0)
	for x := -37; x <= 37; x++ {
		for y := -37; y <= 37; y++ {
			if x*x+y*y <= 37*37 {
				brute++
			}
		}
	}
	if CountDisc(37) != brute {
		t.Error("CountDisc(37) is wrong")
	}
}
