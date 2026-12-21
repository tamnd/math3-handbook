package fredholm

import (
	"math"
	"testing"
)

func xy(x, y float64) float64 { return x * y }

func one(float64) float64 { return 1 }

func TestGauss(t *testing.T) {
	r := Gauss(5)
	for p := 0; p <= 9; p++ {
		s := 0.0
		for i, x := range r.X {
			s += r.W[i] * math.Pow(x, float64(p))
		}
		if math.Abs(s-1/float64(p+1)) > 1e-13 {
			t.Errorf("Gauss(5) on x^%d: %v", p, s)
		}
	}
}

func TestDegenerateXY(t *testing.T) {
	a := []func(float64) float64{func(x float64) float64 { return x }}
	f, err := Degenerate(a, a, one, 2, 4)
	if err != nil {
		t.Fatal(err)
	}
	for _, x := range []float64{0, 0.25, 0.5, 1} {
		if math.Abs(f(x)-(1+3*x)) > 1e-12 {
			t.Errorf("f(%v) = %v, want %v", x, f(x), 1+3*x)
		}
	}
	if _, err := Degenerate(a, a, one, 3, 4); err != ErrSingular {
		t.Errorf("lambda = 3: err = %v, want ErrSingular", err)
	}
}

func TestDegenerateSum(t *testing.T) {
	// k(x, y) = x + y = x * 1 + 1 * y; critical lambda = 4 sqrt(3) - 6.
	a := []func(float64) float64{func(x float64) float64 { return x }, one}
	b := []func(float64) float64{one, func(y float64) float64 { return y }}
	lc := 4*math.Sqrt(3) - 6
	if _, err := Degenerate(a, b, one, lc, 4); err != ErrSingular {
		t.Errorf("lambda = %v: err = %v, want ErrSingular", lc, err)
	}
	f, err := Degenerate(a, b, one, 1, 4)
	if err != nil {
		t.Fatal(err)
	}
	// f = 1 + c1 x + c2 with c1 = int f, c2 = int y f; check the equation at nodes.
	r := Gauss(8)
	for _, x := range []float64{0, 0.3, 1} {
		s := 0.0
		for i, y := range r.X {
			s += r.W[i] * (x + y) * f(y)
		}
		if math.Abs(f(x)-s-1) > 1e-12 {
			t.Errorf("residual at %v: %v", x, f(x)-s-1)
		}
	}
}

func TestNystromXY(t *testing.T) {
	for _, n := range []int{4, 8, 16} {
		h := 1 / float64(n-1)
		f, err := Nystrom(xy, one, 2, Trapezoid(n))
		if err != nil {
			t.Fatal(err)
		}
		c := 0.5 / (1 - 2*(1.0/3+h*h/6))
		if math.Abs(f(1)-(1+2*c)) > 1e-12 {
			t.Errorf("n = %d: f(1) = %v, want %v", n, f(1), 1+2*c)
		}
	}
	f, _ := Nystrom(xy, one, 2, Gauss(3))
	if math.Abs(f(1)-4) > 1e-12 || math.Abs(f(0.5)-2.5) > 1e-12 {
		t.Errorf("Gauss: f(1) = %v, f(1/2) = %v", f(1), f(0.5))
	}
}

func TestEigenXY(t *testing.T) {
	prev := math.Inf(1)
	for _, n := range []int{10, 100, 400} {
		ev := Eigen(xy, Trapezoid(n))
		e := ev[0] - 1.0/3
		if e < 0 || e >= prev {
			t.Errorf("n = %d: largest eigenvalue %v", n, ev[0])
		}
		prev = e
		if math.Abs(ev[1]) > 1e-12 {
			t.Errorf("n = %d: second eigenvalue %v", n, ev[1])
		}
	}
}

func TestEigenString(t *testing.T) {
	k := func(x, y float64) float64 { return math.Min(x, y) - x*y }
	ev := Eigen(k, Trapezoid(101))
	if math.Abs(ev[0]-1/(math.Pi*math.Pi)) > 1e-4 {
		t.Errorf("largest eigenvalue %v, want about %v", ev[0], 1/(math.Pi*math.Pi))
	}
}

func TestNystromError(t *testing.T) {
	for _, lam := range []float64{1, 2, 2.9} {
		exact := 1 + 3*lam/(2*(3-lam))
		c := 3 * lam * lam / (4 * (3 - lam) * (3 - lam))
		f, _ := Nystrom(xy, one, lam, Trapezoid(1000))
		h := 1.0 / 999
		if r := (f(1) - exact) / (c * h * h); math.Abs(r-1) > 0.01 {
			t.Errorf("lambda = %v: error / (C h^2) = %v", lam, r)
		}
	}
}
