package fourier

import (
	"fmt"
	"math"
	"math/big"
	"math/cmplx"
	"math/rand/v2"
	"testing"
)

func random(n int, r *rand.Rand) []complex128 {
	f := make([]complex128, n)
	for j := range f {
		f[j] = complex(r.NormFloat64(), r.NormFloat64())
	}
	return f
}

func relErr(a, b []complex128) float64 {
	var num, den float64
	for i := range a {
		num += math.Pow(cmplx.Abs(a[i]-b[i]), 2)
		den += math.Pow(cmplx.Abs(b[i]), 2)
	}
	return math.Sqrt(num / den)
}

func TestFFTAgainstDFT(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for n := 1; n <= 1<<12; n *= 2 {
		f := random(n, r)
		want := DFT(f)
		got := append([]complex128(nil), f...)
		FFT(got)
		rec := FFTRecursive(f)
		if e := relErr(got, want); e > 1e-12 {
			t.Errorf("N = %d: iterative FFT differs from the direct sum by %g", n, e)
		}
		if e := relErr(rec, got); e > 1e-13 {
			t.Errorf("N = %d: recursive and iterative FFT differ by %g", n, e)
		}
	}
}

func TestInverse(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	u := math.Ldexp(1, -53)
	for p := 1; p <= 16; p++ {
		n := 1 << p
		f := random(n, r)
		g := append([]complex128(nil), f...)
		FFT(g)
		IFFT(g)
		if e := relErr(g, f); e > 10*u*float64(p) {
			t.Errorf("N = 2^%d: the inverse undoes the transform only to %g", p, e)
		}
	}
}

func TestBitReverse(t *testing.T) {
	f := make([]complex128, 16)
	for j := range f {
		f[j] = complex(float64(j), 0)
	}
	BitReverse(f)
	want := []float64{0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15}
	for j, w := range want {
		if real(f[j]) != w {
			t.Fatalf("bit reversal of 16: got %v", f)
		}
	}
}

func TestConvolve(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	for _, m := range [][2]int{{1, 1}, {3, 5}, {16, 5}, {100, 37}, {513, 512}} {
		a, b := make([]float64, m[0]), make([]float64, m[1])
		for i := range a {
			a[i] = r.Float64()
		}
		for i := range b {
			b[i] = r.Float64()
		}
		c := Convolve(a, b)
		if len(c) != m[0]+m[1]-1 {
			t.Fatalf("length %d, want %d", len(c), m[0]+m[1]-1)
		}
		for k := range c {
			var s float64
			for i := range a {
				if j := k - i; j >= 0 && j < len(b) {
					s += a[i] * b[j]
				}
			}
			if math.Abs(c[k]-s) > 1e-12*float64(len(a)+len(b)) {
				t.Errorf("sizes %v, entry %d: %g, want %g", m, k, c[k], s)
			}
		}
	}
	// circular convolution of length 4 by hand: (1, 2, 3, 4) with (1, 1, 0, 0)
	c := Circular([]float64{1, 2, 3, 4}, []float64{1, 1, 0, 0})
	for k, w := range []float64{5, 3, 5, 7} {
		if math.Abs(c[k]-w) > 1e-14 {
			t.Errorf("circular convolution: %v", c)
		}
	}
}

func TestMultiply(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 8))
	digits := func(n int) string {
		b := make([]byte, n)
		for i := range b {
			b[i] = byte('0' + r.IntN(10))
		}
		b[0] = byte('1' + r.IntN(9))
		return string(b)
	}
	for _, n := range []int{1, 2, 7, 100, 10000} {
		x, y := digits(n), digits(n+3)
		bx, _ := new(big.Int).SetString(x, 10)
		by, _ := new(big.Int).SetString(y, 10)
		if got, want := Multiply(x, y), new(big.Int).Mul(bx, by).String(); got != want {
			t.Errorf("%d digits: the product differs from math/big", n)
		}
	}
	if Multiply("0", "123") != "0" || Multiply("999", "999") != "998001" {
		t.Errorf("small products: %s %s", Multiply("0", "123"), Multiply("999", "999"))
	}
}

func TestSpectralDerivative(t *testing.T) {
	for _, n := range []int{4, 8, 32} {
		v, d := make([]float64, n), make([]float64, n)
		for j := range v {
			x := 2 * math.Pi * float64(j) / float64(n)
			v[j], d[j] = math.Sin(x), math.Cos(x)
		}
		for j, g := range SpectralDerivative(v) {
			if math.Abs(g-d[j]) > 1e-14 {
				t.Errorf("N = %d: the derivative of sin is not exact: %g", n, g-d[j])
			}
		}
	}
	n := 64
	v := make([]float64, n)
	for j := range v {
		v[j] = math.Exp(math.Sin(2 * math.Pi * float64(j) / float64(n)))
	}
	for j, g := range SpectralDerivative(v) {
		x := 2 * math.Pi * float64(j) / float64(n)
		if math.Abs(g-math.Cos(x)*math.Exp(math.Sin(x))) > 1e-13 {
			t.Errorf("exp(sin x), N = 64: error %g", g-math.Cos(x)*math.Exp(math.Sin(x)))
		}
	}
}

func besselI(k int, x float64) float64 { // the series sum_m (x/2)^(2m+k)/(m!(m+k)!)
	term := math.Pow(x/2, float64(k)) / math.Gamma(float64(k+1))
	s := term
	for m := 1; m < 40; m++ {
		term *= (x / 2) * (x / 2) / float64(m*(m+k))
		s += term
	}
	return s
}

func TestChebCoeffsFFT(t *testing.T) {
	a := ChebCoeffsFFT(func(x float64) float64 { return 4*x*x*x - 3*x + 2*(2*x*x-1) + 0.5 }, 8)
	want := []float64{0.5, 0, 2, 1, 0, 0, 0, 0, 0}
	for k := range want {
		if math.Abs(a[k]-want[k]) > 1e-14 {
			t.Errorf("polynomial: a_%d = %g, want %g", k, a[k], want[k])
		}
	}
	a = ChebCoeffsFFT(math.Exp, 32)
	for k := 0; k <= 12; k++ {
		w := 2 * besselI(k, 1)
		if k == 0 {
			w /= 2
		}
		if math.Abs(a[k]-w) > 1e-15 {
			t.Errorf("exp: a_%d = %.17g, want %.17g", k, a[k], w)
		}
	}
}

// The largest error of the spectral derivative and of the central difference (v_(j+1) - v_(j-1))/(2h) for
// f(x) = exp(sin x) on N points.
func Example() {
	f := func(x float64) float64 { return math.Exp(math.Sin(x)) }
	fmt.Println("N    spectral  central")
	for _, n := range []int{8, 16, 32, 64} {
		h := 2 * math.Pi / float64(n)
		v := make([]float64, n)
		for j := range v {
			v[j] = f(float64(j) * h)
		}
		var es, ec float64
		for j, g := range SpectralDerivative(v) {
			x := float64(j) * h
			d := math.Cos(x) * f(x)
			es = math.Max(es, math.Abs(g-d))
			ec = math.Max(ec, math.Abs((v[(j+1)%n]-v[(j+n-1)%n])/(2*h)-d))
		}
		fmt.Printf("%-3d  %.1e   %.1e\n", n, es, ec)
	}
	// Output:
	// N    spectral  central
	// 8    4.3e-03   3.4e-01
	// 16   1.8e-07   9.4e-02
	// 32   4.7e-15   2.6e-02
	// 64   1.2e-14   6.5e-03
}
