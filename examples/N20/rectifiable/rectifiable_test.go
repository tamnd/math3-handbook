package rectifiable

import (
	"math"
	"testing"
)

// near checks a number that the chapter prints with the given decimals.
func near(t *testing.T, name string, got, want float64, decimals int) {
	t.Helper()
	if math.Abs(got-want) > 0.5000001*math.Pow(10, -float64(decimals)) {
		t.Errorf("%s = %v, the chapter has %v", name, got, want)
	}
}

// brute is the half width of p, the minimum over all lines through two points.
func brute(p []Point) float64 {
	best := math.Inf(1)
	for i, a := range p {
		for _, b := range p[:i] {
			lo, hi := 0.0, 0.0
			for _, c := range p {
				x := cross(a, b, c) / math.Hypot(b.X-a.X, b.Y-a.Y)
				lo, hi = min(lo, x), max(hi, x)
			}
			best = min(best, (hi-lo)/2)
		}
	}
	return best
}

func TestWidth(t *testing.T) {
	square := []Point{{0, 0}, {1, 0}, {0, 1}, {1, 1}, {0.5, 0.5}}
	if h := Hull(square); len(h) != 4 {
		t.Errorf("hull %v", h)
	}
	near(t, "square", Width(Hull(square)), 1, 12)
	near(t, "segment", Width(Hull([]Point{{0, 0}, {1, 1}, {2, 2}, {3, 3}})), 0, 12)
	near(t, "point", Width(Hull([]Point{{2, 3}})), 0, 12)
	x := uint32(1)
	next := func() float64 { x = x*1664525 + 1013904223; return float64(x) / (1 << 32) }
	for n := 3; n < 30; n++ {
		p := make([]Point, n)
		for i := range p {
			p[i] = Point{next(), next()}
		}
		near(t, "random", Width(Hull(p))/2, brute(p), 9)
	}
}

func TestCircle(t *testing.T) {
	p, total := Circle(2048), 0.0
	want := []float64{6.0790, 2.6775, 0.4217, 0.0959, 0.0219, 0.0052, 0.0011}
	for k, w := range want {
		s := LevelSum(p, k)
		total += s
		t.Logf("circle level %d: %.6f", k, s)
		near(t, "circle", s, w, 4)
		if k >= 2 && s > 14175*math.Pow(4, -float64(k)) {
			t.Errorf("level %d: the bound of the text fails", k)
		}
		if k >= 3 {
			for q, b := range Beta(p, k) {
				if b > 9*math.Ldexp(1, -k) {
					t.Errorf("level %d, square %v: beta = %v", k, q, b)
				}
			}
			if n := len(Beta(p, k)); n > 175<<k {
				t.Errorf("level %d: %d squares", k, n)
			}
		}
	}
	for k := 7; k < 12; k++ {
		total += LevelSum(p, k)
	}
	t.Logf("circle total %.6f", total)
	near(t, "circle total", total, 9.30, 2)
}

func TestFourCorner(t *testing.T) {
	p := Corners(5)
	want := []float64{2.2476, 2.3721, 2.7432, 2.3633, 2.7228, 2.3285, 2.6436}
	for k, w := range want {
		s := LevelSum(p, k)
		t.Logf("four corners level %d: %.6f", k, s)
		near(t, "four corners", s, w, 4)
		if s < 0.25 {
			t.Errorf("level %d: the sum %v is less than 1/4", k, s)
		}
	}
}

// An L of two sides: only the squares near the corner have beta > 0.
func TestPolygon(t *testing.T) {
	var p []Point
	for i := 0; i < 1024; i++ {
		x := (float64(i) + 0.5) / 1024
		p = append(p, Point{x, 0.001}, Point{0.001, x})
	}
	for k := 2; k <= 6; k++ {
		n := 0
		for _, b := range Beta(p, k) {
			if b > 1e-9 {
				n++
			}
		}
		if n != 9 {
			t.Errorf("level %d: %d squares near the corner", k, n)
		}
	}
}

func TestShadow(t *testing.T) {
	pow := func(b, k int) int { return int(math.Round(math.Pow(float64(b), float64(k)))) }
	for k := 1; k <= 7; k++ {
		if Shadow(k, 1, 0) != pow(2, k) || Shadow(k, 1, 1) != 2*pow(3, k) {
			t.Errorf("stage %d: %d and %d", k, Shadow(k, 1, 0), Shadow(k, 1, 1))
		}
		if Shadow(k, 1, 2) != 3*pow(4, k) || Shadow(k, 2, 1) != 3*pow(4, k) {
			t.Errorf("stage %d: %d in direction arctan 2", k, Shadow(k, 1, 2))
		}
		if Shadow(k, 1, 8) != 6*pow(4, k) {
			t.Errorf("stage %d: %d in direction arctan 8", k, Shadow(k, 1, 8))
		}
		near(t, "arctan 2", Length(k, 1, 2), 3/math.Sqrt(5), 12)
	}
	for _, r := range []struct {
		p, q int
		want []float64
	}{
		{1, 0, []float64{0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625}},
		{1, 1, []float64{1.0607, 0.7955, 0.5966, 0.4475, 0.3356, 0.2517}},
		{1, 3, []float64{1.1068, 0.9487, 0.8103, 0.6917, 0.5905, 0.5040}},
		{1, 2, []float64{1.3416, 1.3416, 1.3416, 1.3416, 1.3416, 1.3416}},
	} {
		for i, w := range r.want {
			near(t, "projection", Length(i+1, r.p, r.q), w, 4)
		}
	}
	// The table of the exercise on the directions (1, q).
	for i, w := range []float64{0.2517, 1.3416, 0.5040, 0.2302, 0.3884, 0.5712, 0.6125, 0.7442} {
		near(t, "stage 6", Length(6, 1, i+1), w, 4)
	}
}

func TestMeanLength(t *testing.T) {
	for i, w := range []float64{1.050, 0.928, 0.844, 0.779, 0.726, 0.683} {
		m := MeanLength(i+1, 900)
		t.Logf("mean length, stage %d: %.5f", i+1, m)
		near(t, "mean length", m, w, 3)
	}
}

// The numbers of the opening section and of the square.
func TestConstants(t *testing.T) {
	near(t, "3/sqrt 5", 3/math.Sqrt(5), 1.3416, 4)
	near(t, "log 4/log 3", math.Log(4)/math.Log(3), 1.2619, 4)
	near(t, "arctan 2", math.Atan(2)*180/math.Pi, 63.4, 1)
	a := Point{1 / (2 * math.Sqrt(3)), 0.5}
	b := Point{1 - a.X, 0.5}
	d := func(u, v Point) float64 { return math.Hypot(u.X-v.X, u.Y-v.Y) }
	net := d(a, Point{0, 0}) + d(a, Point{0, 1}) + d(b, Point{1, 0}) + d(b, Point{1, 1}) + d(a, b)
	near(t, "net", net, 1+math.Sqrt(3), 12)
	near(t, "net", net, 2.732, 3)
	for k, want := range map[int]float64{16: 99.77, 17: 133.03} {
		near(t, "Koch", math.Pow(4.0/3, float64(k)), want, 2)
	}
	if e := math.Log(100) / math.Log(4.0/3); math.Trunc(1000*e) != 16007 {
		t.Errorf("length 100 at the exponent %.5f", e)
	}
}
