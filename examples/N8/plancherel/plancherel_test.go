package plancherel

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

// want fails unless x rounds to w at d decimals.
func want(t *testing.T, name string, x float64, d int, w float64) {
	t.Helper()
	if round(x, d) != w {
		t.Errorf("%s = %.*f, want %.*f", name, d+3, x, d, w)
	}
}

// sinc2 is (sin(pi x)/(pi x))^2.
func sinc2(x float64) float64 {
	s := Sinc(x)
	return s * s
}

// Section 6.1 and fig:plch-opening: the integral of |s| over [-R, R] is
// 2.1057, 3.0389, 3.9721 for R = 10, 100, 1000, and (4/pi^2) ln 10 = 0.9332.
// The integral of s^2 over [-4, 4] is 0.9747.
func TestSincIntegrals(t *testing.T) {
	for i, r := range []float64{10, 100, 1000} {
		v := 2 * Simpson(func(x float64) float64 { return math.Abs(Sinc(x)) }, 0, r, int(r)*400)
		want(t, "int |s|", v, 4, []float64{2.1057, 3.0389, 3.9721}[i])
	}
	want(t, "(4/pi^2) ln 10", 4/(math.Pi*math.Pi)*math.Log(10), 4, 0.9332)
	want(t, "int_{-4}^{4} s^2", 2*Simpson(sinc2, 0, 4, 8000), 4, 0.9747)
	want(t, "s_8(0)", TruncatedSinc(8, 0), 4, 0.9747)
}

// Section 6.1, fig:plch-truncation and Section 6.3: ||s_R^ - chi||_2 is
// 0.2237, 0.1125, 0.0563 for R = 2, 8, 32, against (pi^2 R)^(-1/2) =
// 0.2251, 0.1125, 0.0563. For R = 8 the peak of s_8^ on [0, 1] is 1.0962 at
// xi = 0.4375; the limit of the peaks is 1/2 + Si(pi)/pi = 1.0895.
func TestTruncation(t *testing.T) {
	exact := []float64{0.2237, 0.1125, 0.0563}
	approx := []float64{0.2251, 0.1125, 0.0563}
	for i, r := range []float64{2, 8, 32} {
		// ||s - s_R||^2 = 1 - int_{-R}^{R} s^2, which equals ||s_R^ - chi||^2.
		d2 := 1 - 2*Simpson(sinc2, 0, r, int(r)*2000)
		want(t, "distance", math.Sqrt(d2), 4, exact[i])
		want(t, "approximation", 1/(math.Pi*math.Sqrt(r)), 4, approx[i])
		// The same distance from @eq:plch-truncated, with Si from a table at
		// the step delta = pi/1000 and xi_j = j/(2000 R), so that
		// s_R^(xi_j) = (Si(pi R + j delta) + Si(pi R - j delta))/pi.
		k0 := 1000 * int(r)
		si := siTable(11*k0, math.Pi/1000)
		sr := func(j int) float64 { return (si[k0+j] + float64(sign(k0-j))*si[abs(k0-j)]) / math.Pi }
		simp := func(lo, hi int, f func(int) float64) float64 {
			v := f(lo) + f(hi)
			for j := lo + 1; j < hi; j++ {
				v += float64(2+2*((j-lo)%2)) * f(j)
			}
			return v / (2000 * r) / 3
		}
		in := simp(0, k0, func(j int) float64 { v := sr(j) - 1; return v * v })
		out := simp(k0, 10*k0, func(j int) float64 { v := sr(j); return v * v })
		if g := 2 * (in + out); math.Abs(g-d2) > 1e-5 {
			t.Errorf("R = %v: ||s_R^ - chi||^2 = %.7f, ||s - s_R||^2 = %.7f", r, g, d2)
		}
	}
	best, at := -1.0, 0.0
	for i := 0; i <= 20000; i++ {
		xi := float64(i) / 20000
		if v := TruncatedSinc(8, xi); v > best {
			best, at = v, xi
		}
	}
	want(t, "peak for R = 8", best, 4, 1.0962)
	want(t, "place of the peak", at, 4, 0.4375)
	want(t, "1/2 + Si(pi)/pi", 0.5+Si(math.Pi)/math.Pi, 4, 1.0895)
}

