package fseries

import (
	"math"
	"math/cmplx"
	"testing"
)

// round returns x rounded to d decimals.
func round(x float64, d int) float64 {
	p := math.Pow(10, float64(d))
	return math.Round(x*p) / p
}

// The square wave: c_1 = 2/(pi i), so |c_1| = 2/pi = 0.63662.
func TestSquareFirstCoefficient(t *testing.T) {
	c := Coefficients(Square, 1024, 1)
	if round(cmplx.Abs(c[2]), 5) != 0.63662 || round(2/math.Pi, 5) != 0.63662 {
		t.Errorf("|c_1| = %.6f, want 0.63662", cmplx.Abs(c[2]))
	}
	if cmplx.Abs(c[2]-complex(0, -2/math.Pi)) > 1e-5 || cmplx.Abs(c[1]) > 1e-12 {
		t.Errorf("c_1 = %v, c_0 = %v", c[2], c[1])
	}
}

// The Compute exercise: the coefficients of the square wave from 1024
// samples against 2/(pi i n) for n <= 50. The sum is -(2i/M) cot(pi n/M) for
// odd n and 0 for even n; the largest error, at n = 49, is close to
// 2 pi n/(3 M^2) = 9.8e-5.
func TestSquareDFTError(t *testing.T) {
	const M, N = 1024, 50
	c := Coefficients(Square, M, N)
	worst, at := 0.0, 0
	for n := 1; n <= N; n++ {
		exact := complex(0, 0)
		closed := complex(0, 0)
		if n%2 == 1 {
			exact = complex(0, -2/(math.Pi*float64(n)))
			closed = complex(0, -2/float64(M)/math.Tan(math.Pi*float64(n)/M))
		}
		if cmplx.Abs(c[n+N]-closed) > 1e-12 {
			t.Errorf("c_%d = %v, closed form %v", n, c[n+N], closed)
		}
		if e := cmplx.Abs(c[n+N] - exact); e > worst {
			worst, at = e, n
		}
	}
	t.Logf("largest error %.3g at n = %d", worst, at)
	if at != 49 || worst < 9.7e-5 || worst > 9.9e-5 {
		t.Errorf("largest error %.3g at n = %d, want 9.8e-5 at 49", worst, at)
	}
}

// The derivative rule: the triangle wave has derivative the square wave, and
// i n times its coefficient is the coefficient of the square wave.
func TestDerivativeRule(t *testing.T) {
	c := Coefficients(Square, 4096, 9)
	for n := -9; n <= 9; n++ {
		if n == 0 {
			continue
		}
		d := complex(0, float64(n)) * TriangleCoeff(n)
		if cmplx.Abs(d-c[n+9]) > 1e-5 {
			t.Errorf("n = %d: in c_n(triangle) = %v, c_n(square) = %v", n, d, c[n+9])
		}
	}
	tri := Coefficients(Triangle, 4096, 9)
	for n := -9; n <= 9; n++ {
		if cmplx.Abs(tri[n+9]-TriangleCoeff(n)) > 1e-6 {
			t.Errorf("triangle c_%d = %v, want %v", n, tri[n+9], TriangleCoeff(n))
		}
	}
}

// The sup errors of S_1, S_5 and S_10 for the triangle wave are 0.2976,
// 0.1052 and 0.0635. They are the tails (4/pi) sum_{k odd > N} 1/k^2, taken at 0.
func TestTriangleSupErrors(t *testing.T) {
	for _, tc := range []struct {
		N    int
		want float64
	}{{1, 0.2976}, {5, 0.1052}, {10, 0.0635}} {
		sup := 0.0
		for i := 0; i <= 20000; i++ {
			theta := -math.Pi + 2*math.Pi*float64(i)/20000
			e := math.Abs(Triangle(theta) - real(PartialSum(TriangleCoeff, tc.N, theta)))
			sup = math.Max(sup, e)
		}
		tail := math.Pi * math.Pi / 8
		for k := 1; k <= tc.N; k += 2 {
			tail -= 1 / float64(k*k)
		}
		tail *= 4 / math.Pi
		if math.Abs(sup-tail) > 1e-12 || round(sup, 4) != tc.want {
			t.Errorf("N = %d: sup error %.6f, tail %.6f, want %.4f", tc.N, sup, tail, tc.want)
		}
		t.Logf("N = %d: sup error %.6f", tc.N, sup)
	}
}

