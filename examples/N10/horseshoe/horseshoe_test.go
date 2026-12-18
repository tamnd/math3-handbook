package horseshoe

import (
	"errors"
	"math"
	"math/rand"
	"testing"
)

func near(x, y, tol float64) bool { return math.Abs(x-y) <= tol }

func TestLinear(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 1000; i++ {
		x, y := r.Float64()/3, r.Float64()
		if r.Intn(2) == 1 {
			x = 1 - x
		}
		u, v, ok := Map(x, y)
		if !ok {
			t.Fatalf("Map(%v, %v) failed", x, y)
		}
		p, q, ok := Inverse(u, v)
		if !ok || !near(p, x, 1e-12) || !near(q, y, 1e-12) {
			t.Fatalf("Inverse(Map(%v, %v)) = %v, %v", x, y, p, q)
		}
	}
	if _, _, ok := Map(0.5, 0.5); ok {
		t.Error("the middle strip should leave S")
	}
}

func TestPoint(t *testing.T) {
	cases := []struct {
		w    []int
		x, y float64
	}{
		{[]int{0}, 0, 0},
		{[]int{1}, 0.75, 0.75},
		{[]int{0, 1}, 0.3, 0.9},
		{[]int{1, 0}, 0.9, 0.3},
	}
	for _, c := range cases {
		x, y := Point(c.w)
		if !near(x, c.x, 1e-12) || !near(y, c.y, 1e-12) {
			t.Errorf("Point(%v) = %v, %v, want %v, %v", c.w, x, y, c.x, c.y)
		}
	}
	// f maps the point of w to the point of the rotated word
	words := [][]int{{0, 1}, {0, 0, 1}, {0, 1, 1}, {1, 1, 0, 1, 0}}
	for _, w := range words {
		x, y := Point(w)
		u, v, ok := Map(x, y)
		rot := append(append([]int{}, w[1:]...), w[0])
		p, q := Point(rot)
		if !ok || !near(u, p, 1e-9) || !near(v, q, 1e-9) {
			t.Errorf("f(Point(%v)) = %v, %v, want %v, %v", w, u, v, p, q)
		}
		n := len(w)
		c, ok := Code(x, y, 2*n)
		for k := -2 * n; k < 2*n && ok; k++ {
			if c[k+2*n] != w[((k%n)+n)%n] {
				t.Errorf("Code(Point(%v)) = %v", w, c)
				break
			}
		}
	}
}

func TestLevelTwo(t *testing.T) {
	// the backward symbols s_{-2} s_{-1} of the four level-2 rows
	rows := []struct {
		y    float64
		code []int
	}{
		{0.05, []int{0, 0}}, {0.25, []int{1, 0}}, {0.7, []int{1, 1}}, {0.95, []int{0, 1}},
	}
	for _, r := range rows {
		c, ok := Code(0, r.y, 2)
		if !ok || c[0] != r.code[0] || c[1] != r.code[1] {
			t.Errorf("Code(0, %v, 2) = %v, %v", r.y, c, ok)
		}
	}
}

func TestNumbers(t *testing.T) {
	// the exercise point p = (0.1, 0.8)
	x, y := 0.1, 0.8
	for k := 0; k < 4; k++ {
		t.Logf("f^%d(p) = (%.5f, %.5f)", k, x, y)
		x, y, _ = Map(x, y)
	}
	x, y = 0.1, 0.8
	for k := 1; k < 3; k++ {
		var ok bool
		x, y, ok = Inverse(x, y)
		t.Logf("f^-%d(p) = (%.5f, %.5f) %v", k, x, y, ok)
	}
	for _, w := range [][]int{{0, 0, 1}, {0, 1, 1}} {
		x, y := Point(w)
		t.Logf("linear Point(%v) = (%.6f, %.6f)", w, x, y)
	}
	a, b := 5.0, 0.3
	R, m := Radius(a, b), Floor(a, b)
	t.Logf("a=5 b=0.3: R=%.5f m=%.5f theta=%.5f mu_u=%.5f mu_s=%.5f threshold=%.5f",
		R, m, 1.3/(2*m), 2*m-0.3, (2*m-1)/0.3, Threshold(b))
	for _, w := range [][]int{{0}, {1}, {0, 1}, {0, 0, 1}, {0, 1, 1}} {
		u, res, err := Orbit(a, b, w)
		t.Logf("Orbit(%v) = %.5f residual %.1e %v", w, u, res, err)
	}
}

