package eigen

import (
	"math"
	"sort"
	"testing"
)

const j01 = 2.404825557695773

func TestDrift(t *testing.T) {
	for _, b := range []float64{0, 4, -4, 12} {
		low, high, v, steps := Principal(Drift(b, 800), 1e-7)
		want := math.Pi*math.Pi + b*b/4
		if low > high || math.Abs(low-want) > 1e-3 {
			t.Errorf("b = %v: %v to %v after %d steps, want %v", b, low, high, steps, want)
		}
		// The eigenfunction is a multiple of e^(bx/2) sin(pi x).
		top := 0.0
		g := func(i int) float64 {
			x := float64(i+1) / 800
			return math.Exp(b*x/2) * math.Sin(math.Pi*x)
		}
		for i := range v {
			top = math.Max(top, g(i))
		}
		for i := range v {
			if math.Abs(v[i]-g(i)/top) > 1e-3 {
				t.Fatalf("b = %v: wrong eigenfunction at %d", b, i)
			}
		}
	}
}

// The bounds in each step, as in the table of the text.
func TestBounds(t *testing.T) {
	l := Drift(4, 800)
	exact := 2 * 800 * 800 * (1 - math.Sqrt(1-4.0/(800*800))*math.Cos(math.Pi/800))
	oldLow, oldHigh := 0.0, math.Inf(1)
	for _, tol := range []float64{1e9, 10, 1, 1e-1, 1e-2, 1e-4, 1e-6} {
		low, high, _, steps := Principal(l, tol)
		t.Logf("steps %2d  low %.6f  high %.6f", steps, low, high)
		if low > exact+1e-6 || high < exact-1e-6 || low < oldLow-1e-6 || high > oldHigh+1e-6 {
			t.Errorf("bounds %v, %v around %v", low, high, exact)
		}
		oldLow, oldHigh = low, high
	}
}

func TestHadamard(t *testing.T) {
	l := func(R float64) float64 {
		low, high, _, _ := Principal(Disc(R, 1000), 1e-8)
		return (low + high) / 2
	}
	if v := l(1); math.Abs(v-j01*j01) > 1e-4 {
		t.Errorf("disc: %v", v)
	}
	d := 1e-3
	if v := (l(1+d) - l(1-d)) / (2 * d); math.Abs(v+2*j01*j01) > 1e-3 {
		t.Errorf("derivative %v, want %v", v, -2*j01*j01)
	}
}

func TestProducts(t *testing.T) {
	for j := 1; j <= 5; j++ {
		for k := 1; k <= 5; k++ {
			u := Grid(func(x, y float64) float64 {
				return math.Sin(float64(j)*x) * math.Sin(float64(k)*y)
			}, math.Pi, math.Pi, 60)
			if c := NodalDomains(u, 1e-9); c != j*k {
				t.Errorf("(%d, %d): %d domains", j, k, c)
			}
		}
	}
}

func TestSquareTen(t *testing.T) {
	for _, c := range []struct {
		t    float64
		want int
	}{{0, 3}, {0.25, 3}, {0.5, 2}, {1, 2}, {-0.5, 3}, {-1, 4}, {3.5, 3}} {
		u := Grid(func(x, y float64) float64 {
			return math.Sin(x)*math.Sin(3*y) + c.t*math.Sin(3*x)*math.Sin(y)
		}, math.Pi, math.Pi, 240)
		n := NodalDomains(u, 1e-9)
		t.Logf("t = %v: %d", c.t, n)
		if n != c.want {
			t.Errorf("t = %v: %d domains, want %d", c.t, n, c.want)
		}
	}
}

// The first fifty eigenvalues of the rectangle with the sides 1 and sqrt 2.
func TestRectangle(t *testing.T) {
	type mode struct{ j, k, v int }
	var m []mode
	for j := 1; j < 12; j++ {
		for k := 1; k < 16; k++ {
			m = append(m, mode{j, k, 2*j*j + k*k})
		}
	}
	sort.SliceStable(m, func(a, b int) bool { return m[a].v < m[b].v })
	for i, q := range m[:50] {
		u := Grid(func(x, y float64) float64 {
			return math.Sin(float64(q.j)*math.Pi*x) * math.Sin(float64(q.k)*math.Pi*y/math.Sqrt2)
		}, 1, math.Sqrt2, 120)
		c := NodalDomains(u, 1e-9)
		place := i + 1
		for place > 1 && m[place-2].v == q.v {
			place--
		}
		t.Logf("%2d (%d,%2d) %3d  %2d  %2d", place, q.j, q.k, q.v, c, place-c)
		if c != q.j*q.k || c > place {
			t.Errorf("mode %v: %d domains", q, c)
		}
	}
}