// pi^2/8 = 1.2337 is the sum of 1/k^2 over odd k, and pi^4/96 = 1.01468 that
// of 1/k^4. Parseval for the triangle wave: pi^2/4 + sum_{n != 0} |c_n|^2 =
// (1/2 pi) int theta^2 = pi^2/3.
func TestOddSums(t *testing.T) {
	s2, s4 := 0.0, 0.0
	for k := 1; k <= 2000001; k += 2 {
		s2 += 1 / float64(k) / float64(k)
		s4 += 1 / math.Pow(float64(k), 4)
	}
	if math.Abs(s2-math.Pi*math.Pi/8) > 1e-6 || round(math.Pi*math.Pi/8, 4) != 1.2337 {
		t.Errorf("sum 1/k^2 over odd k = %.8f, pi^2/8 = %.8f", s2, math.Pi*math.Pi/8)
	}
	if math.Abs(s4-math.Pow(math.Pi, 4)/96) > 1e-12 || round(math.Pow(math.Pi, 4)/96, 5) != 1.01468 {
		t.Errorf("sum 1/k^4 over odd k = %.12f, pi^4/96 = %.12f", s4, math.Pow(math.Pi, 4)/96)
	}
	p := real(TriangleCoeff(0)) * real(TriangleCoeff(0))
	for n := 1; n <= 200001; n++ {
		c := cmplx.Abs(TriangleCoeff(n))
		p += 2 * c * c
	}
	if math.Abs(p-math.Pi*math.Pi/3) > 1e-12 {
		t.Errorf("Parseval: %.12f, want pi^2/3 = %.12f", p, math.Pi*math.Pi/3)
	}
	// pi^2/6 = (4/3) pi^2/8
	if math.Abs(4.0/3*math.Pi*math.Pi/8-math.Pi*math.Pi/6) > 1e-15 {
		t.Error("4/3 pi^2/8 != pi^2/6")
	}
}

// The Poisson kernel P_r(theta) = (1 - r^2)/(1 - 2r cos theta + r^2) has the
// coefficients r^|n|, and its peak P_r(0) = (1 + r)/(1 - r) is 3, 9, 39 for
// r = 0.5, 0.8, 0.95.
func TestPoissonCoefficients(t *testing.T) {
	for _, tc := range []struct{ r, peak float64 }{{0.5, 3}, {0.8, 9}, {0.95, 39}} {
		r := tc.r
		P := func(theta float64) float64 { return (1 - r*r) / (1 - 2*r*math.Cos(theta) + r*r) }
		if math.Abs(P(0)-tc.peak) > 1e-12 {
			t.Errorf("P_%v(0) = %v, want %v", r, P(0), tc.peak)
		}
		c := Coefficients(P, 1024, 10)
		for n := -10; n <= 10; n++ {
			want := math.Pow(r, math.Abs(float64(n)))
			if cmplx.Abs(c[n+10]-complex(want, 0)) > 1e-9 {
				t.Errorf("r = %v: c_%d = %v, want %v", r, n, c[n+10], want)
			}
		}
		// the mean of P_r is c_0 = 1
		if math.Abs(real(c[10])-1) > 1e-12 {
			t.Errorf("r = %v: c_0 = %v", r, c[10])
		}
	}
}