func TestHenon(t *testing.T) {
	a, b := 5.0, 0.3
	if R := Radius(a, b); !near(R*R, a+1.3*R, 1e-12) || !near(R, 2.97863, 1e-5) {
		t.Errorf("Radius = %v", R)
	}
	if m := Floor(a, b); !near(m, 1.06197, 1e-5) {
		t.Errorf("Floor = %v", m)
	}
	if th := Threshold(b); !near(th, 4.00198, 1e-5) {
		t.Errorf("Threshold = %v", th)
	}
	// m > beta/2 exactly above the threshold
	for _, bb := range []float64{0.1, 0.3, -0.5, 1} {
		th := Threshold(bb)
		beta := 1 + math.Abs(bb)
		if !near(Floor(th, bb), beta/2, 1e-9) {
			t.Errorf("Floor(Threshold(%v)) = %v, want %v", bb, Floor(th, bb), beta/2)
		}
	}
	r := rand.New(rand.NewSource(2))
	for i := 0; i < 100; i++ {
		u, w := 4*r.Float64()-2, 4*r.Float64()-2
		p, q := HenonInv(a, b, u, w)
		p, q = Henon(a, b, p, q)
		if !near(p, u, 1e-9) || !near(q, w, 1e-9) {
			t.Fatalf("F(F^-1(%v, %v)) = %v, %v", u, w, p, q)
		}
		p, q = HInv(1.4, 0.3, u, w)
		p, q = H(1.4, 0.3, p, q)
		if !near(p, u, 1e-9) || !near(q, w, 1e-9) {
			t.Fatalf("H(H^-1(%v, %v)) = %v, %v", u, w, p, q)
		}
		// phi(x, y) = (a x, a y / b) conjugates H to F
		x, y := H(a, b, u, w)
		f1, f2 := Henon(a, b, a*u, a*w/b)
		if !near(a*x, f1, 1e-9) || !near(a*y/b, f2, 1e-9) {
			t.Fatalf("conjugacy fails at %v, %v", u, w)
		}
	}
	u, _, _ := Orbit(a, b, []int{0})
	v, _, _ := Orbit(a, b, []int{1})
	if !near(u[0], -2.61329, 1e-5) || !near(v[0], 1.91329, 1e-5) {
		t.Errorf("fixed points %v %v", u, v)
	}
	if _, _, err := Orbit(3, b, []int{0}); !errors.Is(err, ErrSmall) {
		t.Errorf("Orbit below the threshold: %v", err)
	}
}

func TestPeriodic(t *testing.T) {
	for n := 1; n <= 10; n++ {
		c, err := Periodic(5, 0.3, n)
		if err != nil || c != 1<<n {
			t.Errorf("Periodic(%d) = %d, %v, want %d", n, c, err, 1<<n)
		}
	}
	// every word gives an orbit whose signs are the word, and F maps the
	// point (u_k, u_{k-1}) to (u_{k+1}, u_k)
	w := []int{0, 1, 1, 0, 1, 0, 0}
	u, _, _ := Orbit(5, 0.3, w)
	n := len(w)
	for k := range u {
		if (u[k] > 0) != (w[k] == 1) {
			t.Errorf("sign of u_%d", k)
		}
		p, q := Henon(5, 0.3, u[k], u[(k+n-1)%n])
		if !near(p, u[(k+1)%n], 1e-9) || !near(q, u[k], 1e-9) {
			t.Errorf("F(z_%d) != z_%d", k, k+1)
		}
	}
}

func TestBoxes(t *testing.T) {
	for n := 1; n <= 3; n++ {
		boxes, codes := Boxes(5, 0.3, n, 0.01)
		d, open := Distinct(codes)
		t.Logf("n=%d: %d boxes, %d codes, %d undecided", n, len(boxes), d, open)
		if d != 1<<(2*n) || open != 0 {
			t.Errorf("n=%d: %d codes and %d undecided, want %d and 0", n, d, open, 1<<(2*n))
		}
	}
}
