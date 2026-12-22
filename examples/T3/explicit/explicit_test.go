package explicit

import (
	"flag"
	"math"
	"math/cmplx"
	"sync"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

// The default run uses the zeros up to 200 and the primes up to 10^5. With -args -long all tables of the chapter are
// computed, from the zeros up to 1000 and the primes up to 10^6.
var long = flag.Bool("long", false, "compute all tables of the chapter")

func pick(short, all float64) float64 {
	if *long {
		return all
	}
	return short
}

var (
	heights = sync.OnceValue(func() []float64 { return Heights(pick(200, 1000)) })
	lambda  = sync.OnceValue(func() []float64 { return Mangoldt(int(pick(1e5, 1e6))) })
)

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if !(math.Abs(got-want) <= eps) {
		t.Errorf("%s = %.9g, want %.9g within %g", name, got, want, eps)
	}
}

func TestKernel(t *testing.T) {
	for _, r := range [][4]float64{
		{0.5, -0.0402, 0.0044, 0.0012}, {0.9, 0.2804, -0.0183, -0.0145}, {1, 0.4372, 0.4841, 0.4960},
		{1.1, 0.5943, 1.0027, 0.9850}, {2, 1.1671, 0.9867, 0.9948}} {
		y, limit := r[0], 0.5
		if y < 1 {
			limit = 0
		} else if y > 1 {
			limit = 1
		}
		for i, T := range []float64{5, 20, 80} {
			v := Kernel(y, 1, T, 8000)
			near(t, "kernel", v, r[i+1], 5e-5)
			bound := 1 / (math.Pi * T)
			if y != 1 {
				bound = y * math.Min(1, 1/(math.Pi*T*math.Abs(math.Log(y))))
			}
			if math.Abs(v-limit) > bound {
				t.Errorf("y = %v, T = %v: the error %v is larger than %v", y, T, v-limit, bound)
			}
		}
	}
}

func TestSlope(t *testing.T) {
	for T := 14.0; T <= 2000; T += 0.25 {
		N := math.Ceil(T)
		l, r := math.Log(N), math.Sqrt(N)
		if b := 2*r*l + r*l/T + r/(T*T) + l/(2*r) + (1+(T+2)*(l+2))/r; b > SlopeBound(T) {
			t.Fatalf("T = %v: %v > %v", T, b, SlopeBound(T))
		}
	}
}

func TestCount(t *testing.T) {
	g := heights()
	if len(g) != int(pick(79, 649)) {
		t.Fatalf("%d heights", len(g))
	}
	for _, r := range []struct {
		T        float64
		n        int
		S, smoot float64
	}{{50, 10, 0.5771, 9.4228}, {100, 29, -0.0024, 29.0023}, {200, 79, -0.1933, 79.1932}, {500, 269, -0.5867, 269.5867},
		{1000, 649, 0.3838, 648.6162}} {
		if r.T > pick(200, 1000) {
			continue
		}
		n, d, err := Count(r.T)
		if err != nil || n != r.n || d > 1e-9 {
			t.Errorf("N(%v) = %d with the distance %v, %v", r.T, n, d, err)
		}
		S, steps, _ := Argument(r.T)
		if steps > 5000 {
			t.Errorf("%d steps", steps)
		}
		near(t, "S", S, r.S, 5e-5)
		near(t, "smooth part", SmoothPart(r.T), r.smoot, 5e-5)
		k := 0
		for k < len(g) && g[k] <= r.T {
			k++
		}
		if k != n {
			t.Errorf("%d changes of sign up to %v", k, r.T)
		}
	}
	if *long {
		if _, steps, _ := Argument(1000); steps != 3493 {
			t.Errorf("%d steps for T = 1000", steps)
		}
	}
	high, low, gap, unit := 0.0, 0.0, 0.0, 0
	for i, x := range g { // S jumps by 1 at each height, so its extreme values are there
		a := float64(i) - zeta.Theta(x)/math.Pi
		high, low = max(high, a), min(low, a-1)
		if i > 0 {
			gap = max(gap, x-g[i-1])
		}
		if i > 1 && x-g[i-2] <= 1 {
			unit = 3
		}
	}
	if *long {
		near(t, "sup S", high, 1.1720, 5e-5)
		near(t, "inf S", low, -1.1455, 5e-5)
	}
	near(t, "gap", gap, 6.8873, 5e-5)
	if unit == 3 {
		t.Error("three zeros in an interval of length 1")
	}
}