// Section 6.1, Section 6.5 and exr:plch-exp-norms: alg:plch-check for
// e^{-|x|} with A = 30, M = 30000, B = 10, K = 2000 gives N^/4 = 0.25000;
// the tail 1/(6 pi^4 B^3) is 1.7e-6 for B = 10. For the triangle with
// A = 1, M = 4000, B = 50, K = 10000, pi N^ = 2.094395, and 2 pi/3 = 2.0943951.
func TestCheck(t *testing.T) {
	nf, nh := Check(func(x float64) float64 { return math.Exp(-math.Abs(x)) }, 30, 30000, 10, 2000)
	if math.Abs(nf*nf-1) > 1e-5 {
		t.Errorf("||f||^2 = %.8f, want 1", nf*nf)
	}
	want(t, "N^/4 for e^{-|x|}", nh*nh/4, 5, 0.25)
	tail := 1 / (6 * math.Pow(math.Pi, 4) * 1000)
	if round(tail, 7) != 1.7e-6 {
		t.Errorf("tail %.3g", tail)
	}
	full := 2 * Simpson(func(x float64) float64 {
		v := 1 + 4*math.Pi*math.Pi*x*x
		return 4 / (v * v)
	}, 10, 2000, 4000000)
	if math.Abs(full-tail) > 0.02*tail {
		t.Errorf("tail by quadrature %.4g, formula %.4g", full, tail)
	}
	_, nh = Check(func(x float64) float64 { return math.Max(1-math.Abs(x), 0) }, 1, 4000, 50, 10000)
	want(t, "pi N^ for the triangle", math.Pi*nh*nh, 6, 2.094395)
	want(t, "2 pi/3", 2*math.Pi/3, 7, 2.0943951)
}

// Section 6.4 and chk:plch-hermite: the Hermite polynomials H_0, ..., H_5;
// e_0(0) = 1.1892, e_2(0) = -0.8409, e_4(0) = 0.7282, e_1(0) = e_3(0) = 0.
func TestHermite(t *testing.T) {
	p := HermitePoly(6)
	w := [][]int64{{1}, {0, 2}, {-2, 0, 4}, {0, -12, 0, 8}, {12, 0, -48, 0, 16}, {0, 120, 0, -160, 0, 32}}
	for k := range w {
		for j := range w[k] {
			if p[k][j] != w[k][j] {
				t.Fatalf("H_%d = %v, want %v", k, p[k], w[k])
			}
		}
	}
	e := Hermite(5, 0)
	want(t, "e_0(0)", e[0], 4, 1.1892)
	want(t, "e_2(0)", e[2], 4, -0.8409)
	want(t, "e_4(0)", e[4], 4, 0.7282)
	if math.Abs(e[1]) > 1e-15 || math.Abs(e[3]) > 1e-15 {
		t.Errorf("odd values at 0: %v", e)
	}
	// e_n agrees with H_n(sqrt(2 pi) x) e^{-pi x^2} / ||h_n|| at a point.
	x := 0.37
	y := math.Sqrt(2*math.Pi) * x
	fact := 1.0
	for n := 0; n < 6; n++ {
		if n > 0 {
			fact *= float64(n)
		}
		h, yp := 0.0, 1.0
		for _, c := range p[n] {
			h += float64(c) * yp
			yp *= y
		}
		h *= math.Exp(-math.Pi * x * x)
		norm := math.Sqrt(math.Pow(2, float64(n)-0.5) * fact)
		if math.Abs(Hermite(6, x)[n]-h/norm) > 1e-13 {
			t.Errorf("e_%d(%v) = %.15f, want %.15f", n, x, Hermite(6, x)[n], h/norm)
		}
	}
}

