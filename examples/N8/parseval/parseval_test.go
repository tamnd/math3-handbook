package parseval

import (
	"math"
	"math/big"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N8/fseries"
)

// round returns x rounded to d decimals.
func round(x float64, d int) float64 {
	p := math.Pow(10, float64(d))
	return math.Round(x*p) / p
}

// Section 3.1: the triangle wave |theta| has the energy pi^2/3 = 3.28987, the
// mean pi/2 carries pi^2/4 = 2.46740, the harmonics carry pi^2/12 = 0.82247,
// the pair n = +-1 carries 8/pi^2 = 0.81057, and 0.01190 is left after N = 1.
func TestTriangleEnergy(t *testing.T) {
	pi2 := math.Pi * math.Pi
	if round(pi2/3, 5) != 3.28987 || round(pi2/4, 5) != 2.4674 || round(pi2/12, 5) != 0.82247 ||
		round(8/pi2, 5) != 0.81057 {
		t.Fatal("energies")
	}
	sum := 0.0
	for n := -20001; n <= 20001; n++ {
		a := cmplx.Abs(fseries.TriangleCoeff(n))
		sum += a * a
	}
	if math.Abs(sum-pi2/3) > 1e-12 {
		t.Errorf("sum of |hat f(n)|^2 = %.12f, want pi^2/3", sum)
	}
	left := pi2/3 - pi2/4 - 8/pi2
	if round(left, 5) != 0.0119 {
		t.Errorf("left after N = 1: %.6f", left)
	}
	// alg:ltwo-energy: the sample energy equals the energy of the discrete
	// coefficients, and both are within 1e-4 of pi^2/3 for M = 1025.
	se := SampleEnergy(fseries.Triangle, 1025)
	de := DiscreteEnergy(fseries.Triangle, 512)
	if math.Abs(se-de) > 1e-9 || math.Abs(se-pi2/3) > 1e-4 {
		t.Errorf("sample energy %.8f, discrete %.8f", se, de)
	}
}

// Section 3.1: the slope of the triangle wave is the square wave, of energy 1,
// so (8/pi^2) sum_{k odd} 1/k^2 = 1, the odd sum is pi^2/8 = 1.23370 and
// zeta(2) = (4/3)(pi^2/8) = pi^2/6.
func TestSlopeEnergy(t *testing.T) {
	sum := 0.0
	for n := -200001; n <= 200001; n++ {
		a := cmplx.Abs(fseries.TriangleCoeff(n)) * math.Abs(float64(n))
		sum += a * a
	}
	if math.Abs(sum-1) > 1e-5 {
		t.Errorf("sum of n^2 |hat f(n)|^2 = %.8f, want 1", sum)
	}
	if round(math.Pi*math.Pi/8, 5) != 1.2337 || math.Abs(4.0/3*math.Pi*math.Pi/8-math.Pi*math.Pi/6) > 1e-15 {
		t.Error("pi^2/8")
	}
}

// Section 3.2 and fig:ltwo-fejer: for the square wave, ||f - S_N f||_2 and
// ||f - sigma_N f||_2 are 0.4352 and 0.6262 at N = 1 and 0.0637 and 0.0896 at
// N = 100; sqrt(N) times them tends to 2/pi = 0.6366 and 2 sqrt 2/pi = 0.9003.
func TestSquareErrors(t *testing.T) {
	if round(PartialSumError(1), 4) != 0.4352 || round(FejerError(1), 4) != 0.6262 {
		t.Errorf("N = 1: %.5f %.5f", PartialSumError(1), FejerError(1))
	}
	if round(PartialSumError(100), 4) != 0.0637 || round(FejerError(100), 4) != 0.0896 {
		t.Errorf("N = 100: %.5f %.5f", PartialSumError(100), FejerError(100))
	}
	for N := 1; N <= 200; N++ {
		if PartialSumError(N) > FejerError(N) {
			t.Fatalf("S_N is the best approximation, N = %d", N)
		}
	}
	N := 100000
	a := PartialSumError(N) * math.Sqrt(float64(N))
	b := FejerError(N) * math.Sqrt(float64(N))
	if math.Abs(a-2/math.Pi) > 1e-4 || math.Abs(b-2*math.Sqrt2/math.Pi) > 1e-4 {
		t.Errorf("rates %.6f %.6f", a, b)
	}
	if round(2/math.Pi, 4) != 0.6366 || round(2*math.Sqrt2/math.Pi, 4) != 0.9003 {
		t.Error("limits")
	}
}

