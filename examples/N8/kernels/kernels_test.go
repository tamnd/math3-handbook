package kernels

import (
	"math"
	"testing"
)

func TestKernelsAtZero(t *testing.T) {
	for _, n := range []int{0, 1, 5, 10, 100} {
		if got := Dirichlet(n, 0); got != float64(2*n+1) {
			t.Errorf("D_%d(0) = %v, want %d", n, got, 2*n+1)
		}
		if got := Fejer(n, 0); got != float64(n+1) {
			t.Errorf("F_%d(0) = %v, want %d", n, got, n+1)
		}
		// the closed forms agree with the sums near 0
		x := 1e-6
		if d := Dirichlet(n, x) - float64(2*n+1); math.Abs(d) > 1e-6 {
			t.Errorf("D_%d is not continuous at 0: %v", n, d)
		}
	}
	for _, r := range []float64{0.8, 0.95} {
		if got, want := Poisson(r, 0), (1+r)/(1-r); math.Abs(got-want) > 1e-12 {
			t.Errorf("P_r(0) = %v, want %v", got, want)
		}
	}
	// the heights of the figures: P_0.8(0) = 9, P_0.95(0) = 39
	if math.Abs(Poisson(0.8, 0)-9) > 1e-12 || math.Abs(Poisson(0.95, 0)-39) > 1e-9 {
		t.Errorf("P_r(0): %v, %v", Poisson(0.8, 0), Poisson(0.95, 0))
	}
}

func TestClosedForms(t *testing.T) {
	for _, n := range []int{1, 5, 10} {
		for _, x := range []float64{0.3, 1.1, 2.9, -2} {
			d := 1.0
			for k := 1; k <= n; k++ {
				d += 2 * math.Cos(float64(k)*x)
			}
			if math.Abs(Dirichlet(n, x)-d) > 1e-12 {
				t.Errorf("D_%d(%v) = %v, sum %v", n, x, Dirichlet(n, x), d)
			}
			f := 0.0 // F_N = (D_0 + ... + D_N)/(N + 1)
			for j := 0; j <= n; j++ {
				f += Dirichlet(j, x)
			}
			f /= float64(n + 1)
			if math.Abs(Fejer(n, x)-f) > 1e-12 {
				t.Errorf("F_%d(%v) = %v, mean of D_j %v", n, x, Fejer(n, x), f)
			}
		}
	}
	r, x := 0.7, 0.9
	p := 1.0
	for k := 1; k < 200; k++ {
		p += 2 * math.Pow(r, float64(k)) * math.Cos(float64(k)*x)
	}
	if math.Abs(Poisson(r, x)-p) > 1e-12 {
		t.Errorf("P_r(x) = %v, series %v", Poisson(r, x), p)
	}
}

func TestMeansOne(t *testing.T) {
	const m = 200000
	for _, n := range []int{5, 10} {
		if got := Mean(func(x float64) float64 { return Dirichlet(n, x) }, m); math.Abs(got-1) > 1e-8 {
			t.Errorf("mean of D_%d = %v", n, got)
		}
		if got := Mean(func(x float64) float64 { return Fejer(n, x) }, m); math.Abs(got-1) > 1e-8 {
			t.Errorf("mean of F_%d = %v", n, got)
		}
	}
	for _, r := range []float64{0.8, 0.95} {
		if got := Mean(func(x float64) float64 { return Poisson(r, x) }, m); math.Abs(got-1) > 1e-8 {
			t.Errorf("mean of P_%v = %v", r, got)
		}
	}
}

func TestLebesgue(t *testing.T) {
	if got := Lebesgue(10, 64); math.Abs(got-2.2234) > 5e-5 {
		t.Errorf("L_10 = %v, want 2.2234", got)
	}
	if got := Lebesgue(100, 64); math.Abs(got-3.1388) > 5e-5 {
		t.Errorf("L_100 = %v, want 3.1388", got)
	}
	// the midpoint rule on [-pi, pi] agrees
	if got := Mean(func(x float64) float64 { return math.Abs(Dirichlet(10, x)) }, 400000); math.Abs(got-2.2234) > 5e-5 {
		t.Errorf("mean of |D_10| = %v", got)
	}
	// L_N - (4/pi^2) log N is about 1.27 at N = 100 and N = 1000
	c := 4 / (math.Pi * math.Pi)
	for _, n := range []int{100, 1000} {
		if d := Lebesgue(n, 64) - c*math.Log(float64(n)); math.Abs(d-1.27) > 5e-3 {
			t.Errorf("L_%d - c log N = %v, want about 1.27", n, d)
		}
	}
}

