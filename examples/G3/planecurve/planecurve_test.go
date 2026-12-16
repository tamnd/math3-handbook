package planecurve

import (
	"math"
	"math/rand"
	"sort"
	"testing"
)

func circle(t float64) Pt { return Pt{math.Cos(t), math.Sin(t)} }

// A circle run once, once backwards and twice has the rotation index 1, -1 and 2.
func TestCircleIndex(t *testing.T) {
	cases := []struct {
		f    func(float64) Pt
		want int
	}{
		{circle, 1},
		{func(s float64) Pt { return circle(-s) }, -1},
		{func(s float64) Pt { return circle(2 * s) }, 2},
	}
	for i, c := range cases {
		r, k := RotationIndex(Sample(c.f, 1000))
		if k != c.want || math.Abs(r-float64(c.want)) > 1e-9 {
			t.Fatalf("case %d: got %v %v, want %v", i, r, k, c.want)
		}
	}
}

// The figure eight has the rotation index 0, and the limacon with its inner loop has 2.
func TestEightAndLimacon(t *testing.T) {
	eight := func(s float64) Pt { return Pt{math.Sin(s), math.Sin(s) * math.Cos(s)} }
	limacon := func(s float64) Pt {
		r := 0.5 + math.Cos(s)
		return Pt{r * math.Cos(s), r * math.Sin(s)}
	}
	if _, k := RotationIndex(Sample(eight, 1000)); k != 0 {
		t.Fatalf("eight: %d", k)
	}
	if _, k := RotationIndex(Sample(limacon, 1000)); k != 2 {
		t.Fatalf("limacon: %d", k)
	}
}

// The curve e^{it} + a e^{3it} has the rotation index 1 for a < 1/3 and 3 for a > 1/3.
func TestEpicycle(t *testing.T) {
	for _, c := range []struct {
		a    float64
		want int
	}{{0.2, 1}, {0.3, 1}, {0.5, 3}} {
		f := func(s float64) Pt { return Pt{math.Cos(s) + c.a*math.Cos(3*s), math.Sin(s) + c.a*math.Sin(3*s)} }
		r, k := RotationIndex(Sample(f, 2000))
		t.Logf("a = %v: sum/2pi = %.12f, index %d", c.a, r, k)
		if k != c.want {
			t.Fatalf("a = %v: %d, want %d", c.a, k, c.want)
		}
	}
}

// The angle function of a circle grows by 2 pi / n at each vertex.
func TestAngles(t *testing.T) {
	n := 12
	th := Angles(Sample(circle, n))
	for i := 1; i < n; i++ {
		if math.Abs(th[i]-th[i-1]-2*math.Pi/float64(n)) > 1e-12 {
			t.Fatalf("step %d: %v", i, th[i]-th[i-1])
		}
	}
}

// The regular n-gon has the isoperimetric ratio pi / (n tan(pi/n)).
func TestRegularPolygons(t *testing.T) {
	prev := 0.0
	for n := 3; n <= 12; n++ {
		q := IsoRatio(Sample(circle, n))
		want := math.Pi / (float64(n) * math.Tan(math.Pi/float64(n)))
		if math.Abs(q-want) > 1e-12 || q <= prev {
			t.Fatalf("n = %d: %v, want %v", n, q, want)
		}
		if n == 3 || n == 4 || n == 6 || n == 12 {
			t.Logf("n = %d: ratio %.6f", n, q)
		}
		prev = q
	}
}

// The ellipse (2 cos t, sin t): area 2 pi, curvature 2 at t = 0 and 1/4 at t = pi/2, four vertices.
func TestEllipse(t *testing.T) {
	n := 2000
	p := Sample(func(s float64) Pt { return Pt{2 * math.Cos(s), math.Sin(s)} }, n)
	if a := Area(p); math.Abs(a-2*math.Pi)/(2*math.Pi) > 1e-5 {
		t.Fatalf("area %v", a)
	}
	k := Curvature(p)
	if math.Abs(k[0]-2) > 1e-3 || math.Abs(k[n/4]-0.25) > 1e-3 {
		t.Fatalf("curvature %v %v", k[0], k[n/4])
	}
	v := Vertices(k)
	if len(v) != 4 || v[0] != 0 || v[1] != n/4 || v[2] != n/2 || v[3] != 3*n/4 {
		t.Fatalf("vertices %v", v)
	}
	t.Logf("ellipse: area %.8f, kappa(0) %.6f, kappa(pi/2) %.6f, ratio %.6f", Area(p), k[0], k[n/4], IsoRatio(p))
}

// maxGap returns the largest gap between neighbouring sorted angles, including the gap across 2*pi.
func maxGap(ang []float64) float64 {
	g := ang[0] + 2*math.Pi - ang[len(ang)-1]
	for i := 1; i < len(ang); i++ {
		g = math.Max(g, ang[i]-ang[i-1])
	}
	return g
}

// Star-shaped random polygons have the isoperimetric ratio below that of the regular polygon with as many sides.
func TestRandomPolygons(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, n := range []int{5, 8, 20} {
		best := 0.0
		for trial := 0; trial < 1000; trial++ {
			ang := make([]float64, n)
			for i := range ang {
				ang[i] = 2 * math.Pi * rng.Float64()
			}
			sort.Float64s(ang)
			if maxGap(ang) > math.Pi {
				continue // the origin is outside, and the polygon may cross itself
			}
			p := make([]Pt, n)
			for i, a := range ang {
				r := 0.5 + rng.Float64()
				p[i] = Pt{r * math.Cos(a), r * math.Sin(a)}
			}
			best = math.Max(best, IsoRatio(p))
		}
		reg := math.Pi / (float64(n) * math.Tan(math.Pi/float64(n)))
		t.Logf("n = %d: best random ratio %.4f, regular %.4f", n, best, reg)
		if best >= reg {
			t.Fatalf("n = %d: a random polygon beats the regular one", n)
		}
	}
}