// Section 3.3: the square wave has energy 1 = (8/pi^2) sum_{k odd > 0} 1/k^2;
// the function x^2 has energy pi^4/5, mean pi^2/3 and c_n = 2(-1)^n/n^2,
// which gives zeta(4) = pi^4/90 = 1.0823232.
func TestZetaFour(t *testing.T) {
	pi := math.Pi
	z := (pi*pi*pi*pi/5 - pi*pi*pi*pi/9) / 8
	if math.Abs(z-pi*pi*pi*pi/90) > 1e-12 || round(z, 7) != 1.0823232 {
		t.Errorf("zeta(4) = %.9f", z)
	}
	// The coefficients of x^2 on (-pi, pi) from samples.
	c := fseries.Coefficients(func(x float64) float64 {
		x = math.Mod(x+pi, 2*pi) - pi
		return x * x
	}, 4096, 3)
	want := []float64{-2.0 / 9, 2.0 / 4, -2, pi * pi / 3, -2, 2.0 / 4, -2.0 / 9}
	for i, w := range want {
		if math.Abs(real(c[i])-w) > 1e-3 {
			t.Errorf("c_%d = %v, want %.5f", i-3, c[i], w)
		}
	}
}

// Section 3.4: ||sin||_{H^1} = 1, the energy of cos theta + 2 sin 3 theta is
// 5/2, and at the thresholds s = 1/2 (square wave) and s = 3/2 (triangle
// wave) the terms (1 + n^2)^s |hat f(n)|^2 behave like (4/pi^2)/n, a
// divergent harmonic series.
func TestSobolev(t *testing.T) {
	sin := func(n int) complex128 {
		switch n {
		case 1:
			return complex(0, -0.5)
		case -1:
			return complex(0, 0.5)
		}
		return 0
	}
	if math.Abs(SobolevNorm(sin, 1, 5)-1) > 1e-15 {
		t.Error("H^1 norm of sin")
	}
	f := func(n int) complex128 {
		switch n {
		case 1, -1:
			return 0.5
		case 3:
			return complex(0, -1)
		case -3:
			return complex(0, 1)
		}
		return 0
	}
	if math.Abs(SobolevNorm(f, 0, 5)*SobolevNorm(f, 0, 5)-2.5) > 1e-15 {
		t.Error("energy 5/2")
	}
	n := 1000001
	sq := cmplx.Abs(SquareCoeff(n))
	tr := cmplx.Abs(fseries.TriangleCoeff(n))
	a := math.Pow(1+float64(n)*float64(n), 0.5) * sq * sq * float64(n)
	b := math.Pow(1+float64(n)*float64(n), 1.5) * tr * tr * float64(n)
	if math.Abs(a-4/(math.Pi*math.Pi)) > 1e-9 || math.Abs(b-4/(math.Pi*math.Pi)) > 1e-9 {
		t.Errorf("thresholds %.10f %.10f", a, b)
	}
	// Below the thresholds the norms converge slowly: for s = 0.4 the norm of
	// the square wave grows by 0.037 from N = 10^4 to N = 10^5.
	sqc := func(n int) complex128 { return SquareCoeff(n) }
	d := SobolevNorm(sqc, 0.4, 100000) - SobolevNorm(sqc, 0.4, 10000)
	if round(d, 3) != 0.037 {
		t.Errorf("tail for s = 0.4: %.5f", d)
	}
	// chk:ltwo-sobolev: ||cos||_{H^2} = sqrt 2.
	cos := func(n int) complex128 {
		if n == 1 || n == -1 {
			return 0.5
		}
		return 0
	}
	if math.Abs(SobolevNorm(cos, 2, 3)-math.Sqrt2) > 1e-15 {
		t.Error("H^2 norm of cos")
	}
}

// Section 3.7 and alg:ltwo-zeta: B_2 = 1/6, B_4 = -1/30, B_6 = 1/42,
// zeta(2) = 1.6449341, zeta(4) = 1.0823232 and zeta(6) = pi^6/945 = 1.0173431.
func TestZeta(t *testing.T) {
	B := Bernoulli(8)
	want := []*big.Rat{big.NewRat(1, 1), big.NewRat(-1, 2), big.NewRat(1, 6), big.NewRat(0, 1),
		big.NewRat(-1, 30), big.NewRat(0, 1), big.NewRat(1, 42), big.NewRat(0, 1), big.NewRat(-1, 30)}
	for i, w := range want {
		if B[i].Cmp(w) != 0 {
			t.Errorf("B_%d = %v, want %v", i, B[i], w)
		}
	}
	pi := math.Pi
	if round(ZetaEven(1), 7) != 1.6449341 || round(ZetaEven(2), 7) != 1.0823232 || round(ZetaEven(3), 7) != 1.0173431 {
		t.Errorf("zeta = %.8f %.8f %.8f", ZetaEven(1), ZetaEven(2), ZetaEven(3))
	}
	if math.Abs(ZetaEven(3)-pi*pi*pi*pi*pi*pi/945) > 1e-12 || math.Abs(ZetaEven(4)-math.Pow(pi, 8)/9450) > 1e-12 {
		t.Error("zeta(6), zeta(8)")
	}
}

