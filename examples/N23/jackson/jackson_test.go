package jackson

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func TestBernstein(t *testing.T) {
	f := func(x float64) float64 { return math.Abs(x - 0.5) }
	near(t, "B_4 f(1/2)", Bernstein(f, 4, 0.5), 0.1875, 1e-14)
	near(t, "B_16 f(1/2)", Bernstein(f, 16, 0.5), 0.0981903, 1e-7)
	near(t, "B_64 f(1/2)", Bernstein(f, 64, 0.5), 0.0496734, 1e-7)
	near(t, "B_256 f(1/2)", Bernstein(f, 256, 0.5), 0.0249096, 1e-7)
	square := func(x float64) float64 { return x * x }
	for _, x := range []float64{0, 0.2, 0.7, 1} {
		near(t, "B_10 of the square", Bernstein(square, 10, x), x*x+x*(1-x)/10, 1e-14)
	}
}

// random returns a trigonometric polynomial of degree n with random coefficients, and its derivative.
func random(r *rand.Rand, n int) (f, df func(float64) float64) {
	a, b := make([]float64, n+1), make([]float64, n+1)
	for k := range a {
		a[k], b[k] = r.NormFloat64(), r.NormFloat64()
	}
	f = func(t float64) (s float64) {
		for k := range a {
			s += a[k]*math.Cos(float64(k)*t) + b[k]*math.Sin(float64(k)*t)
		}
		return s
	}
	df = func(t float64) (s float64) {
		for k := range a {
			s += float64(k) * (b[k]*math.Cos(float64(k)*t) - a[k]*math.Sin(float64(k)*t))
		}
		return s
	}
	return f, df
}

func TestRieszDerivative(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for n := 1; n <= 20; n++ {
		f, df := random(r, n)
		_, max := largest(func(t float64) float64 { return math.Abs(f(t)) }, 40*n)
		for i := 0; i < 20; i++ {
			x := 2 * math.Pi * r.Float64()
			near(t, "derivative", RieszDerivative(f, n, x), df(x), 1e-10)
			if math.Abs(df(x)) > float64(n)*max*(1+1e-9) {
				t.Errorf("n = %d: Bernstein's inequality fails at %v", n, x)
			}
		}
	}
}

func TestBestReproduces(t *testing.T) {
	f, _ := random(rand.New(rand.NewSource(2)), 5)
	p := leveled(f, []float64{0.1, 0.7, 1.1, 1.9, 2.4, 2.8, 3.3, 3.9, 4.6, 5.1, 5.5, 6.1})
	for _, x := range []float64{0, 1, 2, 3, 4, 5, 6} {
		near(t, "T", p.Eval(x), f(x), 1e-11)
	}
}

func TestDistances(t *testing.T) {
	abs := func(t float64) float64 { return math.Abs(math.Remainder(t, 2*math.Pi)) }
	sine := func(t float64) float64 { return math.Abs(math.Sin(t)) }
	wave := func(t float64) float64 { return abs(3*t) / 3 }
	for _, c := range []struct {
		name string
		f    func(float64) float64
		n    int
		want float64
	}{
		{"E_1(abs)", abs, 1, 0.190746187106},
		{"E_3(abs)", abs, 3, 0.086089079205},
		{"E_5(abs)", abs, 5, 0.0542091338863},
		{"E_7(abs)", abs, 7, 0.0393254515829},
		{"E_9(abs)", abs, 9, 0.0307938066518},
		{"E_2(wave)", wave, 2, math.Pi / 6},
		{"E_1(sine)", sine, 1, 0.5},
		{"E_2(sine)", sine, 2, 0.125},
		{"E_3(sine)", sine, 3, 0.125},
		{"E_4(sine)", sine, 4, 0.0676208992778},
		{"E_6(sine)", sine, 6, 0.0459290620669},
		{"E_8(sine)", sine, 8, 0.0346897280844},
		{"E_10(sine)", sine, 10, 0.0278451185536},
		{"E_12(sine)", sine, 12, 0.0232473264554},
		{"E_14(sine)", sine, 14, 0.0199487817828},
		{"E_16(sine)", sine, 16, 0.0174680523497},
		{"E_18(sine)", sine, 18, 0.0155350365228},
		{"E_20(sine)", sine, 20, 0.0139866216886},
	} {
		p := Best(c.f, c.n, 1e-9, 2000)
		if p.Max > (1+1e-8)*math.Abs(p.Level) {
			t.Errorf("%s: no convergence, %v and %v", c.name, p.Level, p.Max)
		}
		near(t, c.name, p.Max, c.want, 1e-9)
	}
}
