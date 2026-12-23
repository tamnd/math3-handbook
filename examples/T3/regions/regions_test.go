package regions

import (
	"flag"
	"math"
	"math/cmplx"
	"runtime"
	"slices"
	"sync"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

var (
	limit = flag.Int("limit", 200, "TestRealZeros treats the fundamental discriminants up to this size")
	full  = flag.Bool("full", false, "TestLine goes up to the height 1000, which takes half a minute")
)

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if math.Abs(got-want) > eps || math.IsNaN(got) {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

// logDer is ζ'/ζ(s) by a difference quotient.
func logDer(s complex128) complex128 {
	const h = 1e-4
	return (zeta.Zeta(s+h) - zeta.Zeta(s-h)) / (2 * h * zeta.Zeta(s))
}

// The tables of Section 6.1.
func TestOpening(t *testing.T) {
	for beta, want := range map[float64][3]float64{0.9: {0.2512, 0.0631, 0.00398}, 0.99: {0.8710, 0.7586, 0.5754}} {
		for i, k := range []float64{6, 12, 24} {
			near(t, "x^(beta-1)", math.Pow(10, k*(beta-1)), want[i], 5e-5)
		}
	}
	for k, want := range map[float64]float64{10: 0.1339, 20: 0.05824, 50: 0.01116, 100: 0.001734, 1000: 1.857e-9} {
		near(t, "exp(-sqrt(c log x))", math.Exp(-math.Sqrt(Kadiri*k*math.Ln10))/want, 1, 5e-4)
	}
	gammas := zeta.Zeros(1, 237, 0.05)
	if len(gammas) != 100 {
		t.Fatalf("%d zeros up to 237", len(gammas))
	}
	near(t, "gamma_1", gammas[0], 14.134725, 1e-6)
	near(t, "gamma_100", gammas[99], 236.5242, 5e-5)
	near(t, "Kadiri", Width(Kadiri, gammas[99]), 0.0321, 5e-5)
	near(t, "1/4100", 1/(4100*math.Log(gammas[99]+2)), 4.46e-5, 5e-8)
	near(t, "largest c", math.Log(gammas[0])/2, 1.324, 5e-4)
}

// Section 6.2: ζ'/ζ at the height of the first zero, and the function (1 - 4z)e^z.
func TestLocal(t *testing.T) {
	for sigma, want := range map[float64]complex128{0.51: 99.595 - 0.082i, 0.6: 9.601 - 0.079i, 0.75: 3.609 - 0.074i, 1: 1.624 - 0.066i} {
		if v := logDer(complex(sigma, 14.134725141734693)); cmplx.Abs(v-want) > 1e-3 {
			t.Errorf("sigma = %g: %.4f", sigma, v)
		}
	}
	near(t, "M", 1+math.Log(5), 2.609, 5e-4)
	near(t, "16M", 16*(1+math.Log(5)), 41.8, 0.05)
}

// Section 6.3: the constants in the proof of the classical region.
func TestConstants(t *testing.T) {
	near(t, "zeta(17/16)", real(zeta.Zeta(17.0/16)), 16.5817, 5e-5)
	for T := 13.0; T < 2e4; T *= 1.01 {
		if v := EulerMaclaurinSize(T); v > 2.37*math.Pow(T, 7.0/16) {
			t.Errorf("T = %g: %g", T, v)
		}
	}
	for tt := 13.0; tt < 100; tt += 0.37 { // the true sizes
		for sigma := 9.0 / 16; sigma <= 25.0/16; sigma += 1.0 / 16 {
			if v := cmplx.Abs(zeta.Zeta(complex(sigma, tt))); v > 2.4*math.Pow(tt, 7.0/16) {
				t.Errorf("zeta(%g + %gi) has the size %g", sigma, tt, v)
			}
		}
	}
	m := func(h float64) float64 { return math.Log(40.8) + 7.0/16*math.Log(h) }
	last := 9.0
	for g := 14.0; g < 1e9; g *= 1.1 {
		v := (4*m(g+0.5) + m(2*g+0.5)) / math.Log(g+2)
		if v >= last {
			t.Errorf("gamma = %g: %g does not fall", g, v)
		}
		if g == 14 {
			near(t, "(4M1 + M2)/U", v, 8.9046, 5e-5)
		}
		last = v
	}
	if a, b := 5*math.Log(40.8)+7.0/16*math.Ln2, 6.8125*math.Log(16); a >= 18.85 || b <= 18.88 {
		t.Error(a, b)
	}
	best, u := Gain(3, 4)
	near(t, "u", u, 0.4641, 5e-5)
	near(t, "gain", best, 0.071797, 5e-7)
	near(t, "4012", 288/best, 4012, 1)
	near(t, "975", 32*35.0/16/best, 975, 0.5)
	other, _ := Gain(5, 8)
	near(t, "gain of 5, 8", other, 0.35088, 1e-5)
	near(t, "factor", other/13/(best/5), 1.88, 5e-3)
	near(t, "519", 975/(other/13/(best/5)), 519, 0.5)
	near(t, "34.82", 2.5/best, 34.82, 5e-3)
	for a0 := 1.0; a0 < 6; a0++ { // Gain is the maximum
		for a1 := a0 + 0.5; a1 < 2*a0; a1++ {
			g, at := Gain(a0, a1)
			f := func(u float64) float64 { return u * (a1 - a0 - u) / (a0 + u) }
			near(t, "value at the maximum", f(at), g, 1e-12)
			if f(at*1.01) > g || f(at*0.99) > g {
				t.Error("no maximum", a0, a1)
			}
		}
	}
	for x, want := range map[float64][2]float64{1e3: {0.0254, 3.53e-5}, 1e6: {0.0127, 1.77e-5}, 1e12: {0.00635, 8.83e-6}} {
		near(t, "Kadiri", Width(Kadiri, x), want[0], 5e-5)
		near(t, "1/4100", 1/(4100*math.Log(x+2)), want[1], 6e-8)
	}
	near(t, "ratio", 4100*Kadiri, 720, 0.5)
}

// The table of Section 6.4 on the line σ = 1.
func TestLine(t *testing.T) {
	want := map[float64][3]float64{10: {0.471, 1.568, 2.485}, 100: {1.626, 3.067, 4.625}, 1000: {1.889, 3.205, 6.910}}
	last := 100.0
	if *full {
		last = 1000
	}
	a, b := 0.0, 0.0
	for k := 100; float64(k) <= last*50; k++ {
		s := complex(1, float64(k)/50)
		a, b = math.Max(a, cmplx.Abs(logDer(s))), math.Max(b, 1/cmplx.Abs(zeta.Zeta(s)))
		if w, ok := want[imag(s)]; ok {
			near(t, "log derivative", a, w[0], 6e-4)
			near(t, "reciprocal", b, w[1], 6e-4)
			near(t, "log(T + 2)", math.Log(imag(s)+2), w[2], 6e-4)
		}
	}
}

// Sections 6.5 to 6.8: the numbers for characters.
func TestCharacters(t *testing.T) {
	d163 := characters.Quadratic(-163)
	for sigma, want := range map[float64]float64{0.5: 0.0685, 0.55: 0.0677, 0.6: 0.0739, 0.7: 0.1020, 0.8: 0.1439, 0.9: 0.1933, 1: 0.2461} {
		near(t, "L(sigma, chi_{-163})", real(characters.L(complex(sigma, 0), d163)), want, 5e-5)
	}
	if z := characters.Zeros(d163, 0.05, 0.5, 0.01); len(z) != 1 {
		t.Error("zeros", z)
	} else {
		near(t, "first zero", z[0], 0.2029, 5e-5)
	}
	d67, d := characters.Quadratic(-67), characters.Quadratic(67*163)
	for sigma, want := range map[float64][5]float64{1.1: {9.441, -0.701, -1.765, 1.372, 8.347}, 1.01: {99.425, -0.665, -2.124, 1.505, 98.141}} {
		v := [5]float64{ZetaLogDerivative(sigma), LogDerivative(sigma, d67), LogDerivative(sigma, d163), LogDerivative(sigma, d)}
		v[4] = v[0] + v[1] + v[2] + v[3]
		for i := range v {
			near(t, "table of Landau", v[i], want[i], 6e-4)
		}
	}
	// the bound of Section 6.7
	last := math.Inf(1)
	for q := 8.0; q < 1e7; q *= 1.05 {
		L := math.Log(q)
		v := math.E * (0.5 + 1/(math.E*L*L) + 1/L)
		if v > 3 || v > last {
			t.Errorf("q = %g: %g", q, v)
		}
		if q == 8 {
			near(t, "2.90", v, 2.90, 5e-3)
		}
		last = v
	}
	if 48*math.E*math.E >= 355 {
		t.Error("355")
	}
	bound := func(q float64) float64 { return 1 / (355 * math.Sqrt(q) * math.Pow(math.Log(q), 3)) }
	near(t, "q = 163", bound(163)*1e6, 1.67, 5e-3)
	near(t, "q = 10^6", bound(1e6)*1e9, 1.07, 5e-3)
	near(t, "0.99977", math.Exp(-1e-6*100*math.Ln10), 0.99977, 5e-6)
	if n := math.Floor(1e6/math.Ln10) + 1; n != 434295 {
		t.Error("digits", n)
	}
	near(t, "65.03", characters.PolyaVinogradov(163), 65.03, 5e-3)
	// the primes by the sign of χ_{-163}
	want := map[int][2]int{100: {17, 8}, 1000: {96, 71}, 10000: {631, 597}, 100000: {4804, 4787}, 1000000: {39199, 39298}}
	primes := arith.Primes(1000000)
	for x, w := range want {
		var c [2]int
		for _, p := range primes {
			if s := characters.ChiD(-163, p); p <= x && s != 0 {
				c[(1+s)/2]++
			}
		}
		if c != w {
			t.Errorf("x = %d: %v", x, c)
		}
	}
	// Section 6.8: where the two regions with numbers meet
	l := 9000.0
	for range 100 {
		l = math.Pow(57.54*Kadiri, 3) * math.Log(l)
	}
	near(t, "crossing", l, 9429.4, 0.05)
	near(t, "theta at v = 3", 9*math.Exp(-3), 0.448, 5e-4)
	near(t, "digamma bound", math.Log(1.1)-1/2.2, -0.35, 1e-2)
}

// Section 6.9: the rectangles with and without zeros, and the bound for the derivative.
func TestCertificate(t *testing.T) {
	for _, c := range []struct {
		lo            complex128
		zeros, pieces int
	}{{0.51 + 1i, 0, 2323}, {0.4 + 1i, 10, 2005}} {
		zeros, pieces, ok := Certificate(c.lo, 1+50i)
		if !ok || zeros != c.zeros || pieces != c.pieces {
			t.Errorf("from %v: %d zeros, %d pieces, %v", c.lo, zeros, pieces, ok)
		}
	}
	if _, _, ok := Certificate(0.5+14i, 1+15i); ok {
		t.Error("a certificate with a zero on the boundary")
	}
	const h = 1e-5
	for _, s := range []complex128{0.3 + 2i, 0.5 + 14i, 0.51 + 49i, 1 + 1i} {
		v, size := cmplx.Abs(zeta.Zeta(s+h)-zeta.Zeta(s-h))/(2*h), cmplx.Abs(s)
		if b := DerivativeBound(real(s), size, cmplx.Abs(s-1), int(size)+10); v > b {
			t.Errorf("derivative at %v: %g > %g", s, v, b)
		}
	}
}

func TestPartialSums(t *testing.T) {
	for D, want := range map[int][]int{-7: {0, 1, 2, 1, 2, 1, 0}, 5: {0, 1, 0, -1, 0}, -8: {0, 1, 1, 2, 2, 1, 1, 0}} {
		if S, _, _ := PartialSums(D); !slices.Equal(S, want) {
			t.Error(D, S)
		}
	}
	for D := 5; D <= 500; D++ {
		if characters.Fundamental(D) {
			if S, least, _ := PartialSums(D); least >= 0 || S[D-2] != -1 {
				t.Errorf("D = %d has no negative sum", D)
			}
		}
	}
	S, _, _ := PartialSums(-163)
	const h = 1e-5
	chi := characters.Quadratic(-163)
	for sigma := 0.5; sigma <= 1; sigma += 0.1 {
		v := real(characters.L(complex(sigma+h, 0), chi)-characters.L(complex(sigma-h, 0), chi)) / (2 * h)
		if b := SlopeBound(S, sigma); math.Abs(v) > b {
			t.Errorf("slope at %g: %g > %g", sigma, v, b)
		}
	}
}

// L(σ, χ_D) > 0 on [1/2, 1] for all fundamental discriminants D != 1 with |D| <= limit. For |D| <= 10^4 run
//
//	go test ./T3/regions -run RealZeros -timeout 5h -v -args -limit 10000
func TestRealZeros(t *testing.T) {
	type result struct {
		D, values int
		least     float64
		ok        bool
	}
	jobs, out := make(chan int), make(chan result)
	var wg sync.WaitGroup
	for range runtime.GOMAXPROCS(0) {
		wg.Go(func() {
			for D := range jobs {
				v, l, ok := NoRealZero(D)
				out <- result{D, v, l, ok}
			}
		})
	}
	go func() {
		for D := -*limit; D <= *limit; D++ {
			if characters.Fundamental(D) {
				jobs <- D
			}
		}
		close(jobs)
		wg.Wait()
		close(out)
	}()
	count, first, total := 0, 0, 0
	most, least := result{}, result{least: math.Inf(1)}
	for r := range out {
		if !r.ok {
			t.Errorf("no proof for D = %d", r.D)
		}
		count++
		total += r.values
		if r.values == 0 {
			first++
		}
		if r.values > most.values {
			most = r
		}
		if r.least < least.least {
			least = r
		}
	}
	t.Logf("%d discriminants, %d without a negative partial sum, %d values of L, at most %d (D = %d), least value %.6f (D = %d)",
		count, first, total, most.values, most.D, least.least, least.D)
	want := map[int][7]float64{
		200:   {122, 42, 346, 30, -163, 0.0671, -163},
		1000:  {607, 158, 2074, 30, -163, 0.0671, -163},
		2000:  {1218, 287, 4660, 67, -1411, 0.0237, -1411},
		10000: {6086, 1157, 27299, 80, 7213, 0.0223, -2787},
	}
	if w, ok := want[*limit]; ok {
		got := [7]float64{float64(count), float64(first), float64(total), float64(most.values), float64(most.D),
			math.Round(least.least*1e4) / 1e4, float64(least.D)}
		if got != w {
			t.Errorf("limit %d: %v", *limit, got)
		}
	}
}