func TestWaves(t *testing.T) {
	g := heights()
	for i, r := range [][2]float64{{0.1414, 0.4445}, {0.0951, 0.2989}, {0.0799, 0.2512}, {0.0657, 0.2065}, {0.0607, 0.1908},
		{0.0532, 0.1672}, {0.0489, 0.1536}, {0.0462, 0.1450}, {0.0417, 0.1309}, {0.0402, 0.1262}} {
		near(t, "amplitude", 2/math.Hypot(0.5, g[i]), r[0], 5e-5)
		near(t, "period", 2*math.Pi/g[i], r[1], 5e-5)
	}
	near(t, "all", 2+Euler-math.Log(4*math.Pi), 0.0461914, 5e-8)
	if *long {
		near(t, "height 300", g[299], 541.8474, 5e-5)
		near(t, "sum", SquareSum(g), 0.0442601, 5e-8)
		near(t, "tail", TailBound(1000, g), 0.0019313, 5e-8)
	}
	// The example with ten waves at 20.5, and its angle.
	near(t, "wave", Wave(20.5, g[0]), -0.6084, 5e-5)
	near(t, "angle", g[0]*math.Log(20.5)-math.Atan(2*g[0]), 41.157, 5e-3)
	for n, want := range []float64{18.6633, 19.2717, 18.9985, 18.9389, 19.1537, 19.3905} {
		near(t, "ten waves", PsiFromZeros(20.5, g[:n]), want, 5e-5)
	}
}

func TestPsiTable(t *testing.T) {
	g := heights()
	for i, want := range []float64{-2.17, -0.73, -1.52, -3.79, -0.51, -2.47, -3.46, -0.54, -0.53, -5.95} {
		x := float64(10 * (i + 1))
		near(t, "ψ(x) - x", Psi(x, lambda())-x, want, 5e-3)
	}
	for _, r := range [][7]float64{
		{20.5, 19.2657, 18.6633, 19.6556, 19.2796, 19.2207, 19.3076},
		{50.5, 49.4854, 48.6623, 49.4732, 49.6667, 49.5254, 49.4545},
		{97, 91.7580, 95.1622, 91.6581, 91.8562, 91.4911, 91.7902},
		{100.5, 94.0453, 98.6622, 95.7762, 94.9050, 95.0093, 93.7825},
		{1000.5, 996.6809, 998.6621, 997.7695, 994.7328, 994.3099, 996.7927}} {
		near(t, "ψ0", Psi0(r[0], lambda()), r[1], 5e-5)
		for i, n := range []int{0, 10, 50, 100, 300} {
			if n > len(g) {
				break
			}
			near(t, "ψ from zeros", PsiFromZeros(r[0], g[:n]), r[i+2], 5e-5)
		}
	}
}

func TestSmoothPsi(t *testing.T) {
	x, d := math.Sqrt(19*23), math.Log(23.0/19)/12
	if v, b := SmoothPsi(x, d, 6, 200, heights()[:79]); b > 0.04 || math.Abs(v-19.26566) > b {
		t.Errorf("zeros up to 200: %v with the bound %v", v, b)
	}
	if !*long {
		return
	}
	for _, r := range []struct {
		a, b          float64
		m             int
		x, psi, bound float64
	}{{19, 23, 6, 20.905, 19.26566, 1e-5}, {49, 53, 6, 50.961, 49.48538, 0.0013}, {97, 101, 7, 98.980, 94.04531, 0.115},
		{199, 211, 11, 204.912, 206.14586, 0.0084}, {997, 1009, 2, 1002.982, 996.68091, 217}} {
		x := math.Sqrt(r.a * r.b)
		near(t, "x", x, r.x, 5e-4)
		v, b := SmoothPsi(x, math.Log(r.b/r.a)/float64(2*r.m), r.m, 1000, heights())
		near(t, "ψ", Psi(x, lambda()), r.psi, 5e-6)
		if b > r.bound || math.Abs(v-r.psi) > b {
			t.Errorf("(%v, %v): %v with the bound %v", r.a, r.b, v, b)
		}
		t.Log(r.a, r.b, x, v, b)
	}
}

