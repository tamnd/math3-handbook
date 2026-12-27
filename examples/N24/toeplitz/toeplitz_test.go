package toeplitz

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12g, want %.12g", name, got, want)
	}
}

// band returns the coefficients of a Laurent polynomial.
func band(c map[int]float64) Coef {
	return func(k int) complex128 { return complex(c[k], 0) }
}

var (
	opening = band(map[int]float64{0: 2.5, 1: -1, -1: -1})
	second  = band(map[int]float64{0: 2, 1: -1, -1: -1})
	twoFact = band(map[int]float64{0: 7.0 / 6, 1: -0.5, -1: -1.0 / 3})
)

func TestOpening(t *testing.T) {
	near(t, "D_0", real(Det(opening, 0)), 1, 0)
	for n := 1; n <= 12; n++ {
		want := 4.0 / 3 * math.Pow(2, float64(n)) * (1 - math.Pow(2, float64(-2*n-2)))
		near(t, "opening", real(Det(opening, n)), want, 1e-11*want)
	}
	for n, want := range []float64{1.25, 1.3125, 1.3281, 1.3320} {
		near(t, "quotient", real(Det(opening, n+1))/math.Pow(2, float64(n+1)), want, 5e-5)
	}
	b := Coefficients(func(z complex128) complex128 {
		return cmplx.Log(2) + cmplx.Log(1-z/2) + cmplx.Log(1-1/(2*z))
	}, 256)
	g, e := Constants(b, 60)
	near(t, "G", real(g), 2, 1e-12)
	near(t, "E", real(e), 4.0/3, 1e-12)
}

func TestExponentialTable(t *testing.T) {
	a := Coefficients(func(z complex128) complex128 { return cmplx.Exp(z + 1/z) }, 64)
	for n, want := range []float64{2.2796, 2.6664, 2.7149, 2.7181, 2.7183} {
		near(t, "table", real(Det(a, n+1)), want, 5e-5)
	}
	for n, want := range []float64{4.387e-1, 5.190e-2, 3.423e-3, 1.428e-4, 4.101e-6, 8.592e-8} {
		near(t, "error", math.E-real(Det(a, n+1)), want, 1e-3*want)
	}
}

func TestTwoFactors(t *testing.T) {
	for n, want := range []float64{7.0 / 6, 43.0 / 36, 259.0 / 216} {
		near(t, "two factors", real(Det(twoFact, n+1)), want, 1e-12)
	}
	near(t, "limit", real(Det(twoFact, 30)), 1.2, 1e-12)
}

func TestGeometric(t *testing.T) {
	a := func(k int) complex128 { return complex(4.0/3*math.Pow(2, -math.Abs(float64(k))), 0) }
	for n := 1; n <= 9; n++ {
		near(t, "geometric", real(Det(a, n)), 4.0/3, 1e-12)
	}
}

func TestSecondDifference(t *testing.T) {
	for n := 1; n <= 20; n++ {
		near(t, "n + 1", real(Det(second, n)), float64(n+1), 1e-10)
		for j, e := range Eigenvalues(second, n) {
			s := math.Sin(float64(j+1) * math.Pi / float64(2*n+2))
			near(t, "eigenvalue", e, 4*s*s, 1e-11)
		}
	}
	near(t, "geometric mean", GeometricMean(func(s float64) float64 { return 2 - 2*math.Cos(s) }, 1<<20), 1, 1e-5)
}

func TestBestPolynomial(t *testing.T) {
	for n := 1; n <= 10; n++ {
		p, least := BestPolynomial(second, n)
		near(t, "least mean", least, float64(n+2)/float64(n+1), 1e-10)
		for k, c := range p {
			// 1 + 2z + ... + (n+1) z^n, divided by n + 1.
			near(t, "coefficient", real(c), float64(k+1)/float64(n+1), 1e-10)
		}
	}
	_, least := BestPolynomial(opening, 20)
	near(t, "least mean", least, 2, 1e-11)
}

func TestJump(t *testing.T) {
	for _, beta := range []complex128{0.25, 0.5, 0.5i} {
		a, square := Jump(beta), real(beta*beta)
		q := real(cmplx.Sin(math.Pi*beta) / (math.Pi * beta))
		d := 1.0
		for n := 1; n <= 12; n++ {
			d *= q
			q /= 1 - square/float64(n*n)
			near(t, "jump", real(Det(a, n)), d, 1e-12)
		}
		near(t, "power", Power(a, 64), -square, 1e-4)
	}
}

func TestWinding(t *testing.T) {
	a := func(k int) complex128 { return opening(k - 1) }
	for n := 1; n <= 9; n++ {
		near(t, "winding", real(Det(a, n)), math.Pow(-1, float64(n)), 1e-10)
	}
}

func TestDistribution(t *testing.T) {
	a := band(map[int]float64{1: 1, -1: 1, 2: 0.5, -2: 0.5})
	f := func(s float64) float64 { return 2*math.Cos(s) + math.Cos(2*s) }
	n := 60
	e := Eigenvalues(a, n)
	if e[0] < -1.5 || e[n-1] > 3 {
		t.Errorf("eigenvalues outside of the bounds: %v %v", e[0], e[n-1])
	}
	for power := 1; power <= 4; power++ {
		mean, want := 0.0, 0.0
		for _, x := range e {
			mean += math.Pow(x, float64(power)) / float64(n)
		}
		for p := 0; p < 64; p++ {
			want += math.Pow(f(2*math.Pi*float64(p)/64), float64(power)) / 64
		}
		near(t, "mean of a power", mean, want, 0.03*float64(power*power))
	}
}

func TestHankel(t *testing.T) {
	h := Hankel(func(k int) complex128 { return complex(1/float64(k), 0) }, 3)
	near(t, "Hilbert", real(h[1][2]), 0.25, 0)
}

func TestMagnet(t *testing.T) {
	for _, k := range []float64{0.2, 0.5, 0.8} {
		near(t, "magnet", real(Det(Magnet(k), 60)), math.Pow(1-k*k, 0.25), 1e-6)
	}
}
