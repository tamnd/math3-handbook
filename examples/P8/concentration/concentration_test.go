package concentration

import (
	"math"
	"math/rand/v2"
	"testing"
)

func gen(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", what, got, want, tol)
	}
}

// integral returns the measure of the cap by Simpson's rule for the integral
// of sin^(n-2) over the angle, divided by the integral over [0, pi].
func integral(n int, eps float64) float64 {
	simpson := func(a, b float64) float64 {
		const steps = 4000
		h, s := (b-a)/steps, 0.0
		for k := range steps + 1 {
			w := 4.0
			if k == 0 || k == steps {
				w = 1
			} else if k%2 == 0 {
				w = 2
			}
			s += w * math.Pow(math.Sin(a+float64(k)*h), float64(n-2))
		}
		return s * h / 3
	}
	return simpson(0, math.Acos(eps)) / simpson(0, math.Pi)
}

// The measures of the band |x_1| <= 1/10 in Section 3.1.
func TestBandOpening(t *testing.T) {
	for _, c := range []struct {
		n    int
		want float64
	}{{3, 0.1000}, {30, 0.4075}, {100, 0.6802}, {1000, 0.99847}, {10000, 1}} {
		b := Band(c.n, 0.1)
		t.Logf("n = %d: band %.6f, bound %.4f", c.n, b, 1-2*CapBound(c.n, 0.1))
		near(t, "band", b, c.want, 6e-5)
	}
}

// The recursion against the integral.
func TestCapIntegral(t *testing.T) {
	for n := 2; n <= 50; n++ {
		for _, eps := range []float64{0.01, 0.1, 0.3, 0.5, 0.8, 0.99} {
			want := integral(n, eps)
			near(t, "cap / integral", Cap(n, eps)/want, 1, 1e-9)
			near(t, "band", Band(n, eps), 1-2*want, 1e-10)
		}
	}
}

// The bound of prop:cms-cap on a grid, and the ends eps = 0 and eps = 1.
func TestCapBound(t *testing.T) {
	for _, n := range []int{2, 3, 4, 5, 10, 31, 100, 1000, 10000} {
		for k := 1; k <= 100; k++ {
			eps := float64(k) / 100
			if c := Cap(n, eps); c > CapBound(n, eps) || c < 0 || c > 0.5 {
				t.Errorf("Cap(%d, %v) = %v, bound %v", n, eps, c, CapBound(n, eps))
			}
		}
		near(t, "band of width 0", Band(n, 0), 0, 0)
		near(t, "whole sphere", Band(n, 1), 1, 1e-12)
		near(t, "cap of height 1", Cap(n, 1), 0, 1e-15)
	}
}

// A small cap: the series keeps all digits, the difference 1 - band loses them.
func TestCapSmall(t *testing.T) {
	c := Cap(1000, 0.3)
	t.Logf("cap %.6e, difference %.6e, bound %.3e", c, (1-Band(1000, 0.3))/2, CapBound(1000, 0.3))
	// The same value from the integral of (1 - x^2)^((n-3)/2) in x.
	lg1, _ := math.Lgamma(500)
	lg2, _ := math.Lgamma(499.5)
	const steps = 200000
	s := 0.0
	for k := range steps {
		x := 0.3 + 0.7*(float64(k)+0.5)/steps
		s += math.Exp(lg1-lg2-math.Log(math.Pi)/2+498.5*math.Log1p(-x*x)) * 0.7 / steps
	}
	near(t, "small cap", c/s, 1, 1e-6)
	near(t, "small cap", c*1e22, 1.448, 1e-3)
	near(t, "n = 10000", 2*Cap(10000, 0.1)*1e23, 1.19, 0.005)
}

// The table of ex:cms-maximum.
func TestMaximum(t *testing.T) {
	for _, c := range []struct {
		n        int
		mean, sd float64
	}{{10, 1.54, 0.587}, {100, 2.51, 0.429}, {1000, 3.24, 0.351}, {10000, 3.85, 0.304}, {1000000, 4.86, 0.248}} {
		m, s := MaxMoments(c.n)
		near(t, "mean of the maximum", m, c.mean, 5.1e-3)
		near(t, "its standard deviation", s, c.sd, 5.1e-4)
	}
}

// The numbers of ex:cms-subspace and of fig:cms-projection.
func TestProjectionLength(t *testing.T) {
	m, s := ProjectionLength(1000, 100)
	near(t, "distance to a subspace", m, 0.3155, 5e-5)
	near(t, "its standard deviation", s, 0.021, 5e-4)
	for _, c := range []struct {
		m    int
		want float64
	}{{10, 0.220}, {50, 0.097}, {250, 0.039}} {
		_, s := ProjectionLength(1000, c.m)
		near(t, "relative error", s*math.Sqrt(1000/float64(c.m)), c.want, 5e-4)
	}
}

// The spread of the four functions of Section 3.9.
func TestSpread(t *testing.T) {
	for _, n := range []int{10, 100, 1000, 10000} {
		m, s := Spread(gen(1), n, 2000)
		t.Logf("n = %d: mean %.3f sd %.3f", n, m, s)
	}
}

func TestSubspace(t *testing.T) {
	b := Subspace(gen(3), 40, 12)
	for i := range b {
		for j := range b {
			want := 0.0
			if i == j {
				want = 1
			}
			near(t, "Gram matrix", Dot(b[i], b[j]), want, 1e-13)
		}
	}
}

func TestLeast(t *testing.T) {
	rng := gen(7)
	xs := make([][]float64, 100)
	for i := range xs {
		xs[i] = Gauss(rng, 1000)
	}
	for _, m := range []int{60, 80, 100, 120, 140, 160, 180, 200, 250} {
		t.Logf("m = %d: share %.2f", m, Keeps(rng, xs, m, 0.2, 20))
	}
}