func TestErrors(t *testing.T) {
	sum, best, at, high, low := 0.0, 0.0, 0, 0.0, 0.0
	square, mean := 0.0, map[int]float64{1000: 0.2933, 10000: 0.2273, 100000: 0.1890, 1000000: 0.1638}
	for n := 1; n < len(lambda()); n++ {
		x, root := float64(n), math.Sqrt(float64(n))
		if n > 2 { // the integral of (ψ(u) - u)²/u² over [n-1, n] with the constant value sum of ψ
			a := x - 1
			square += sum*sum*(1/a-1/x) - 2*sum*math.Log(x/a) + 1
		}
		if n >= 10 {
			low = min(low, (sum-x)/root)
		}
		sum += lambda()[n]
		d := (sum - x) / root
		if n >= 10 && n <= 1100 && math.Abs(d) > best {
			best, at = math.Abs(d), n
		}
		if n >= 10 {
			high = max(high, d)
		}
		for _, r := range [][4]float64{{1e3, -3.319, 72.2, 1509}, {1e4, 13.397, 480.8, 8483}, {1e5, 51.564, 3360.5, 41915}, {1e6, -413.403, 24308.7, 190868}} {
			if x == r[0] {
				l := math.Log(x)
				near(t, "ψ(x) - x", sum-x, r[1], 5e-4)
				near(t, "x exp(-√log x)", x*math.Exp(-math.Sqrt(l)), r[2], 0.05)
				near(t, "√x log² x", root*l*l, r[3], 0.5)
				near(t, "mean square", square/(l-math.Log(2)), mean[n], 5e-5)
			}
		}
	}
	near(t, "largest", best, 0.7049, 5e-5)
	near(t, "sup", high, 0.7102, 5e-5)
	near(t, "inf", low, -0.9552, 5e-5)
	if at != 222 {
		t.Errorf("the largest error is at %d", at)
	}
}

func TestCharacters(t *testing.T) {
	c := characters.Quadratic(-4)
	g := characters.Zeros(c, 0, pick(30, 100), 0.02)
	at0 := -math.Log(4) + 2*math.Log(math.Gamma(0.25)/math.Gamma(0.75))
	near(t, "L'/L(0, χ_-4)", at0, 0.7832, 5e-5)
	for _, r := range [][5]float64{{20.5, -0.2806, -0.7344, -0.4165, -0.2640}, {50.5, -1.3130, -0.7634, -1.1205, -0.9282},
		{100.5, -0.1126, -0.7732, 0.3686, 1.8329}, {1000.5, -8.7134, -0.7822, -5.4711, -7.3523}} {
		x := r[0]
		near(t, "ψ(x, χ_-4)", real(PsiChi(x, c, lambda())), r[1], 5e-5)
		for i, n := range []int{0, 10, 50} {
			if n > len(g) {
				break
			}
			v := -at0 + math.Atanh(1/x)
			for _, h := range g[:n] {
				v -= Wave(x, h)
			}
			near(t, "from the zeros", v, r[i+2], 5e-5)
		}
	}
	for _, r := range []struct {
		D    int
		T    float64
		n    int
		main float64
	}{{-4, 30, 20, 18.62}, {-4, 100, 100, 100.38}, {-3, 30, 16, 15.87}, {-3, 100, 92, 91.22}} {
		if r.T > pick(30, 100) {
			continue
		}
		c := characters.Quadratic(r.D)
		if n := 2 * len(characters.Zeros(c, 0, r.T, 0.02)); n != r.n {
			t.Errorf("N(%v, χ_%d) = %d", r.T, r.D, n)
		}
		q := float64(-r.D)
		near(t, "main term", r.T/math.Pi*math.Log(q*r.T/(2*math.Pi*math.E)), r.main, 0.005)
		turns, step := characters.Winding(func(s complex128) complex128 { return characters.Xi(s, c) }, complex(-1, -r.T), complex(2, r.T), 1000)
		if math.Abs(turns-float64(r.n)) > 1e-6 || step > 3 {
			t.Errorf("χ_%d: %v turns, step %v", r.D, turns, step)
		}
	}
}