// exr:plch-h3: h_3(x) = 4 sqrt(2 pi) (4 pi x^3 - 3x) e^{-pi x^2} is
// H_3(sqrt(2 pi) x) e^{-pi x^2}, and its transform is i h_3.
func TestH3(t *testing.T) {
	h3 := func(x float64) float64 {
		return 4 * math.Sqrt(2*math.Pi) * (4*math.Pi*x*x*x - 3*x) * math.Exp(-math.Pi*x*x)
	}
	for _, x := range []float64{-1.3, -0.4, 0.25, 0.9, 1.7} {
		y := math.Sqrt(2*math.Pi) * x
		if d := h3(x) - (8*y*y*y-12*y)*math.Exp(-math.Pi*x*x); math.Abs(d) > 1e-12 {
			t.Errorf("h_3(%v): difference %v", x, d)
		}
		g := Transform(h3, x, 8, 4000)
		if d := cmplx.Abs(g - complex(0, h3(x))); d > 1e-12 {
			t.Errorf("F h_3(%v) - i h_3(%v) = %v", x, x, d)
		}
	}
}

// exr:plch-hermite-compute: the matrix of inner products of e_0, ..., e_19 on
// [-10, 10] with the step 0.001 is the identity within 1e-14, and the
// transform of e_5 equals -i e_5 on [-3, 3] within 1e-14.
func TestHermiteCompute(t *testing.T) {
	const n = 20
	h := 0.001
	m := int(math.Round(20 / h))
	var gram [n][n]float64
	for j := 0; j <= m; j++ {
		x := -10 + float64(j)*h
		w := h
		if j == 0 || j == m {
			w = h / 2
		}
		e := Hermite(n, x)
		for a := 0; a < n; a++ {
			for b := 0; b < n; b++ {
				gram[a][b] += w * e[a] * e[b]
			}
		}
	}
	worst := 0.0
	for a := 0; a < n; a++ {
		for b := 0; b < n; b++ {
			d := gram[a][b]
			if a == b {
				d--
			}
			worst = math.Max(worst, math.Abs(d))
		}
	}
	if worst > 1e-14 {
		t.Errorf("Gram matrix off by %.3g", worst)
	}
	e5 := func(x float64) float64 { return Hermite(6, x)[5] }
	worst = 0
	for i := 0; i <= 300; i++ {
		xi := -3 + float64(i)*0.02
		v := Transform(e5, xi, 10, 20000)
		worst = math.Max(worst, cmplx.Abs(v-complex(0, -e5(xi))))
	}
	if worst > 1e-14 {
		t.Errorf("transform of e_5 off by %.3g", worst)
	}
}

// exr:plch-oscillator: minus the second derivative of e_n, plus 4 pi^2 x^2 e_n,
// is 2 pi (2n + 1) e_n for n = 0
// and n = 3, by a central difference.
func TestOscillator(t *testing.T) {
	for _, n := range []int{0, 3} {
		x, d := 0.37, 1e-4
		e := func(x float64) float64 { return Hermite(n+1, x)[n] }
		lhs := -(e(x+d)-2*e(x)+e(x-d))/(d*d) + 4*math.Pi*math.Pi*x*x*e(x)
		if math.Abs(lhs/e(x)-2*math.Pi*float64(2*n+1)) > 1e-4 {
			t.Errorf("n = %d: ratio %.8f", n, lhs/e(x))
		}
	}
}

// eq:plch-sinc-fourth and exr:plch-sinc-cube: the integrals of (sin x/x)^4
// and (sin x/x)^3 are 2 pi/3 and 3 pi/4 = 2.35619449.
func TestSincPowers(t *testing.T) {
	pw := func(k int) func(float64) float64 {
		return func(x float64) float64 {
			if x == 0 {
				return 1
			}
			return math.Pow(math.Sin(x)/x, float64(k))
		}
	}
	c3 := 2 * Simpson(pw(3), 0, 2000, 4000000)
	want(t, "int (sin x/x)^3", c3, 8, 2.35619449)
	want(t, "3 pi/4", 3*math.Pi/4, 8, 2.35619449)
	c4 := 2 * Simpson(pw(4), 0, 2000, 4000000)
	if math.Abs(c4-2*math.Pi/3) > 1e-9 {
		t.Errorf("int (sin x/x)^4 = %.10f", c4)
	}
}

