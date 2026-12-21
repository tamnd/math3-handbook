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

// quad returns (1/2 pi) int_{-pi}^{pi} f(theta) exp(-i n theta) d theta by the
// midpoint rule with K points.
func quad(f func(float64) float64, n, K int) complex128 {
	var s complex128
	for i := 0; i < K; i++ {
		theta := -math.Pi + (float64(i)+0.5)*2*math.Pi/float64(K)
		s += complex(f(theta), 0) * cmplx.Rect(1, -float64(n)*theta)
	}
	return s / complex(float64(K), 0)
}

// sign returns (-1)^n.
func sign(n int) float64 {
	if n%2 != 0 {
		return -1
	}
	return 1
}

// The answers to the checks of Sections 1.1 to 1.7.
func TestCheckAnswers(t *testing.T) {
	const K = 200000
	// chk:fser-examples: 3 + 2 cos - sin 2 theta has c_0 = 3, c_{+-1} = 1, c_{+-2} = +-i/2.
	P := Coefficients(func(x float64) float64 { return 3 + 2*math.Cos(x) - math.Sin(2*x) }, 64, 3)
	for n, want := range map[int]complex128{-3: 0, -2: complex(0, -0.5), -1: 1, 0: 3, 1: 1, 2: complex(0, 0.5), 3: 0} {
		if cmplx.Abs(P[n+3]-want) > 1e-12 {
			t.Errorf("P: c_%d = %v, want %v", n, P[n+3], want)
		}
	}
	// chk:fser-circle: |theta| has norms pi/2 and pi/sqrt 3, and the square
	// wave has ||f(. - a) - f||_1 = 2a/pi.
	sq := func(x float64) float64 { return Triangle(x) * Triangle(x) }
	if math.Abs(real(quad(Triangle, 0, K))-math.Pi/2) > 1e-9 || math.Abs(real(quad(sq, 0, K))-math.Pi*math.Pi/3) > 1e-9 {
		t.Errorf("norms of |theta|: %v %v", quad(Triangle, 0, K), quad(sq, 0, K))
	}
	for _, a := range []float64{0.3, 1, 2.5} {
		d := quad(func(x float64) float64 { return math.Abs(Square(x-a) - Square(x)) }, 0, K)
		if math.Abs(real(d)-2*a/math.Pi) > 1e-4 {
			t.Errorf("a = %v: ||f(. - a) - f||_1 = %v, want %v", a, real(d), 2*a/math.Pi)
		}
	}
	// chk:fser-coefficients: theta on (0, 2 pi) has c_0 = pi and c_n = i/n;
	// theta^2 on [-pi, pi] has c_0 = pi^2/3 and c_n = 2 (-1)^n/n^2.
	w := func(x float64) float64 { return math.Mod(x+2*math.Pi, 2*math.Pi) }
	for n := -5; n <= 5; n++ {
		ww, w2 := complex(math.Pi, 0), complex(math.Pi*math.Pi/3, 0)
		if n != 0 {
			ww, w2 = complex(0, 1/float64(n)), complex(2*sign(n)/float64(n*n), 0)
		}
		if c := quad(w, n, K); cmplx.Abs(c-ww) > 1e-4 {
			t.Errorf("theta on (0, 2 pi): c_%d = %v, want %v", n, c, ww)
		}
		if c := quad(sq, n, K); cmplx.Abs(c-w2) > 1e-9 {
			t.Errorf("theta^2: c_%d = %v, want %v", n, c, w2)
		}
	}
	// chk:fser-decay: theta (pi^2 - theta^2) has c_n = 6 (-1)^n i/n^3.
	cub := func(x float64) float64 { return x * (math.Pi*math.Pi - x*x) }
	for n := -5; n <= 5; n++ {
		want := complex(0, 0)
		if n != 0 {
			want = complex(0, 6*sign(n)/float64(n*n*n))
		}
		if c := quad(cub, n, K); cmplx.Abs(c-want) > 1e-9 {
			t.Errorf("theta (pi^2 - theta^2): c_%d = %v, want %v", n, c, want)
		}
	}
	// chk:fser-riemann-lebesgue: the indicator of [0, pi/2] has c_0 = 1/4 and
	// c_n = (1 - exp(-i n pi/2))/(2 pi i n), of size at most 1/(pi |n|); and
	// |theta|^(-1/2) has norm 2/sqrt(pi) = 1.12838.
	ind := func(x float64) float64 {
		if x >= 0 && x <= math.Pi/2 {
			return 1
		}
		return 0
	}
	for n := -6; n <= 6; n++ {
		want := complex(0.25, 0)
		if n != 0 {
			want = (1 - cmplx.Rect(1, -float64(n)*math.Pi/2)) / complex(0, 2*math.Pi*float64(n))
			if cmplx.Abs(want) > 1/(math.Pi*math.Abs(float64(n)))+1e-15 {
				t.Errorf("indicator: |c_%d| = %v > 1/(pi |n|)", n, cmplx.Abs(want))
			}
		}
		if c := quad(ind, n, K); cmplx.Abs(c-want) > 1e-4 {
			t.Errorf("indicator: c_%d = %v, want %v", n, c, want)
		}
	}
	// int_0^pi theta^(-1/2) d theta = int_0^sqrt(pi) 2 du, so the norm is
	// 2 (2 sqrt pi)/(2 pi).
	if round(2/math.Sqrt(math.Pi), 5) != 1.12838 {
		t.Errorf("2/sqrt(pi) = %v", 2/math.Sqrt(math.Pi))
	}
	// chk:fser-convolution: f * f = (2/pi)|theta| - 1 for the square wave.
	const M = 1024
	ff := Convolve(Square, Square, M)
	for j := 0; j < M; j++ {
		theta := 2 * math.Pi * float64(j) / M
		if math.Abs(ff[j]-(2/math.Pi*Triangle(theta)-1)) > 3.0/M {
			t.Errorf("f * f at %v: %v, want %v", theta, ff[j], 2/math.Pi*Triangle(theta)-1)
		}
	}
	// chk:fser-partial-sums: sum (-1)^(k+1)/k^2 = pi^2/12.
	s := 0.0
	for k := 1000000; k >= 1; k-- {
		s += -sign(k) / float64(k) / float64(k)
	}
	if math.Abs(s-math.Pi*math.Pi/12) > 1e-11 {
		t.Errorf("sum (-1)^(k+1)/k^2 = %v, want %v", s, math.Pi*math.Pi/12)
	}
}

