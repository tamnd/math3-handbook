package torus

import (
	"math"
	"testing"
)

// The period on the grid is the order of A modulo N, and half the Pisano
// period for N >= 3; it is at most 3N, with equality at N = 10 and 50.
func TestPeriods(t *testing.T) {
	for n := 1; n <= 120; n++ {
		p, _ := GridPeriod(n)
		o := Order(n)
		if p != o {
			t.Errorf("N = %d: grid period %d, order %d", n, p, o)
		}
		pi := Pisano(n)
		if o != pi/gcd(pi, 2) {
			t.Errorf("N = %d: order %d, Pisano %d", n, o, pi)
		}
		if o > 3*n {
			t.Errorf("N = %d: order %d > 3N", n, o)
		}
	}
	for n, want := range map[int]int{2: 3, 3: 4, 4: 3, 5: 10, 7: 8, 10: 30, 11: 5, 50: 150, 101: 25} {
		if o := Order(n); o != want {
			t.Errorf("Order(%d) = %d, want %d", n, o, want)
		}
	}
}

// On the 5 by 5 grid: the fixed point 0 and the other 24 points in orbits
// of length 10 or 2.
func TestFiveGrid(t *testing.T) {
	p, l := GridPeriod(5)
	if p != 10 || l[1] != 1 || l[2]*2+l[10]*10 != 24 {
		t.Errorf("period %d, orbit lengths %v", p, l)
	}
}

func TestFixedCount(t *testing.T) {
	for k, want := range map[int]int64{1: 1, 2: 5, 3: 16, 4: 45, 5: 121} {
		if got := FixedCount(k); got != want {
			t.Errorf("FixedCount(%d) = %d, want %d", k, got, want)
		}
	}
	l := (3 + math.Sqrt(5)) / 2
	for k := 1; k <= 20; k++ {
		if math.Abs(float64(FixedCount(k))-(math.Pow(l, float64(k))+math.Pow(l, -float64(k))-2)) > 1e-6*math.Pow(l, float64(k)) {
			t.Errorf("k = %d", k)
		}
	}
}

func lift(x float64) float64 { return 2*x + 0.12*math.Sin(2*math.Pi*x) }

// h∘f = 2h modulo 1, h is increasing, and h(1 - x) = 1 - h(x).
func TestConjugacy(t *testing.T) {
	prev := -1.0
	for i := 0; i < 1000; i++ {
		x := (float64(i) + 0.5) / 1000
		h, err := Conjugacy(lift, x, 40)
		if err != nil {
			t.Fatal(err)
		}
		if h <= prev {
			t.Errorf("h not increasing at %v", x)
		}
		prev = h
		fx := lift(x)
		fx -= math.Floor(fx)
		hf, _ := Conjugacy(lift, fx, 40)
		d := 2*h - hf
		d -= math.Round(d)
		if math.Abs(d) > 1e-9 {
			t.Errorf("x = %v: h(f(x)) = %v, 2h(x) = %v", x, hf, 2*h)
		}
		hm, _ := Conjugacy(lift, 1-x, 40)
		if math.Abs(hm-(1-h)) > 1e-9 {
			t.Errorf("x = %v: h(1-x) = %v, 1 - h(x) = %v", x, hm, 1-h)
		}
	}
	if _, err := Conjugacy(func(x float64) float64 { return 3 * x }, 0.2, 10); err != ErrDegree {
		t.Errorf("degree 3 accepted")
	}
	// The doubling map itself has h = identity.
	h, _ := Conjugacy(func(x float64) float64 { return 2 * x }, 0.3, 50)
	if math.Abs(h-0.3) > 1e-14 {
		t.Errorf("h(0.3) = %v for the doubling map", h)
	}
}