func TestBump(t *testing.T) {
	w := Bump{50, 150}
	sum := 0.0
	for n := 50; n <= 150; n++ {
		sum += lambda()[n] * w.At(float64(n))
	}
	near(t, "sum", sum, 46.114250, 1e-6)
	v := real(w.Mellin(1, 2000))
	near(t, "W(1)", v, 320.0/7, 1e-8)
	for k := 1; k < 6; k++ {
		v -= real(w.Mellin(complex(float64(-2*k), 0), 2000))
	}
	near(t, "0 pairs", v, 45.714231, 1e-6)
	want := map[int]float64{1: 46.257328, 2: 46.118338, 3: 46.063041, 10: 46.106642, 30: 46.113675}
	for i, g := range heights()[:30] {
		v -= 2 * real(w.Mellin(complex(0.5, g), 2000))
		if x, ok := want[i+1]; ok {
			near(t, "pairs", v, x, 1e-6)
		}
	}
}

func TestLandau(t *testing.T) {
	if !*long {
		t.Skip("needs the zeros up to 1000")
	}
	for x, want := range map[float64]float64{2: -108.22, 3: -173.74, 4: -109.40, 5: -252.08, 6: 4.76, 7: -307.73} {
		sum := 0.0
		for _, g := range heights() {
			sum += math.Sqrt(x) * math.Cos(g*math.Log(x))
		}
		near(t, "Landau's sum", sum, want, 5e-3)
	}
}

// TestFormulas compares the two formulas of the exercises with the sums over the primes.
func TestFormulas(t *testing.T) {
	l, g := lambda(), heights()[:10]
	for _, r := range [][5]float64{{10, 1.6947, 1.6905, 33.7642, 33.8032}, {20.5, 2.4749, 2.4942, 175.4695, 175.5991},
		{100.5, 3.9856, 4.0029, 4852.0115, 4852.5373}} {
		x, mean, area := r[0], 0.0, 0.0
		for n := 1; n <= int(x); n++ {
			mean += l[n] / float64(n)
			area += l[n] * (x - float64(n))
		}
		near(t, "sum of Λ(n)/n", mean, r[1], 5e-5)
		near(t, "integral of ψ", area, r[3], 5e-5)
		mean = math.Log(x) - Euler
		area = x*x/2 - x*math.Log(2*math.Pi) + 1.98505372
		for k := 1.0; k < 20; k++ {
			mean += math.Pow(x, -2*k-1) / (2*k + 1)
			area -= math.Pow(x, 1-2*k) / (2 * k * (2*k - 1))
		}
		for _, h := range g {
			rho := complex(0.5, h)
			p := cmplx.Pow(complex(x, 0), rho)
			mean -= 2 * real(p/complex(x, 0)/(rho-1))
			area -= 2 * real(p*complex(x, 0)/(rho*(rho+1)))
		}
		near(t, "with 10 pairs", mean, r[2], 5e-5)
		near(t, "with 10 pairs", area, r[4], 5e-5)
	}
}

// TestExerciseCompute solves the exercise with the first 300 pairs. The default run uses 50 pairs and x <= 100.
func TestExerciseCompute(t *testing.T) {
	g := heights()[:int(pick(50, 300))]
	l := lambda()
	worst, at, all, atall, low := 0.0, 0.0, 0.0, 0.0, 0.0
	for k := 21; k <= int(pick(1000, 10000)); k++ {
		x := float64(k) / 10
		e := math.Abs(PsiFromZeros(x, g) - Psi0(x, l))
		if e > all {
			all, atall = e, x
		}
		far := true
		for n := int(math.Ceil(x - 0.4999)); float64(n) <= x+0.4999; n++ {
			far = far && l[n] == 0
		}
		if far && e > worst {
			worst, at = e, x
			if x <= 100 {
				low = e
			}
		}
	}
	t.Logf("%d pairs: largest error %.4f at %v; away from the prime powers %.4f at %v, and %.4f up to 100", len(g), all, atall, worst, at, low)
	if *long {
		near(t, "largest", all, 4.9447, 5e-5)
		near(t, "at", atall, 823.1, 1e-9)
		near(t, "away", worst, 4.0174, 5e-5)
		near(t, "at", at, 823.5, 1e-9)
	}
}