// exr:fser-de-moivre: cos^2 has 1/2 at 0 and 1/4 at +-2; sin^3 has i/8, -3i/8,
// 3i/8 and -i/8 at 3, 1, -1 and -3, and equals (3 sin - sin 3 theta)/4.
func TestDeMoivre(t *testing.T) {
	c2 := Coefficients(func(x float64) float64 { return math.Cos(x) * math.Cos(x) }, 64, 4)
	s3 := Coefficients(func(x float64) float64 { return math.Pow(math.Sin(x), 3) }, 64, 4)
	want2 := map[int]complex128{-2: 0.25, 0: 0.5, 2: 0.25}
	want3 := map[int]complex128{-3: complex(0, -0.125), -1: complex(0, 0.375), 1: complex(0, -0.375), 3: complex(0, 0.125)}
	for n := -4; n <= 4; n++ {
		if cmplx.Abs(c2[n+4]-want2[n]) > 1e-12 || cmplx.Abs(s3[n+4]-want3[n]) > 1e-12 {
			t.Errorf("n = %d: cos^2 %v, sin^3 %v", n, c2[n+4], s3[n+4])
		}
	}
	for i := 0; i < 100; i++ {
		x := 2 * math.Pi * float64(i) / 100
		if math.Abs(math.Pow(math.Sin(x), 3)-(3*math.Sin(x)-math.Sin(3*x))/4) > 1e-14 {
			t.Errorf("sin^3 at %v", x)
		}
	}
}

