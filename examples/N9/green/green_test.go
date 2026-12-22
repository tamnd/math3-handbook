package green

import (
	"math"
	"testing"
)

// brick is the ellipsoid of the chapter, with the semi-axes 1, 0.8 and 0.6.
var brick = Point{1, 0.8, 0.6}

func one(Point) float64 { return 1 }

func TestMass(t *testing.T) {
	for _, x := range []Point{{}, {0.2, 0, 0}, {0.3, 0.4, 0}, {0, 0.48, 0.64}} {
		if got := Poisson(one, x, 80); math.Abs(got-1) > 1e-9 {
			t.Errorf("mass at %v = %v", x, got)
		}
	}
}

func TestHotHalfOnAxis(t *testing.T) {
	if got := HotHalfAxis(0.5); math.Abs(got-0.8291796) > 5e-8 {
		t.Errorf("closed form = %.10f", got)
	}
	for _, h := range []float64{-0.8, -0.5, 0.1, 0.5, 0.8} {
		got, want := Poisson(HotHalf, Point{0, 0, h}, 80), HotHalfAxis(h)
		if math.Abs(got-want) > 1e-9 {
			t.Errorf("h = %v: %.10f, want %.10f", h, got, want)
		}
	}
	for _, m := range []int{4, 8, 16, 32} {
		got := Poisson(HotHalf, Point{0, 0, 0.5}, m)
		t.Logf("m = %2d: %.10f, error %.1e", m, got, got-HotHalfAxis(0.5))
	}
	for _, m := range []int{4, 8, 16, 32, 64} {
		got := Poisson(HotHalf, Point{0, 0, 0.95}, m)
		t.Logf("h = 0.95, m = %2d: %.10f, error %.1e", m, got, got-HotHalfAxis(0.95))
	}
}

func TestHarmonicPolynomials(t *testing.T) {
	polynomials := []func(p Point) float64{
		one,
		func(p Point) float64 { return p[0] },
		func(p Point) float64 { return p[1] },
		func(p Point) float64 { return p[2] },
		func(p Point) float64 { return p[0] * p[1] },
		func(p Point) float64 { return p[1] * p[2] },
		func(p Point) float64 { return p[2] * p[0] },
		func(p Point) float64 { return p[0]*p[0] - p[1]*p[1] },
		func(p Point) float64 { return 2*p[2]*p[2] - p[0]*p[0] - p[1]*p[1] },
	}
	for i, p := range polynomials {
		for _, x := range []Point{{0.1, 0.2, 0.3}, {-0.5, 0.3, 0.2}, {0.4, -0.4, -0.5}} {
			if got := Poisson(p, x, 80); math.Abs(got-p(x)) > 1e-9 {
				t.Errorf("polynomial %d at %v: %v, want %v", i, x, got, p(x))
			}
		}
	}
}

// inside returns points of the ellipsoid on smaller copies of its boundary.
func inside() []Point {
	points := []Point{{}}
	for _, s := range []float64{0.2, 0.4, 0.6, 0.8, 0.95} {
		points = append(points, Spread(300, brick, s)...)
	}
	return points
}

// TestSquare fits the data x^2. The solution is
// x^2 + c(1 - x^2/a1^2 - y^2/a2^2 - z^2/a3^2) with 1/c = sum 1/ai^2.
func TestSquare(t *testing.T) {
	c := 1 / (1/(brick[0]*brick[0]) + 1/(brick[1]*brick[1]) + 1/(brick[2]*brick[2]))
	g := func(p Point) float64 { return p[0] * p[0] }
	exact := func(p Point) float64 {
		q := 1.0
		for i := range p {
			q -= p[i] * p[i] / (brick[i] * brick[i])
		}
		return p[0]*p[0] + c*q
	}
	t.Logf("exact value at the center %.8f", c)
	best := 1.0
	for _, scale := range []float64{1.5, 2, 3, 4} {
		for _, k := range []int{25, 50, 100, 200} {
			sources := Spread(k, brick, scale)
			q := Fit(g, Spread(4*k, brick, 1), sources)
			edge := MaxError(g, q, sources, Spread(5000, brick, 1))
			in := MaxError(exact, q, sources, inside())
			t.Logf("scale %.1f, %3d charges: center %.8f, boundary error %.1e, inside %.1e",
				scale, k, Potential(q, sources, Point{}), edge, in)
			if in > edge {
				t.Errorf("inside error %v above boundary error %v", in, edge)
			}
			best = math.Min(best, edge)
		}
	}
	if best > 1e-5 {
		t.Errorf("best boundary error %v", best)
	}
}

// TestGreen computes the Green's function of the ellipsoid for two poles.
func TestGreen(t *testing.T) {
	a, b := Point{0.3, 0, 0}, Point{-0.2, 0.3, 0.1}
	for _, k := range []int{50, 100, 200} {
		sources := Spread(k, brick, 1.7)
		points, check := Spread(4*k, brick, 1), Spread(5000, brick, 1)
		green := func(x, y Point) (value, edge float64) {
			g := func(p Point) float64 { return Phi(p, x) }
			q := Fit(g, points, sources)
			return Phi(x, y) - Potential(q, sources, y), MaxError(g, q, sources, check)
		}
		ab, e1 := green(a, b)
		ba, e2 := green(b, a)
		t.Logf("%3d charges: G(a,b) = %.8f, G(b,a) = %.8f, errors %.1e %.1e", k, ab, ba, e1, e2)
		if math.Abs(ab-ba) > e1+e2 || ab <= 0 {
			t.Errorf("%d charges: %v and %v", k, ab, ba)
		}
	}
}
