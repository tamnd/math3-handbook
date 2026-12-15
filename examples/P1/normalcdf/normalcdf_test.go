package normalcdf

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestPhiErfValues(t *testing.T) {
	cases := []struct{ x, want float64 }{
		{0, 0.5}, {1, 0.8413447460685429}, {1.96, 0.9750021048517795}, {-1, 0.15865525393145707},
	}
	for _, c := range cases {
		if got := PhiErf(c.x); math.Abs(got-c.want) > 1e-15 {
			t.Errorf("PhiErf(%g) = %.16f, want %.16f", c.x, got, c.want)
		}
	}
}

func TestSimpsonExactForCubics(t *testing.T) {
	f := func(x float64) float64 { return x*x*x - 2*x + 1 }
	if got := Simpson(f, 0, 2, 2); math.Abs(got-2) > 1e-14 {
		t.Errorf("Simpson of a cubic = %g, want 2", got)
	}
}

func TestBound(t *testing.T) {
	for _, x := range []float64{-3, -1, 0.5, 1, 2, 3, 4} {
		for n := 2; n <= 256; n *= 2 {
			err := math.Abs(Phi(x, n) - PhiErf(x))
			if err > Bound(x, n)+1e-15 {
				t.Errorf("x %g, n %d: the error %.3g is above the bound %.3g", x, n, err, Bound(x, n))
			}
		}
	}
}

func TestErrorTable(t *testing.T) {
	xs := []float64{1, 2, 3}
	ns := []int{2, 4, 8, 16, 32, 64}
	tab := ErrorTable(xs, ns)
	t.Logf("%4s %12s %12s %12s", "n", "x = 1", "x = 2", "x = 3")
	for i, n := range ns {
		t.Logf("%4d %12.3e %12.3e %12.3e", n, tab[i][0], tab[i][1], tab[i][2])
	}
	// From n = 8 on, each doubling of n divides the error by about 2^4 = 16.
	for i := 2; i+1 < len(ns); i++ {
		for j := range xs {
			r := tab[i][j] / tab[i+1][j]
			if r < 12 || r > 20 {
				t.Errorf("x %g: the ratio of the errors for n = %d and %d is %.2f", xs[j], ns[i], ns[i+1], r)
			}
		}
	}
	if tab[5][2] > 1e-8 {
		t.Errorf("x 3, n 64: the error %.3g is above 1e-8", tab[5][2])
	}
}

func TestTable(t *testing.T) {
	for _, x := range []float64{0, 0.5, 1, 1.5, 1.645, 1.96, 2, 2.5, 3} {
		t.Logf("Phi(%5.3f) = %.4f (Simpson, 64 panels) %.4f (erf)", x, Phi(x, 64), PhiErf(x))
	}
	for k := 1; k <= 3; k++ {
		t.Logf("P(|Z| <= %d) = %.4f", k, 2*PhiErf(float64(k))-1)
	}
}

func TestQuantile(t *testing.T) {
	if q := Quantile(0.975); math.Abs(q-1.959963984540054) > 1e-12 {
		t.Errorf("Quantile(0.975) = %.15f", q)
	}
	for _, p := range []float64{1e-10, 0.01, 0.3, 0.5, 0.9, 0.999} {
		if math.Abs(PhiErf(Quantile(p))-p) > 1e-14*math.Max(p, 1e-3) {
			t.Errorf("PhiErf(Quantile(%g)) = %g", p, PhiErf(Quantile(p)))
		}
	}
}

func TestNormal(t *testing.T) {
	r := rand.New(rand.NewPCG(2026, 6))
	const n = 100000
	s, s2, in := 0.0, 0.0, 0
	for i := 0; i < n; i++ {
		x := Normal(r)
		s += x
		s2 += x * x
		if math.Abs(x) <= 1.96 {
			in++
		}
	}
	mean := s / n
	variance := s2/n - mean*mean
	frac := float64(in) / n
	t.Logf("mean %.4f, variance %.4f, fraction in [-1.96, 1.96] %.4f", mean, variance, frac)
	if math.Abs(mean) > 0.01 || math.Abs(variance-1) > 0.02 || math.Abs(frac-0.95) > 0.004 {
		t.Errorf("the samples do not look standard normal")
	}
}