// The Compute exercise: pi^2/6 - s_N is 0.0952 at N = 10 and close to 1/N;
// N (pi^2/6 - s_N) is 0.95166, 0.99502, 0.99950 and 0.9999995 for
// N = 10, 100, 1000 and 10^6, and it is 1 - 1/(2N) up to O(1/N^2).
func TestBaselTail(t *testing.T) {
	cases := []struct {
		N    int
		want float64
	}{{10, 0.95166}, {100, 0.99502}, {1000, 0.9995}}
	for _, c := range cases {
		if got := round(float64(c.N)*BaselTail(c.N), 5); got != c.want {
			t.Errorf("N = %d: %.6f", c.N, got)
		}
	}
	if round(BaselTail(10), 4) != 0.0952 {
		t.Error("tail at 10")
	}
	N := 1000000
	r := float64(N) * BaselTail(N)
	if round(r, 7) != 0.9999995 || math.Abs(r-(1-0.5/float64(N))) > 1e-9 {
		t.Errorf("N = 10^6: %.10f", r)
	}
}

// Section 3.7: sum_n 1/(1 + n^2) = pi coth pi = 3.1533 (N5, eq:res-sum-b
// with b = 1), checked against the direct sum with the tail 2/M.
func TestCothSum(t *testing.T) {
	want := math.Pi / math.Tanh(math.Pi)
	s := 1.0
	M := 1000000
	for n := M; n >= 1; n-- {
		s += 2 / (1 + float64(n)*float64(n))
	}
	if round(want, 4) != 3.1533 || math.Abs(s+2/float64(M)-want) > 1e-9 {
		t.Errorf("pi coth pi %.10f, sum %.10f", want, s)
	}
}

// exr:ltwo-abs-sine: Parseval for |sin theta| gives
// sum_{m >= 1} 1/(4m^2 - 1)^2 = (pi^2 - 8)/16 = 0.11685.
func TestAbsSine(t *testing.T) {
	s := 0.0
	for m := 100000; m >= 1; m-- {
		d := 4*float64(m)*float64(m) - 1
		s += 1 / (d * d)
	}
	want := (math.Pi*math.Pi - 8) / 16
	if math.Abs(s-want) > 1e-12 || round(want, 5) != 0.11685 {
		t.Errorf("sum %.12f, want %.12f", s, want)
	}
	// The energy 1/2 of |sin| against 4/pi^2 + 2 sum (2/(pi(4m^2-1)))^2.
	e := 4/(math.Pi*math.Pi) + 2*4/(math.Pi*math.Pi)*s
	if math.Abs(e-0.5) > 1e-12 {
		t.Errorf("energy %.12f", e)
	}
}

// exr:ltwo-wiener-inverse: the coefficients of 1/(2 + cos theta) are
// (sqrt 3 - 2)^|n| / sqrt 3, their absolute values add up to 1, and the
// coefficients themselves add up to 1/3, the value at 0.
func TestWienerInverse(t *testing.T) {
	c := fseries.Coefficients(func(x float64) float64 { return 1 / (2 + math.Cos(x)) }, 256, 20)
	q := math.Sqrt(3) - 2
	abs, sum := 0.0, 0.0
	for n := -20; n <= 20; n++ {
		w := math.Pow(q, math.Abs(float64(n))) / math.Sqrt(3)
		if cmplx.Abs(c[n+20]-complex(w, 0)) > 1e-12 {
			t.Errorf("c_%d = %v, want %.12f", n, c[n+20], w)
		}
		abs += math.Abs(w)
		sum += w
	}
	if math.Abs(abs-1) > 1e-10 || math.Abs(sum-1.0/3) > 1e-10 {
		t.Errorf("sums %.12f %.12f", abs, sum)
	}
}

// exr:ltwo-bernoulli-parseval: the integrals of B_1^2 and B_2^2 over [0, 1]
// are 1/12 and 1/180, which are 2 zeta(2)/(2 pi)^2 and 8 zeta(4)/(2 pi)^4.
func TestBernoulliParseval(t *testing.T) {
	M := 200000
	i1, i2 := 0.0, 0.0
	for j := 0; j < M; j++ {
		x := (float64(j) + 0.5) / float64(M)
		b1 := x - 0.5
		b2 := x*x - x + 1.0/6
		i1 += b1 * b1 / float64(M)
		i2 += b2 * b2 / float64(M)
	}
	p := 2 * math.Pi
	if math.Abs(i1-1.0/12) > 1e-9 || math.Abs(i2-1.0/180) > 1e-9 {
		t.Errorf("integrals %.12f %.12f", i1, i2)
	}
	if math.Abs(2*ZetaEven(1)/(p*p)-1.0/12) > 1e-15 || math.Abs(8*ZetaEven(2)/(p*p*p*p)-1.0/180) > 1e-15 {
		t.Error("Parseval for the Bernoulli polynomials")
	}
}