// exr:fser-pulse: the pulse on [-a, a] has a/pi at 0 and sin(n a)/(pi n); the
// translate by pi/2 of the pulse with a = pi/2, doubled, gives -2i/(pi n) at
// odd n and 0 at even n != 0.
func TestPulse(t *testing.T) {
	for _, a := range []float64{1, math.Pi / 2, 2.5} {
		p := func(x float64) float64 {
			if math.Abs(x) <= a {
				return 1
			}
			return 0
		}
		for n := -6; n <= 6; n++ {
			want := a / math.Pi
			if n != 0 {
				want = math.Sin(float64(n)*a) / (math.Pi * float64(n))
			}
			if c := quad(p, n, 200000); cmplx.Abs(c-complex(want, 0)) > 1e-4 {
				t.Errorf("a = %v: c_%d = %v, want %v", a, n, c, want)
			}
		}
	}
	for n := 1; n <= 20; n++ {
		c := 2 * cmplx.Rect(1, -float64(n)*math.Pi/2) * complex(math.Sin(float64(n)*math.Pi/2)/(math.Pi*float64(n)), 0)
		want := complex(0, 0)
		if n%2 == 1 {
			want = complex(0, -2/(math.Pi*float64(n)))
		}
		if cmplx.Abs(c-want) > 1e-15 {
			t.Errorf("square from pulse: c_%d = %v, want %v", n, c, want)
		}
	}
}

// exr:fser-exponential: the formula of part 1 satisfies the jump relation
// 2 pi c_n (i n - a) = -2 (-1)^n sinh(a pi), and n |c_n| tends to
// sinh(|a| pi)/pi.
func TestExponentialJump(t *testing.T) {
	for _, a := range []float64{0.5, 1, -2} {
		c := func(n int) complex128 {
			return complex(sign(n)*math.Sinh(a*math.Pi)/math.Pi, 0) / complex(a, -float64(n))
		}
		for n := -50; n <= 50; n++ {
			lhs := 2 * math.Pi * c(n) * complex(-a, float64(n))
			if cmplx.Abs(lhs-complex(-2*sign(n)*math.Sinh(a*math.Pi), 0)) > 1e-9 {
				t.Errorf("a = %v, n = %d: jump relation %v", a, n, lhs)
			}
			if math.Abs(cmplx.Abs(c(n))-math.Sinh(math.Abs(a)*math.Pi)/(math.Pi*math.Hypot(a, float64(n)))) > 1e-12 {
				t.Errorf("a = %v, n = %d: |c_n| = %v", a, n, cmplx.Abs(c(n)))
			}
		}
		n := 1000000
		if math.Abs(float64(n)*cmplx.Abs(c(n))-math.Sinh(math.Abs(a)*math.Pi)/math.Pi) > 1e-5 {
			t.Errorf("a = %v: n |c_n| = %v", a, float64(n)*cmplx.Abs(c(n)))
		}
	}
}

// exr:fser-abs-sine: |sin theta| = 2/pi - (4/pi) sum cos(2 m theta)/(4m^2 - 1)
// uniformly, with sup error the tail 2/(pi (2M + 1)) at theta = 0; and
// sum_{m <= M} 1/(4m^2 - 1) = (1 - 1/(2M + 1))/2, which tends to 1/2.
func TestAbsSineSeries(t *testing.T) {
	for _, M := range []int{1, 10, 100} {
		sup, at := 0.0, 0.0
		for i := 0; i <= 4000; i++ {
			x := -math.Pi + 2*math.Pi*float64(i)/4000
			s := 2 / math.Pi
			for m := 1; m <= M; m++ {
				s -= 4 / math.Pi * math.Cos(2*float64(m)*x) / float64(4*m*m-1)
			}
			if e := math.Abs(s - math.Abs(math.Sin(x))); e > sup {
				sup, at = e, x
			}
		}
		tail := 2 / (math.Pi * float64(2*M+1))
		if math.Abs(sup-tail) > 1e-12 || math.Abs(math.Sin(at)) > 1e-12 {
			t.Errorf("M = %d: sup error %v at %v, tail %v", M, sup, at, tail)
		}
		p := 0.0
		for m := 1; m <= M; m++ {
			p += 1 / float64(4*m*m-1)
		}
		if math.Abs(p-0.5*(1-1/float64(2*M+1))) > 1e-14 {
			t.Errorf("M = %d: partial sum %v", M, p)
		}
	}
	p := 0.0
	for m := 1000000; m >= 1; m-- {
		p += 1 / (4*float64(m)*float64(m) - 1)
	}
	if math.Abs(p-0.5) > 1e-6 {
		t.Errorf("sum 1/(4m^2 - 1) = %v, want 1/2", p)
	}
}