// The closed form: sum_{k >= 1} cos(kx)/k^2 = pi^2/6 - pi x/2 + x^2/4 on
// [0, 2 pi]. Its coefficients are 1/(2 n^2) and 0 at n = 0; the sum of the
// first K terms is within sum_{k > K} 1/k^2 < 1/K of it. The band of N3 for
// n = 2 has half width t_2 = pi^2/6 - 5/4 = 0.395.
func TestCosineSeries(t *testing.T) {
	g := func(x float64) float64 {
		x = math.Mod(x, 2*math.Pi)
		if x < 0 {
			x += 2 * math.Pi
		}
		return math.Pi*math.Pi/6 - math.Pi*x/2 + x*x/4
	}
	c := Coefficients(g, 4096, 6)
	for n := -6; n <= 6; n++ {
		want := 0.0
		if n != 0 {
			want = 1 / (2 * float64(n*n))
		}
		if cmplx.Abs(c[n+6]-complex(want, 0)) > 1e-6 {
			t.Errorf("c_%d = %v, want %v", n, c[n+6], want)
		}
	}
	const K = 1000
	for i := 0; i <= 200; i++ {
		x := 2 * math.Pi * float64(i) / 200
		s := 0.0
		for k := 1; k <= K; k++ {
			s += math.Cos(float64(k)*x) / float64(k*k)
		}
		if math.Abs(s-g(x)) > 1.0/K || (i > 0 && i < 200 && math.Abs(s-(math.Pi*math.Pi/6-math.Pi*x/2+x*x/4)) > 1.0/K) {
			t.Errorf("x = %v: sum %v, closed form %v", x, s, g(x))
		}
	}
	if round(math.Pi*math.Pi/6-1.25, 3) != 0.395 {
		t.Errorf("t_2 = %v", math.Pi*math.Pi/6-1.25)
	}
}

// The step function f = 1 on |theta| < pi/2 (and 0 elsewhere on the circle)
// convolved with the hat h(theta) = (2 pi/delta)(1 - |theta|/delta)_+, delta
// = 0.5: the result is 1 at 0, 1/2 at pi/2 and 1/8 at pi/2 + delta/2, and its
// coefficients are the products of those of f and h.
func TestConvolution(t *testing.T) {
	const M, delta = 1024, 0.5
	step := func(theta float64) float64 {
		t := math.Mod(theta+math.Pi, 2*math.Pi)
		if t < 0 {
			t += 2 * math.Pi
		}
		if math.Abs(t-math.Pi) < math.Pi/2 {
			return 1
		}
		return 0
	}
	hat := func(theta float64) float64 {
		t := math.Mod(theta+math.Pi, 2*math.Pi)
		if t < 0 {
			t += 2 * math.Pi
		}
		return 2 * math.Pi / delta * math.Max(0, 1-math.Abs(t-math.Pi)/delta)
	}
	h := Convolve(step, hat, M)
	at := func(theta float64) float64 { return h[int(math.Round(theta/(2*math.Pi)*M))%M] }
	if math.Abs(at(0)-1) > 1e-4 || math.Abs(at(math.Pi/2)-0.5) > 0.01 || math.Abs(at(math.Pi/2+delta/2)-0.125) > 0.01 {
		t.Errorf("f*h at 0, pi/2, pi/2 + delta/2: %v %v %v", at(0), at(math.Pi/2), at(math.Pi/2+delta/2))
	}
	hf := func(theta float64) float64 { return h[int(math.Round(theta/(2*math.Pi)*M))%M] }
	a, b, ab := Coefficients(step, M, 5), Coefficients(hat, M, 5), Coefficients(hf, M, 5)
	for n := 0; n <= 10; n++ {
		if cmplx.Abs(ab[n]-a[n]*b[n]) > 1e-9 {
			t.Errorf("n = %d: c(f*h) = %v, c(f) c(h) = %v", n-5, ab[n], a[n]*b[n])
		}
	}
	// the mean of h is 1
	if math.Abs(real(b[5])-1) > 1e-4 {
		t.Errorf("mean of the hat = %v", b[5])
	}
}

