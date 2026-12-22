package functionalcalculus

import (
	"math"
	"math/cmplx"
	"testing"
)

func TestFFTAgainstSum(t *testing.T) {
	n := 16
	x := make([]complex128, n)
	for j := range x {
		x[j] = complex(math.Sin(float64(j*j)), math.Cos(float64(3*j)))
	}
	y := append([]complex128(nil), x...)
	if err := FFT(y, false); err != nil {
		t.Fatal(err)
	}
	for k := 0; k < n; k++ {
		var s complex128
		for j := 0; j < n; j++ {
			s += x[j] * cmplx.Exp(complex(0, -2*math.Pi*float64(j*k)/float64(n)))
		}
		if cmplx.Abs(s-y[k]) > 1e-12 {
			t.Fatalf("k = %d: %v, want %v", k, y[k], s)
		}
	}
	if err := FFT(y, true); err != nil {
		t.Fatal(err)
	}
	for j := range x {
		if cmplx.Abs(y[j]/complex(float64(n), 0)-x[j]) > 1e-13 {
			t.Fatalf("inverse at %d", j)
		}
	}
}

func TestSize(t *testing.T) {
	if err := FFT(make([]complex128, 12), false); err != ErrSize {
		t.Fatalf("length 12: err = %v", err)
	}
	if _, err := SineCalculus(func(float64) float64 { return 1 }, make([]float64, 8), 1); err != ErrSize {
		t.Fatalf("sine length 8: err = %v", err)
	}
}

func gaussian(x []float64) []float64 {
	u := make([]float64, len(x))
	for j, v := range x {
		u[j] = math.Exp(-math.Pi * v * v)
	}
	return u
}

// The exact solution of the heat equation with initial value e^{-pi x^2}.
func heat(t, x float64) float64 {
	s := 1 + 4*math.Pi*t
	return math.Exp(-math.Pi*x*x/s) / math.Sqrt(s)
}

func TestHeatGaussian(t *testing.T) {
	l := 40.0
	n := 512
	x := Grid(n, l)
	u := gaussian(x)
	for _, tt := range []float64{0, 0.01, 0.1, 0.5, 1} {
		v, err := PeriodicCalculus(func(lam float64) float64 { return math.Exp(-tt * lam) }, u, l)
		if err != nil {
			t.Fatal(err)
		}
		for j := range x {
			if d := math.Abs(v[j] - heat(tt, x[j])); d > 1e-10 {
				t.Fatalf("t = %g, x = %g: error %g", tt, x[j], d)
			}
		}
	}
}

func TestIdentity(t *testing.T) {
	one := func(float64) float64 { return 1 }
	u := gaussian(Grid(64, 10))
	v, err := PeriodicCalculus(one, u, 10)
	if err != nil {
		t.Fatal(err)
	}
	for j := range u {
		if math.Abs(v[j]-u[j]) > 1e-14 {
			t.Fatalf("periodic at %d", j)
		}
	}
	w, err := SineCalculus(one, u[:63], 1)
	if err != nil {
		t.Fatal(err)
	}
	for j := range w {
		if math.Abs(w[j]-u[j]) > 1e-14 {
			t.Fatalf("sine at %d", j)
		}
	}
}

func TestSineEigenfunction(t *testing.T) {
	m := 64
	a := math.Pi
	u := make([]float64, m-1)
	want := make([]float64, m-1)
	for j := range u {
		x := float64(j+1) * a / float64(m)
		u[j] = math.Sin(3*x) + 0.5*math.Sin(10*x)
		want[j] = math.Exp(-0.1*9)*math.Sin(3*x) + 0.5*math.Exp(-0.1*100)*math.Sin(10*x)
	}
	v, err := SineCalculus(func(lam float64) float64 { return math.Exp(-0.1 * lam) }, u, a)
	if err != nil {
		t.Fatal(err)
	}
	for j := range v {
		if d := math.Abs(v[j] - want[j]); d > 1e-13 {
			t.Fatalf("x_%d: error %g", j+1, d)
		}
	}
}

func TestSpectralMeasureOfGaussian(t *testing.T) {
	l := 40.0
	n := 512
	atoms, weights, err := SpectralMeasure(gaussian(Grid(n, l)), l)
	if err != nil {
		t.Fatal(err)
	}
	// The moments int lambda^k dmu are (2 pi)^{k - 1/2} Gamma(k + 1/2); k = 0
	// gives the mass 1/sqrt 2.
	for k := 0; k <= 4; k++ {
		s := 0.0
		for i := range atoms {
			s += math.Pow(atoms[i], float64(k)) * weights[i]
		}
		want := math.Pow(2*math.Pi, float64(k)-0.5) * math.Gamma(float64(k)+0.5)
		if math.Abs(s-want) > 1e-8*want {
			t.Fatalf("moment %d: %.15g, want %.15g", k, s, want)
		}
	}
	// The density e^{-lambda/2 pi} / (2 pi sqrt lambda) at the atom lambda_k,
	// estimated by 2 w_k / (lambda_{k+1/2} - lambda_{k-1/2}) for k <= 40, and the
	// distribution function at the midpoints lambda_{K+1/2} against the erf.
	c := 4 * math.Pi * math.Pi / (l * l)
	maxDensity, maxCDF := 0.0, 0.0
	cdf := weights[0]
	for k := 1; k <= 100; k++ {
		lam := atoms[k]
		est := 2 * weights[k] / (c * (float64(k)+0.5) * (float64(k)+0.5) - c*(float64(k)-0.5)*(float64(k)-0.5))
		exact := math.Exp(-lam/(2*math.Pi)) / (2 * math.Pi * math.Sqrt(lam))
		if k <= 40 {
			maxDensity = math.Max(maxDensity, math.Abs(est-exact)/exact)
		}
		if k == 100 {
			t.Logf("density error at k = 100: %.2g", math.Abs(est-exact)/exact)
		}
		cdf += weights[k] + weights[n-k]
		mid := c * (float64(k) + 0.5) * (float64(k) + 0.5)
		maxCDF = math.Max(maxCDF, math.Abs(cdf-math.Erf(math.Sqrt(mid/(2*math.Pi)))/math.Sqrt2))
	}
	if maxDensity > 1e-10 {
		t.Fatalf("density: relative error %g", maxDensity)
	}
	if maxCDF > 1e-3 {
		t.Fatalf("distribution function: error %g", maxCDF)
	}
	t.Logf("density error %.2g, distribution error %.2g", maxDensity, maxCDF)
}