// exr:fser-sine-cubes: sum sin(kx)/k^3 = pi^2 x/6 - pi x^2/4 + x^3/12 on
// [0, 2 pi], 0 at pi, and pi^3/32 = 0.9689 at pi/2, which is
// 1 - 1/3^3 + 1/5^3 - ...
func TestSineCubes(t *testing.T) {
	F := func(x float64) float64 { return math.Pi*math.Pi*x/6 - math.Pi*x*x/4 + x*x*x/12 }
	const K = 2000
	for i := 0; i <= 400; i++ {
		x := 2 * math.Pi * float64(i) / 400
		s := 0.0
		for k := 1; k <= K; k++ {
			s += math.Sin(float64(k)*x) / math.Pow(float64(k), 3)
		}
		if math.Abs(s-F(x)) > 1/(2.0*K*K) {
			t.Errorf("x = %v: sum %v, closed form %v", x, s, F(x))
		}
	}
	if math.Abs(F(math.Pi)) > 1e-12 || math.Abs(F(math.Pi/2)-math.Pow(math.Pi, 3)/32) > 1e-12 {
		t.Errorf("F(pi) = %v, F(pi/2) = %v", F(math.Pi), F(math.Pi/2))
	}
	s := 0.0
	for m := 100000; m >= 0; m-- {
		s += sign(m) / math.Pow(float64(2*m+1), 3)
	}
	if math.Abs(s-math.Pow(math.Pi, 3)/32) > 1e-12 || round(math.Pow(math.Pi, 3)/32, 4) != 0.9689 {
		t.Errorf("1 - 1/27 + 1/125 - ... = %v, pi^3/32 = %v", s, math.Pow(math.Pi, 3)/32)
	}
}

// exr:fser-odd-fourth: g = pi^2/6 - pi x/2 + x^2/4 has ||g||_2^2 = pi^4/180,
// so sum 1/n^4 = pi^4/90 = 1.0823232 and the odd terms give pi^4/96.
func TestOddFourth(t *testing.T) {
	g := func(x float64) float64 {
		x = math.Mod(x+2*math.Pi, 2*math.Pi)
		return math.Pi*math.Pi/6 - math.Pi*x/2 + x*x/4
	}
	n2 := real(quad(func(x float64) float64 { return g(x) * g(x) }, 0, 200000))
	if math.Abs(n2-math.Pow(math.Pi, 4)/180) > 1e-9 {
		t.Errorf("||g||_2^2 = %v, want pi^4/180 = %v", n2, math.Pow(math.Pi, 4)/180)
	}
	if math.Abs(2*math.Pow(math.Pi, 5)*(1.0/80-1.0/72+1.0/144)-2*math.Pow(math.Pi, 5)/180) > 1e-12 {
		t.Error("1/80 - 1/72 + 1/144 != 1/180")
	}
	z4, p := 0.0, 0.0
	for n := 100000; n >= 1; n-- {
		z4 += 1 / math.Pow(float64(n), 4)
		p += 2 / (4 * math.Pow(float64(n), 4)) // the terms at +-n of Parseval
	}
	if math.Abs(z4-math.Pow(math.Pi, 4)/90) > 1e-14 || round(math.Pow(math.Pi, 4)/90, 7) != 1.0823232 {
		t.Errorf("zeta(4) = %v, pi^4/90 = %v", z4, math.Pow(math.Pi, 4)/90)
	}
	if math.Abs(p-n2) > 1e-9 {
		t.Errorf("Parseval: %v, ||g||^2 = %v", p, n2)
	}
	if math.Abs(15.0/16*math.Pow(math.Pi, 4)/90-math.Pow(math.Pi, 4)/96) > 1e-14 {
		t.Error("15/16 pi^4/90 != pi^4/96")
	}
}

