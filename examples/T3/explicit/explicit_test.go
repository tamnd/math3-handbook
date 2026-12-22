package explicit

import (
	"math"
	"math/cmplx"
	"sync"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

var (
	heights = sync.OnceValue(func() []float64 { return Heights(1000) })
	lambda  = sync.OnceValue(func() []float64 { return Mangoldt(1000000) })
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
	if len(g) != 649 {
		t.Fatalf("%d heights", len(g))
	}
	for _, r := range []struct {
		T        float64
		n        int
		S, smoot float64
	}{{50, 10, 0.5771, 9.4228}, {100, 29, -0.0024, 29.0023}, {200, 79, -0.1933, 79.1932}, {500, 269, -0.5867, 269.5867},
		{1000, 649, 0.3838, 648.6162}} {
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
	if _, steps, _ := Argument(1000); steps != 3493 {
		t.Errorf("%d steps for T = 1000", steps)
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
	near(t, "sup S", high, 1.1720, 5e-5)
	near(t, "inf S", low, -1.1455, 5e-5)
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
	near(t, "height 300", g[299], 541.8474, 5e-5)
	near(t, "sum", SquareSum(g), 0.0442601, 5e-8)
	near(t, "all", 2+Euler-math.Log(4*math.Pi), 0.0461914, 5e-8)
	near(t, "tail", TailBound(1000, g), 0.0019313, 5e-8)
}

func TestPsiTable(t *testing.T) {
	g := heights()
	for _, r := range [][7]float64{
		{20.5, 19.2657, 18.6633, 19.6556, 19.2796, 19.2207, 19.3076},
		{50.5, 49.4854, 48.6623, 49.4732, 49.6667, 49.5254, 49.4545},
		{97, 91.7580, 95.1622, 91.6581, 91.8562, 91.4911, 91.7902},
		{100.5, 94.0453, 98.6622, 95.7762, 94.9050, 95.0093, 93.7825},
		{1000.5, 996.6809, 998.6621, 997.7695, 994.7328, 994.3099, 996.7927}} {
		near(t, "ψ0", Psi0(r[0], lambda()), r[1], 5e-5)
		for i, n := range []int{0, 10, 50, 100, 300} {
			near(t, "ψ from zeros", PsiFromZeros(r[0], g[:n]), r[i+2], 5e-5)
		}
	}
}

func TestSmoothPsi(t *testing.T) {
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
	square := 0.0
	for n := 1; n <= 1000000; n++ {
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
				t.Log(n, "mean square", square/(l-math.Log(2)))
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
	for _, r := range []struct {
		D    int
		T    float64
		n    int
		main float64
	}{{-4, 30, 20, 18.62}, {-4, 100, 100, 100.36}, {-3, 30, 16, 15.87}, {-3, 100, 92, 91.20}} {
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
	c := characters.Quadratic(-4)
	g := characters.Zeros(c, 0, 100, 0.02)
	at0 := -math.Log(4) + 2*math.Log(math.Gamma(0.25)/math.Gamma(0.75))
	near(t, "L'/L(0, χ_-4)", at0, 0.7832, 5e-5)
	for _, x := range []float64{20.5, 50.5, 100.5, 1000.5} {
		v := -at0 + math.Atanh(1/x)
		var list []float64
		for i := 0; i <= 50; i++ {
			if i == 0 || i == 10 || i == 50 {
				list = append(list, v)
			}
			if i < 50 {
				v -= Wave(x, g[i])
			}
		}
		t.Logf("ψ(%v, χ_-4) = %.4f, from the zeros %.4f", x, real(PsiChi(x, c, lambda())), list)
	}
}

func TestBump(t *testing.T) {
	w := Bump{50, 150}
	sum := 0.0
	for n := 50; n <= 150; n++ {
		sum += lambda()[n] * w.At(float64(n))
	}
	t.Logf("sum %.6f, W(1) %.6f", sum, w.Mellin(1, 2000))
	v := real(w.Mellin(1, 2000))
	for k := 1; k < 6; k++ {
		v -= real(w.Mellin(complex(float64(-2*k), 0), 2000))
	}
	t.Logf("without zeros %.6f", v)
	for i, g := range heights()[:30] {
		z := 2 * real(w.Mellin(complex(0.5, g), 2000))
		v -= z
		t.Logf("%d %.6f %.6f |W| %.6f", i+1, z, v, 2*cmplx.Abs(w.Mellin(complex(0.5, g), 2000)))
	}
}

func TestLandau(t *testing.T) {
	for _, x := range []float64{2, 3, 4, 5, 6, 7} {
		sum := 0.0
		for _, g := range heights() {
			sum += math.Sqrt(x) * math.Cos(g*math.Log(x))
		}
		t.Logf("%v %.2f %.2f", x, sum, -1000*lambda()[int(x)]/(2*math.Pi))
	}
}

func TestExerciseCompute(t *testing.T) {
	g := heights()[:300]
	l := lambda()
	worst, at, all, atall := 0.0, 0.0, 0.0, 0.0
	for k := 21; k <= 10000; k++ { // x = k/10
		x := float64(k) / 10
		if k%10 == 0 {
			x = float64(k / 10)
		}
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
		}
	}
	t.Log("largest", all, atall, "away", worst, at)
}