func TestGrandi(t *testing.T) {
	a := make([]float64, 100001)
	for n := range a {
		a[n] = 1 - 2*float64(n%2) // 1, -1, 1, -1, ...
	}
	s := Cesaro(a)
	if s[0] != 1 || s[1] != 0.5 || math.Abs(s[2]-2.0/3) > 1e-15 {
		t.Errorf("sigma_0, sigma_1, sigma_2 = %v, %v, %v", s[0], s[1], s[2])
	}
	if math.Abs(s[1000]-0.5) > 1e-3 || math.Abs(s[100000]-0.5) > 1e-5 {
		t.Errorf("sigma_1000 = %v, want about 1/2", s[1000])
	}
	if got := Abel(a, 0.999); math.Abs(got-1/1.999) > 1e-12 {
		t.Errorf("Abel mean of 1 - 1 + 1 - ... = %v", got)
	}
}

func TestAbelAlternating(t *testing.T) {
	// a_n = (-1)^n n: the Abel mean is -r/(1 + r)^2, which tends to -1/4
	a := make([]float64, 200000)
	for n := range a {
		a[n] = float64(n) * (1 - 2*float64(n%2))
	}
	for _, r := range []float64{0.9, 0.99, 0.999} {
		if got, want := Abel(a, r), -r/((1+r)*(1+r)); math.Abs(got-want) > 1e-8 {
			t.Errorf("Abel(%v) = %v, want %v", r, got, want)
		}
	}
	if got := Abel(a, 0.999); math.Abs(got+0.25) > 1e-6 {
		t.Errorf("Abel(0.999) = %v, want about -1/4", got)
	}
	// the Cesaro means do not converge: they come near -1/2 and near 0
	s := Cesaro(a[:10001])
	if math.Abs(s[9999]+0.5) > 1e-3 || math.Abs(s[10000]) > 1e-3 {
		t.Errorf("sigma_9999 = %v, sigma_10000 = %v", s[9999], s[10000])
	}
}

func TestGibbs(t *testing.T) {
	cases := []struct {
		n    int
		want float64
	}{{9, 1.18233}, {99, 1.17901}, {999, 1.17898}}
	for _, c := range cases {
		x, p := GibbsPeak(c.n)
		if math.Abs(p-c.want) > 5e-6 {
			t.Errorf("peak of S_%d = %v, want %v", c.n, p, c.want)
		}
		// for odd N the peak is exactly at pi/(N + 1)
		if xp := math.Pi / float64(c.n+1); math.Abs(x-xp) > 1e-12 {
			t.Errorf("peak of S_%d at %v, want %v", c.n, x, xp)
		}
		// no point of (0, pi) is higher
		for i := 1; i < 20000; i++ {
			if y := Square(c.n, math.Pi*float64(i)/20000); y > p+1e-12 {
				t.Errorf("S_%d(%v) = %v above the peak %v", c.n, math.Pi*float64(i)/20000, y, p)
				break
			}
		}
	}
	si := Si(math.Pi, 2000)
	if math.Abs(si-1.85194) > 5e-6 {
		t.Errorf("Si(pi) = %v, want 1.85194", si)
	}
	g := 2 / math.Pi * si
	if math.Abs(g-1.17898) > 5e-6 {
		t.Errorf("(2/pi) Si(pi) = %v, want 1.17898", g)
	}
	// the overshoot is about 9 percent of the jump 2
	if pct := 100 * (g - 1) / 2; math.Abs(pct-8.95) > 5e-3 {
		t.Errorf("overshoot = %v percent, want 8.95", pct)
	}
	if math.Abs(g-1-0.17898) > 5e-6 {
		t.Errorf("overshoot = %v, want 0.17898", g-1)
	}
	// the same fraction of the jump pi for the sawtooth of A2
	if fr := (si - math.Pi/2) / math.Pi; math.Abs(fr-0.0895) > 5e-5 {
		t.Errorf("sawtooth overshoot fraction = %v, want 0.0895", fr)
	}
	// the peaks approach the limit like 1/(3 (N + 1)^2)
	sharp := 2 / math.Pi * Si(math.Pi, 20000)
	for _, n := range []int{99, 999} {
		_, p := GibbsPeak(n)
		if r := float64((n+1)*(n+1)) * (p - sharp); math.Abs(r-1.0/3) > 2e-3 {
			t.Errorf("(N + 1)^2 (peak - limit) = %v for N = %d, want 1/3", r, n)
		}
	}
}

func TestSquareMeans(t *testing.T) {
	// the Fejer means of the square wave stay in [-1, 1]
	for _, n := range []int{9, 99} {
		for i := 1; i < 4000; i++ {
			x := math.Pi * float64(i) / 4000
			if y := SquareFejer(n, x); y <= 0 || y >= 1 {
				t.Errorf("sigma_%d f(%v) = %v", n, x, y)
				break
			}
		}
	}
	// the Abel mean is (2/pi) arctan(2 r sin x / (1 - r^2)), below 1
	for _, r := range []float64{0.8, 0.95} {
		for _, x := range []float64{0.05, 0.5, 1.5, 3} {
			want := 2 / math.Pi * math.Atan(2*r*math.Sin(x)/(1-r*r))
			if got := SquareAbel(r, x); math.Abs(got-want) > 1e-12 {
				t.Errorf("Abel mean at r = %v, x = %v: %v, want %v", r, x, got, want)
			}
		}
	}
}