// exr:fser-poisson-convolution: P_r * P_s = P_{rs}.
func TestPoissonConvolution(t *testing.T) {
	P := func(r float64) func(float64) float64 {
		return func(x float64) float64 { return (1 - r*r) / (1 - 2*r*math.Cos(x) + r*r) }
	}
	const M = 512 // the aliased terms are about M (rs)^(M/2)
	for _, rs := range [][2]float64{{0.5, 0.8}, {0.3, 0.9}, {0.9, 0.9}} {
		h := Convolve(P(rs[0]), P(rs[1]), M)
		for j := 0; j < M; j++ {
			x := 2 * math.Pi * float64(j) / M
			if math.Abs(h[j]-P(rs[0]*rs[1])(x)) > 1e-9 {
				t.Errorf("r, s = %v: P_r * P_s at %v = %v, P_rs = %v", rs, x, h[j], P(rs[0]*rs[1])(x))
			}
		}
	}
}

// exr:fser-heat-ring: for the square wave (||f||_1 = 1, mean 0) the solution
// u = (4/pi) sum_{k odd} exp(-k^2 t) sin(k theta)/k has |u| <= 2 e^(-t)/(1 -
// e^(-t)). Fourier's first series cos y - cos 3y/3 + cos 5y/5 - ... is pi/4
// for |y| < pi/2, -pi/4 for pi/2 < |y| <= pi, and 0 at pi/2.
func TestHeatRing(t *testing.T) {
	for _, tt := range []float64{0.1, 0.5, 1, 2, 4} {
		bound := 2 * math.Exp(-tt) / (1 - math.Exp(-tt))
		for i := 0; i <= 1000; i++ {
			x := 2 * math.Pi * float64(i) / 1000
			u := 0.0
			for k := 1; k <= 99; k += 2 {
				u += 4 / math.Pi * math.Exp(-float64(k*k)*tt) * math.Sin(float64(k)*x) / float64(k)
			}
			if math.Abs(u) > bound {
				t.Errorf("t = %v, theta = %v: |u| = %v > %v", tt, x, math.Abs(u), bound)
			}
		}
	}
	for _, tc := range []struct{ y, want float64 }{
		{0, math.Pi / 4}, {math.Pi / 3, math.Pi / 4}, {-1.2, math.Pi / 4},
		{2 * math.Pi / 3, -math.Pi / 4}, {math.Pi, -math.Pi / 4}, {math.Pi / 2, 0},
	} {
		s := 0.0
		for m := 2000000; m >= 0; m-- {
			s += sign(m) * math.Cos(float64(2*m+1)*tc.y) / float64(2*m+1)
		}
		if math.Abs(s-tc.want) > 1e-5 {
			t.Errorf("y = %v: %v, want %v", tc.y, s, tc.want)
		}
	}
	// sin(k y + k pi/2) = (-1)^m cos(k y) for k = 2m + 1
	for m := 0; m < 10; m++ {
		k := float64(2*m + 1)
		for _, y := range []float64{0.3, 1.7, -2.9} {
			if math.Abs(math.Sin(k*y+k*math.Pi/2)-sign(m)*math.Cos(k*y)) > 1e-12 {
				t.Errorf("k = %v, y = %v", k, y)
			}
		}
	}
}

// exr:fser-riemann-lebesgue-translation: 2 c_n(f) is the coefficient of
// f - f(. - pi/n), and a Lipschitz function with constant C has
// |c_n| <= (C/2) pi/|n|, here for |theta| and |sin theta| with C = 1.
func TestTranslationBound(t *testing.T) {
	f := func(x float64) float64 { return math.Exp(math.Cos(x)) + math.Sin(2*x) }
	for n := 1; n <= 8; n++ {
		a := Coefficients(f, 256, n)
		d := Coefficients(func(x float64) float64 { return f(x) - f(x-math.Pi/float64(n)) }, 256, n)
		if cmplx.Abs(2*a[2*n]-d[2*n]) > 1e-12 {
			t.Errorf("n = %d: 2 c_n = %v, c_n of the difference = %v", n, 2*a[2*n], d[2*n])
		}
	}
	for n := 1; n <= 50; n++ {
		b := math.Pi / (2 * float64(n))
		tri := cmplx.Abs(TriangleCoeff(n))
		abs := 0.0
		if n%2 == 0 {
			abs = 2 / (math.Pi * float64(n*n-1))
		}
		if tri > b || abs > b {
			t.Errorf("n = %d: |c_n| = %v, %v > %v", n, tri, abs, b)
		}
	}
}