// Section 6.5: for f(x) = e^{-x} on x > 0, the integral of |f^|^2 =
// 1/(1 + 4 pi^2 xi^2) is A_f(0) = 1/2.
func TestAutocorrelation(t *testing.T) {
	v := 2 * Simpson(func(x float64) float64 { return 1 / (1 + 4*math.Pi*math.Pi*x*x) }, 0, 2000, 4000000)
	if math.Abs(v+1/(2*math.Pi*math.Pi*2000)-0.5) > 1e-8 {
		t.Errorf("integral %.10f plus tail, want 1/2", v)
	}
}

// Section 6.6 and fig:plch-hilbert: H of the box on [-1, 1] is
// (1/pi) ln|(x+1)/(x-1)|, with the value ln 3/pi = 0.3497 at 2 and 1/2, and
// with the integral of the square equal to 2.
func TestHilbertBox(t *testing.T) {
	hb := func(x float64) float64 { return math.Log(math.Abs((x+1)/(x-1))) / math.Pi }
	want(t, "H box (2)", hb(2), 4, 0.3497)
	want(t, "H box (1/2)", hb(0.5), 4, 0.3497)
	want(t, "ln 3/pi", math.Log(3)/math.Pi, 4, 0.3497)
	// With x = u on [0, 1) and x = 1/u on (1, oo), and u = 1 - e^{-s},
	// int_0^oo hb^2 = (1/pi^2) int_0^oo L^2 (1 + 1/u^2) e^{-s} ds, where
	// L = ln((1 + u)/(1 - u)) = ln(2 e^s - 1).
	g := func(s float64) float64 {
		u := -math.Expm1(-s)
		l := math.Log(2*math.Exp(s) - 1)
		if s < 1e-6 {
			return 4 * math.Exp(-s) // L/u tends to 2 and L to 0
		}
		return l * l * (1 + 1/(u*u)) * math.Exp(-s)
	}
	tot := 2 * Simpson(g, 0, 60, 600000) / (math.Pi * math.Pi)
	if math.Abs(tot-2) > 1e-6 {
		t.Errorf("||H box||^2 = %.8f, want 2", tot)
	}
	// At x = 3 the kernel integral over [x - 1, x + 1] has no singularity.
	x := 3.0
	pv := Simpson(func(y float64) float64 { return 1 / y }, x-1, x+1, 2000) / math.Pi
	if math.Abs(pv-hb(x)) > 1e-9 {
		t.Errorf("PV at 3: %.10f, want %.10f", pv, hb(x))
	}
}

// Section 6.6 and alg:plch-hilbert: P(x) = 1/(pi (1 + x^2)) has HP = x/(pi (1 + x^2)),
// by the multiplier. The algorithm maps (1 - x^2)/(1 + x^2)^2 to
// 2x/(1 + x^2)^2 within 6.5e-6 for L = 400, N = 16384, and cos 3 theta to
// sin 3 theta within 5e-15.
func TestHilbertAlgorithm(t *testing.T) {
	L, N := 400.0, 16384
	f := make([]float64, N)
	for j := range f {
		x := -L/2 + float64(j)*L/float64(N)
		f[j] = (1 - x*x) / ((1 + x*x) * (1 + x*x))
	}
	hf := Hilbert(f)
	worst := 0.0
	for j := range f {
		x := -L/2 + float64(j)*L/float64(N)
		worst = math.Max(worst, math.Abs(hf[j]-2*x/((1+x*x)*(1+x*x))))
	}
	if worst > 6.5e-6 || round(worst*1e6, 1) != 6.5 {
		t.Errorf("largest error %.4g", worst)
	}
	n := 64
	c := make([]float64, n)
	for j := range c {
		c[j] = math.Cos(3 * 2 * math.Pi * float64(j) / float64(n))
	}
	hc := Hilbert(c)
	worst = 0
	for j := range c {
		worst = math.Max(worst, math.Abs(hc[j]-math.Sin(3*2*math.Pi*float64(j)/float64(n))))
	}
	if worst > 5e-15 {
		t.Errorf("cos 3 theta: largest error %.3g", worst)
	}
	// HP by the multiplier, at a few points, through the integral of the
	// inverse transform of -i sgn(xi) e^{-2 pi |xi|}.
	for _, x := range []float64{-2, 0.5, 3} {
		v := Simpson(func(xi float64) float64 { return 2 * math.Exp(-2*math.Pi*xi) * math.Sin(2*math.Pi*x*xi) }, 0, 20, 200000)
		if math.Abs(v-x/(math.Pi*(1+x*x))) > 1e-9 {
			t.Errorf("HP(%v) = %.10f", x, v)
		}
	}
}