// The Riemann-Lebesgue figure: (1/2 pi) int_{-pi}^{pi} e^{theta/2} cos(n theta)
// d theta = (-1)^n (sinh(pi/2)/pi) (1/2)/(1/4 + n^2): -0.2930, -0.01451 and
// 0.000915 for n = 1, 5, 20. The coefficients of e^{a theta} are
// (-1)^n sinh(a pi)/(pi (a - i n)).
func TestRiemannLebesgue(t *testing.T) {
	const K = 200000
	for _, tc := range []struct {
		n    int
		want float64
		d    int
	}{{1, -0.2930, 4}, {5, -0.01451, 5}, {20, 0.000915, 6}} {
		s := 0.0
		for i := 0; i < K; i++ {
			theta := -math.Pi + (float64(i)+0.5)*2*math.Pi/K
			s += math.Exp(theta/2) * math.Cos(float64(tc.n)*theta)
		}
		s /= K
		sign := 1.0
		if tc.n%2 == 1 {
			sign = -1
		}
		exact := sign * math.Sinh(math.Pi/2) / math.Pi * 0.5 / (0.25 + float64(tc.n*tc.n))
		if math.Abs(s-exact) > 1e-8 || round(exact, tc.d) != tc.want {
			t.Errorf("n = %d: %v, exact %v, want %v", tc.n, s, exact, tc.want)
		}
	}
	for _, a := range []float64{0.5, 1, -2} {
		for n := -3; n <= 3; n++ {
			var s complex128
			for i := 0; i < K; i++ {
				theta := -math.Pi + (float64(i)+0.5)*2*math.Pi/K
				s += complex(math.Exp(a*theta), 0) * cmplx.Rect(1, -float64(n)*theta)
			}
			s /= K
			sign := 1.0
			if n%2 != 0 {
				sign = -1
			}
			exact := complex(sign*math.Sinh(a*math.Pi)/math.Pi, 0) / complex(a, -float64(n))
			if cmplx.Abs(s-exact) > 1e-6 {
				t.Errorf("a = %v, n = %d: %v, exact %v", a, n, s, exact)
			}
		}
	}
}

// The sawtooth x on (-pi, pi) has c_n = (-1)^n i/n; its series
// 2 sum (-1)^(n+1) sin(nx)/n at pi/2 is 2(1 - 1/3 + 1/5 - ...) = pi/2.
func TestSawtooth(t *testing.T) {
	c := func(n int) complex128 {
		if n == 0 {
			return 0
		}
		s := 1.0
		if n%2 != 0 {
			s = -1
		}
		return complex(0, s/float64(n))
	}
	saw := func(x float64) float64 {
		t := math.Mod(x+math.Pi, 2*math.Pi)
		if t < 0 {
			t += 2 * math.Pi
		}
		if t == 0 {
			return 0
		}
		return t - math.Pi
	}
	d := Coefficients(saw, 8192, 4)
	for n := -4; n <= 4; n++ {
		if cmplx.Abs(d[n+4]-c(n)) > 1e-3 {
			t.Errorf("sawtooth c_%d = %v, want %v", n, d[n+4], c(n))
		}
	}
	v := real(PartialSum(c, 100000, math.Pi/2))
	if math.Abs(v-math.Pi/2) > 1e-4 {
		t.Errorf("S_N(pi/2) = %v, want pi/2", v)
	}
}

// The bound |c_n| <= V/(pi |n|) for a function of bounded variation V on
// [-pi, pi] is an equality for the sign function (V = 2) at odd n.
func TestBoundedVariation(t *testing.T) {
	c := Coefficients(Square, 4096, 7)
	for n := 1; n <= 7; n += 2 {
		if math.Abs(cmplx.Abs(c[n+7])-2/(math.Pi*float64(n))) > 1e-5 {
			t.Errorf("|c_%d| = %v, want 2/(pi n)", n, cmplx.Abs(c[n+7]))
		}
	}
	// |sin theta|: V = 4 on [-pi, pi], c_n = -2/(pi (n^2 - 1)) for even n
	s := Coefficients(func(x float64) float64 { return math.Abs(math.Sin(x)) }, 4096, 8)
	for n := -8; n <= 8; n++ {
		want := 0.0
		if n%2 == 0 {
			want = -2 / (math.Pi * float64(n*n-1))
		}
		if cmplx.Abs(s[n+8]-complex(want, 0)) > 1e-6 {
			t.Errorf("|sin| c_%d = %v, want %v", n, s[n+8], want)
		}
		if n != 0 && cmplx.Abs(s[n+8]) > 4/(math.Pi*math.Abs(float64(n))) {
			t.Errorf("|sin| c_%d breaks the bound", n)
		}
	}
}
