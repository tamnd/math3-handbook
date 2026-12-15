package elementary

import (
	"math"
	"testing"
)

// ulps returns |got - want| in units of the spacing of float64 numbers at want.
func ulps(got, want float64) float64 {
	spacing := math.Nextafter(math.Abs(want), math.Inf(1)) - math.Abs(want)
	return math.Abs(got-want) / spacing
}

func TestExpSeriesTerms(t *testing.T) {
	_, n := ExpSeries(math.Ln2 / 2)
	if n > 16 {
		t.Errorf("ExpSeries(ln2/2) used %d terms, want at most 16", n)
	}
}

func TestExp(t *testing.T) {
	worst := 0.0
	for i := 0; i <= 140000; i++ {
		x := -700 + float64(i)*0.01
		if u := ulps(Exp(x), math.Exp(x)); u > worst {
			worst = u
		}
	}
	if worst > 2 {
		t.Errorf("Exp: largest error %.1f ulps on [-700, 700]", worst)
	}
	t.Logf("Exp: largest error %.0f ulps on [-700, 700]", worst)
}

func TestSin(t *testing.T) {
	worst := 0.0
	for i := 0; i <= 200000; i++ {
		x := -1000 + float64(i)*0.01
		if i%2 == 1 {
			x *= 100 // and points spread over [-10^5, 10^5]
		}
		want := math.Sin(x)
		if math.Abs(want) < 1e-3 {
			continue
		}
		if u := ulps(Sin(x), want); u > worst {
			worst = u
		}
	}
	if worst > 2 {
		t.Errorf("Sin: largest error %.1f ulps on [-10^5, 10^5]", worst)
	}
	t.Logf("Sin: largest error %.0f ulps on [-10^5, 10^5]", worst)
}

func TestLog(t *testing.T) {
	worst := 0.0
	for i := -300000; i <= 300000; i++ {
		x := math.Exp(float64(i) * 0.002) // from e^-600 to e^600
		want := math.Log(x)
		if math.Abs(want) < 1e-3 {
			continue
		}
		if u := ulps(Log(x), want); u > worst {
			worst = u
		}
	}
	if worst > 2 {
		t.Errorf("Log: largest error %.1f ulps on [e^-600, e^600]", worst)
	}
	t.Logf("Log: largest error %.0f ulps on [e^-600, e^600]", worst)
}

func TestNaiveExpNegative(t *testing.T) {
	// The series for exp(-20) summed directly loses its digits to cancellation.
	s, term := 1.0, 1.0
	for n := 1; n < 120; n++ {
		term *= -20 / float64(n)
		s += term
	}
	if math.Abs(s-math.Exp(-20)) < 1e-9 {
		t.Errorf("naive sum %g is close to exp(-20); the cancellation example no longer holds", s)
	}
}

func TestTable(t *testing.T) {
	for _, x := range []float64{-20, -1, 0.5, 1, 10, 100} {
		k := math.Round(x / math.Ln2)
		r := (x - k*ln2Hi) - k*ln2Lo
		_, n := ExpSeries(r)
		t.Logf("exp  x=%6g k=%4g r=%+.6f terms=%2d Exp=%.17g math.Exp=%.17g ulps=%.0f", x, k, r, n, Exp(x), math.Exp(x), ulps(Exp(x), math.Exp(x)))
	}
	for _, x := range []float64{1, 2, 10, 100, 1000} {
		k := math.Round(x / (math.Pi / 2))
		t.Logf("sin  x=%6g k=%4g k mod 4=%d Sin=%.17g math.Sin=%.17g ulps=%.0f", x, k, int(math.Mod(k, 4)+4)%4, Sin(x), math.Sin(x), ulps(Sin(x), math.Sin(x)))
	}
	for _, x := range []float64{0.5, 2, 3, 10, 1e10} {
		t.Logf("log  x=%6g Log=%.17g math.Log=%.17g ulps=%.0f", x, Log(x), math.Log(x), ulps(Log(x), math.Log(x)))
	}
	s, term := 1.0, 1.0
	for n := 1; n < 120; n++ {
		term *= -20 / float64(n)
		s += term
	}
	t.Logf("naive series for exp(-20): %.6g, Exp(-20) = %.6g", s, Exp(-20))
}
