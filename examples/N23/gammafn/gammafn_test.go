package gammafn

import (
	"math"
	"math/cmplx"
	"testing"
)

// The reference values have 20 digits or more and come from a computation
// with 30 digits.
var refs = []struct {
	z, logGamma complex128
}{
	{0.5, 0.57236494292470008707},
	{2.4, 0.21685932244884163187},
	{complex(2, 3), complex(-2.0928517530927333496, 2.3023965434668676262)},
	{complex(1, 5), complex(-6.1303241445527488116, 3.8158985746149244778)},
	{complex(-2.5, 0.3), complex(-0.43208889261320194510, -9.0933454212897414950)},
}

func rel(a, b complex128) float64 { return cmplx.Abs(a-b) / cmplx.Abs(b) }

func TestLogGamma(t *testing.T) {
	for _, r := range refs {
		if e := cmplx.Abs(LogGamma(r.z) - r.logGamma); e > 2e-13 {
			t.Errorf("LogGamma(%v) = %v, error %.1e", r.z, LogGamma(r.z), e)
		}
	}
}

// The holomorphic logarithm and the principal logarithm differ by 2 pi i.
func TestBranch(t *testing.T) {
	z := complex(1, 5)
	d := LogGamma(z) - cmplx.Log(Gamma(z))
	if cmplx.Abs(d-complex(0, 2*math.Pi)) > 1e-12 {
		t.Errorf("difference %v, want 2 pi i", d)
	}
}

func TestGaussBounds(t *testing.T) {
	want := map[int][2]float64{10: {1.70928, 1.79270}, 100: {1.76584, 1.77465}}
	for n, w := range want {
		lo := real(GaussQuotient(0.5, n))
		hi := lo * math.Sqrt(1+1/float64(n))
		if math.Abs(lo-w[0]) > 5e-6 || math.Abs(hi-w[1]) > 5e-6 {
			t.Errorf("n = %d: %.5f %.5f", n, lo, hi)
		}
		if g := math.Sqrt(math.Pi); lo > g || hi < g {
			t.Errorf("n = %d: the bounds do not enclose Gamma(1/2)", n)
		}
	}
}

func TestDigamma(t *testing.T) {
	want := map[float64]float64{
		1:         -Euler,
		0.5:       -1.9635100260214234794,
		1.0 / 3:   -3.1320337800208063230,
		0.25:      -4.2274535333762654081,
		2.0 / 7:   -3.6855179802858153336,
		3.0 / 5:   -1.5406192138931904148,
		1 + 0.5:   2 - 1.9635100260214234794,
		1.4616321: -4.3514637e-8,
	}
	for x, w := range want {
		if g := real(Digamma(complex(x, 0))); math.Abs(g-w) > 1e-11 {
			t.Errorf("Digamma(%v) = %.15f, want %.15f", x, g, w)
		}
	}
	z := complex(0.4, 1.3)
	d := Digamma(1-z) - Digamma(z) - math.Pi/cmplx.Tan(math.Pi*z)
	if cmplx.Abs(d) > 1e-12 {
		t.Errorf("reflection fails by %v", d)
	}
}

func TestGaussDigamma(t *testing.T) {
	for q := 2; q < 12; q++ {
		for p := 1; p < q; p++ {
			a, b := GaussDigamma(p, q), real(Digamma(complex(float64(p)/float64(q), 0)))
			if math.Abs(a-b) > 1e-12 {
				t.Errorf("psi(%d/%d): %.15f and %.15f", p, q, a, b)
			}
		}
	}
	// The partial sums approach psi(2/7) with the error z/N.
	const N = 1000000
	s := real(DigammaSeries(2.0/7, N)) + 2.0/7/N
	if g := GaussDigamma(2, 7); math.Abs(g-s) > 1e-10 || math.Abs(g+3.6855180) > 5e-8 {
		t.Errorf("psi(2/7): formula %.12f, series %.12f", g, s)
	}
}

// The first point is a special case: the integrand has no power there. So the
// second point is a test of its own.
func TestRecipGamma(t *testing.T) {
	if e := cmplx.Abs(RecipGamma(0.5, 24, math.Pi, 0.25) - complex(1/math.Sqrt(math.Pi), 0)); e > 1e-11 {
		t.Errorf("1/Gamma(1/2): error %.1e", e)
	}
	want := complex(-5.4166432223137499728, -6.0332171487107934960)
	if e := cmplx.Abs(RecipGamma(complex(2, 3), 24, 5.45, 0.185) - want); e > 1e-10 {
		t.Errorf("1/Gamma(2+3i): error %.1e", e)
	}
	for n := 0; n < 4; n++ {
		if v := cmplx.Abs(RecipGamma(complex(float64(-n), 0), 40, math.Pi*40/24, 6.0/40)); v > 1e-11 {
			t.Errorf("1/Gamma(%d) = %.1e, want 0", -n, v)
		}
	}
}

func TestErfc(t *testing.T) {
	want := map[float64]float64{
		0:   1,
		0.5: 0.47950012218695346232,
		3:   2.2090496998585441373e-5,
		6:   2.1519736712498913117e-17,
		-1:  1.8427007929497148693,
	}
	want[1.7] = math.Erfc(1.7) // the library value
	for x, w := range want {
		if g := Erfc(x); math.Abs(g-w) > 1e-13*w {
			t.Errorf("Erfc(%v) = %.16e, want %.16e", x, g, w)
		}
		if x > 0 {
			if lo, hi := ErfcBounds(x); w < lo || w > hi {
				t.Errorf("erfc(%v) is outside its bounds", x)
			}
		}
	}
}

// The numbers of the table in the text, with -v.
func TestTable(t *testing.T) {
	z := complex(2, 3)
	g := cmplx.Exp(complex(-2.0928517530927333496, 2.3023965434668676262))
	last := [2]float64{1, 1}
	for _, n := range []int{8, 16, 24, 32, 40} {
		a := rel(GaussQuotient(z, n), g)
		b := rel(cmplx.Exp(LogGammaShift(z, n/2, n/2)), g)
		c := rel(1/RecipGamma(z, n, math.Pi*float64(n)/24, 6/float64(n)), g)
		t.Logf("%3d  %.1e  %.1e  %.1e", n, a, b, c)
		if n <= 32 && (b > last[0]/10 || c > last[1]/10) && n > 8 {
			t.Errorf("n = %d: the errors do not decrease fast", n)
		}
		last = [2]float64{b, c}
	}
	t.Logf("1000  %.1e", rel(GaussQuotient(z, 1000), g))
}
