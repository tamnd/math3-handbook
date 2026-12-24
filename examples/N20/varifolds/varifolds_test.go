package varifolds

import (
	"fmt"
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.8f, want %.8f", what, got, want)
	}
}

// printed checks a number as the text prints it.
func printed(t *testing.T, format string, x float64, want string) {
	t.Helper()
	if got := fmt.Sprintf(format, x); got != want {
		t.Errorf("got %s (%.8f), want %s", got, x, want)
	}
}

// angles returns the cosines of the angles between the edges at the corner i.
func angles(s Shape, i int) (cos []float64) {
	var u []Vec
	for _, c := range s.Cells {
		if c[0] == i || c[1] == i {
			e := sub(s.P[c[0]+c[1]-i], s.P[i])
			u = append(u, add(Vec{}, e, 1/norm(e)))
		}
	}
	for a := range u {
		for b := range a {
			cos = append(cos, dot(u[a], u[b]))
		}
	}
	return cos
}

func TestGradient(t *testing.T) {
	r := rand.New(rand.NewSource(10))
	for _, s := range []Shape{Tube(1, 7, 3), Network(make([]Vec, 5), 2, [][]int{{0, 2}, {1, 2}, {2, 3}, {3, 4}})} {
		for i := range s.P {
			s.P[i] = add(s.P[i], Vec{r.Float64(), r.Float64(), r.Float64()}, 0.3)
		}
		_, g, _ := s.Measure(s.P)
		for i := range s.P {
			for k := range 3 {
				p, q := append([]Vec{}, s.P...), append([]Vec{}, s.P...)
				p[i][k] += 1e-5
				q[i][k] -= 1e-5
				a, _, _ := s.Measure(p)
				b, _, _ := s.Measure(q)
				if s.Fixed[i] {
					a, b = 0, 0
				}
				near(t, "gradient", g[i][k], (a-b)/2e-5, 1e-8)
			}
		}
	}
}

func square(w, h float64) []Vec {
	return []Vec{{-w / 2, -h / 2}, {-w / 2, h / 2}, {w / 2, -h / 2}, {w / 2, h / 2}}
}

func TestSquareNetwork(t *testing.T) {
	s := Network(append(square(1, 1), Vec{-0.1, 0.05}, Vec{0.1, 0}), 4, [][]int{{0, 4}, {1, 4}, {4, 5}, {5, 2}, {5, 3}})
	length, done := s.Descend(1e-6, 1e-3, 100000)
	if !done {
		t.Fatal("no end")
	}
	near(t, "length", length, 1+math.Sqrt(3), 1e-12)
	for _, i := range []int{4, 5} {
		for _, c := range angles(s, i) {
			near(t, "cosine", c, -0.5, 1e-5)
		}
	}
	printed(t, "%.4f", length, "2.7321")
	printed(t, "%.4f", 2*math.Sqrt2, "2.8284")
}

// A rectangle has two networks with triple points if its sides are nearly
// equal. For the sides 1 and 0.5 only one is left, and the other one collapses.
func TestRectangleNetworks(t *testing.T) {
	for _, c := range []struct {
		w, h float64
		done bool
	}{{1.5, 1, true}, {1, 1.5, true}, {1, 0.5, true}, {0.5, 1, false}} {
		s := Network(append(square(c.w, c.h), Vec{-0.1, 0}, Vec{0.1, 0}), 4, [][]int{{0, 4}, {1, 4}, {4, 5}, {5, 2}, {5, 3}})
		length, done := s.Descend(1e-6, 1e-3, 100000)
		if done != c.done {
			t.Errorf("sides %v, %v: done = %v", c.w, c.h, done)
		}
		if done {
			near(t, "length", length, c.w+math.Sqrt(3)*c.h, 1e-10)
		} else if d := norm(sub(s.P[4], s.P[5])); d >= 1e-3 {
			t.Errorf("the triple points have the distance %v", d)
		} else {
			near(t, "crossing", length, 2*math.Hypot(c.w, c.h), 2e-3)
		}
	}
	printed(t, "%.4f", 1.5+math.Sqrt(3), "3.2321")
	printed(t, "%.4f", 1+1.5*math.Sqrt(3), "3.5981")
	printed(t, "%.4f", 1+math.Sqrt(3)/2, "1.8660")
	printed(t, "%.4f", math.Sqrt(5), "2.2361")
}

func TestCatenoid(t *testing.T) {
	c := Neck(1)
	near(t, "neck", c*math.Cosh(0.5/c), 1, 1e-12)
	exact := CatenoidArea(c, 1)
	printed(t, "%.4f", c, "0.8483")
	printed(t, "%.4f", exact, "5.9918")
	printed(t, "%.4f", 2*math.Pi, "6.2832")
	for _, x := range []struct {
		k, j int
		want string
	}{{12, 4, "5.9546"}, {24, 8, "5.9828"}} {
		s := Tube(1, x.k, x.j)
		area, done := s.Descend(1e-4, 1e-6, 20000)
		if !done {
			t.Fatal("no end")
		}
		printed(t, "%.4f", area, x.want)
		waist := norm(Vec{s.P[x.k*x.j/2][0], s.P[x.k*x.j/2][1]})
		t.Logf("%d %d area %.6f error %.6f waist %.6f", x.k, x.j, area, exact-area, waist)
	}
	far := Farthest()
	printed(t, "%.4f", far, "1.3255")
	s := Tube(1.4, 12, 4)
	if _, done := s.Descend(1e-4, 1e-3, 20000); done {
		t.Error("a surface with zero gradient for h = 1.4")
	}
}

func TestCatenoidRatio(t *testing.T) {
	for _, x := range []struct {
		r    float64
		want string
	}{{0.1, "1.001"}, {1, "1.113"}, {2, "1.455"}, {5, "1.749"}, {10, "1.875"}, {20, "1.948"}} {
		a, b := CatenoidRatio(x.r, 200000), CatenoidRatio(x.r, 100000)
		near(t, "steps", a, b, 1e-4)
		printed(t, "%.3f", a, x.want)
		t.Logf("r = %v ratio %.6f", x.r, a)
	}
	last := 1.0
	for r := 0.25; r < 20; r *= 1.3 {
		q := CatenoidRatio(r, 20000)
		if q < last-1e-4 || q > 2 {
			t.Errorf("ratio %v at %v after %v", q, r, last)
		}
		last = q
	}
}

func TestCircleSign(t *testing.T) {
	const radius, n = 2.0, 2000
	var p []Vec
	for i := range n {
		w := 2 * math.Pi * float64(i) / n
		p = append(p, Vec{radius * math.Cos(w), radius * math.Sin(w)})
	}
	// For the field x the first variation is the length, 2 pi R.
	near(t, "circle", -PolygonVariation(p, func(v Vec) Vec { return v }), 2*math.Pi*radius, 1e-4)
}

func TestSaddleExcess(t *testing.T) {
	for _, e := range []float64{0.01, 0.1} {
		q := SaddleExcess(e, 1, 500) / (math.Pi * e * e)
		t.Logf("e = %v quotient %.6f", e, q)
		near(t, "quotient", q, 1, e*e)
		printed(t, "%.4f", q, map[float64]string{0.01: "1.0000", 0.1: "0.9943"}[e])
	}
	near(t, "scaling", SaddleExcess(0.01, 2, 400)/SaddleExcess(0.01, 1, 400), 4, 1e-2)
}