// Section 6.7: ||g||_{4/3} = 0.897735 and ||g||_4 = 0.840896 for
// g = e^{-pi x^2}, with the ratio 0.936687; the chirp ratio for p = 4 is
// 1.0676 at t = 0 and 1.9008, 3.3761, 6.0035 at t = 10, 100, 1000.
func TestLp(t *testing.T) {
	want(t, "||g||_{4/3}", GaussNorm(4.0/3, 1), 6, 0.897735)
	want(t, "||g||_4", GaussNorm(4, 1), 6, 0.840896)
	want(t, "ratio", GaussNorm(4, 1)/GaussNorm(4.0/3, 1), 6, 0.936687)
	want(t, "c_4", ChirpRatio(4, 0), 4, 1.0676)
	for i, tt := range []float64{10, 100, 1000} {
		want(t, "chirp", ChirpRatio(4, tt), 4, []float64{1.9008, 3.3761, 6.0035}[i])
		// eq:plch-chirp: the ratio is c_4 (1 + t^2)^(1/8).
		if math.Abs(ChirpRatio(4, tt)-ChirpRatio(4, 0)*math.Pow(1+tt*tt, 0.125)) > 1e-12 {
			t.Errorf("chirp exponent at t = %v", tt)
		}
	}
	// c_p = p^(1/(2p)) p'^(-1/(2p')) and the ratio decreases for p = 4/3.
	if math.Abs(ChirpRatio(4, 0)-math.Pow(4, 0.125)*math.Pow(4.0/3, -0.375)) > 1e-12 {
		t.Error("c_4")
	}
	if !(ChirpRatio(4.0/3, 10) < ChirpRatio(4.0/3, 0)) || math.Abs(ChirpRatio(4.0/3, 0)-0.936687) > 1e-6 {
		t.Error("p = 4/3")
	}
	// The norm of the chirp transform by quadrature, for p = 4, t = 10.
	q, tt := 4.0/3, 10.0
	v := Simpson(func(xi float64) float64 {
		a := math.Pow(1+tt*tt, -0.25) * math.Exp(-math.Pi*xi*xi/(1+tt*tt))
		return math.Pow(a, q)
	}, -200, 200, 400000)
	if math.Abs(math.Pow(v, 1/q)/GaussNorm(4, 1)-ChirpRatio(4, tt)) > 1e-9 {
		t.Errorf("chirp by quadrature %.10f", math.Pow(v, 1/q)/GaussNorm(4, 1))
	}
}

// siTable returns Si(k delta) for k = 0, ..., n, by Simpson's rule on each
// step with its midpoint.
func siTable(n int, delta float64) []float64 {
	f := func(t float64) float64 {
		if t == 0 {
			return 1
		}
		return math.Sin(t) / t
	}
	v := make([]float64, n+1)
	for k := 0; k < n; k++ {
		a := float64(k) * delta
		v[k+1] = v[k] + delta/6*(f(a)+4*f(a+delta/2)+f(a+delta))
	}
	return v
}

func abs(k int) int {
	if k < 0 {
		return -k
	}
	return k
}

func sign(k int) int {
	if k < 0 {
		return -1
	}
	return 1
}
