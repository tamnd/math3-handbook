package logistic

import (
	"math"
	"testing"
)

func TestAttractor(t *testing.T) {
	cases := []struct {
		mu     float64
		period int
	}{{2.5, 1}, {3.2, 2}, {3.5, 4}, {3.55, 8}, {3.83, 3}, {3.74, 5}, {3.9, 0}}
	for _, c := range cases {
		pts, p := Attractor(c.mu, 5000, 64, 100, 1e-9)
		if p != c.period {
			t.Errorf("mu = %v: period %d, want %d", c.mu, p, c.period)
		}
		if p > 0 && len(pts) != p {
			t.Errorf("mu = %v: %d points", c.mu, len(pts))
		}
	}
	pts, _ := Attractor(2.5, 5000, 64, 100, 1e-12)
	if math.Abs(pts[0]-0.6) > 1e-9 {
		t.Errorf("fixed point %v, want 0.6", pts[0])
	}
	mu := 3.2
	r := math.Sqrt((mu - 3) * (mu + 1))
	pts, _ = Attractor(mu, 5000, 64, 100, 1e-12)
	want := []float64{(mu + 1 - r) / (2 * mu), (mu + 1 + r) / (2 * mu)}
	for i := range want {
		if math.Abs(pts[i]-want[i]) > 1e-9 {
			t.Errorf("2-cycle %v, want %v", pts, want)
		}
	}
}

func TestSuperstable(t *testing.T) {
	known := []float64{2, 3.2360679774998, 3.4985616993277, 3.5546408627688,
		3.5666673798563, 3.5692435316371, 3.5697952937499, 3.5699134654}
	s, err := Superstable(9)
	if err != nil {
		t.Fatal(err)
	}
	for n, v := range known {
		if math.Abs(s[n]-v) > 1e-10 {
			t.Errorf("s_%d = %.13f, want %.13f", n, s[n], v)
		}
	}
	for n := 1; n < len(s); n++ {
		if s[n] <= s[n-1] {
			t.Errorf("s_%d = %v not increasing", n, s[n])
		}
		// 1/2 lies on a cycle of prime period 2^n
		g, _ := orbit(s[n], 1<<n)
		h, _ := orbit(s[n], 1<<(n-1))
		if math.Abs(g) > 1e-9 || math.Abs(h) < 1e-6 {
			t.Errorf("s_%d: f^(2^n)(1/2) - 1/2 = %v, f^(2^(n-1)) = %v", n, g, h)
		}
	}
	d := Deltas(s)
	if last := d[len(d)-1]; math.Abs(last-4.6692016) > 2e-3 {
		t.Errorf("delta estimate %v", last)
	}
	for _, v := range d {
		t.Logf("%.6f", v)
	}
}

func TestNewtonFails(t *testing.T) {
	if _, err := Newton(2, 0); err == nil {
		t.Error("m = 0 should fail")
	}
}
