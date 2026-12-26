package moser

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func TestKepler(t *testing.T) {
	near(t, "x for X = 1/4", Kepler(1, 0.25), 0.17835, 5e-6)
	for _, s := range []float64{0.25, 0.5, 1} {
		for v := 0.0; v < 1; v += 0.07 {
			x := Kepler(s, v)
			near(t, "xi(x)", x+s*math.Sin(2*math.Pi*x)/(4*math.Pi), v, 1e-14)
		}
	}
}

// The path from f = 1 + cos(2 pi x)/2 to 1 on the torus: the map at the time
// 1 is the explicit map xi_1, with the determinant f.
func TestTorus(t *testing.T) {
	f := func(x, y float64) float64 { return 1 + math.Cos(2*math.Pi*x)/2 }
	a := func(x, y float64) float64 { return -math.Sin(2*math.Pi*x) / (4 * math.Pi) }
	b := func(x, y float64) float64 { return 0 }
	g := func(x, y float64) (float64, float64) { return Map(f, a, b, x, y, 200) }
	for x := 0.03; x < 1; x += 0.11 {
		u, v := g(x, 0.4)
		near(t, "xi_1", u, x+math.Sin(2*math.Pi*x)/(4*math.Pi), 1e-9)
		near(t, "y", v, 0.4, 0)
		near(t, "Kepler after xi_1", Kepler(1, u), x, 1e-9)
		near(t, "det", Det(g, x, 0.4, 1e-3), f(x, 0.4), 1e-8)
	}
}

func TestSquare(t *testing.T) {
	g := func(x, y float64) (float64, float64) { return Map(Wave, WaveA, WaveB, x, y, 200) }
	for x := 0.05; x < 1; x += 0.15 {
		for y := 0.05; y < 1; y += 0.15 {
			near(t, "det", Det(g, x, y, 1e-3), Wave(x, y), 1e-8)
			const h = 1e-4
			div := (WaveA(x+h, y) - WaveA(x-h, y) + WaveB(x, y+h) - WaveB(x, y-h)) / (2 * h)
			near(t, "d beta", div, 1-Wave(x, y), 1e-6)
		}
	}
	for s := 0.0; s <= 1; s += 0.125 {
		for _, p := range [][2]float64{{0, s}, {1, s}, {s, 0}, {s, 1}} {
			u, v := g(p[0], p[1])
			near(t, "boundary", math.Hypot(u-p[0], v-p[1]), 0, 1e-15)
		}
	}
	u, v := g(0.25, 0.25)
	near(t, "u", u, 0.28550, 5e-6)
	near(t, "v", v, 0.28550, 5e-6)
	near(t, "det at 1/4", Det(g, 0.25, 0.25, 1e-3), 1.5, 1e-8)
	near(t, "det at (1/4, 3/4)", Det(g, 0.25, 0.75, 1e-3), 0.5, 1e-8)
}

// The unit vectors of C^n over the real numbers, in the order 1, i.
func unit(n, k int) []complex128 {
	e := make([]complex128, n)
	e[k/2] = 1
	if k%2 == 1 {
		e[k/2] = 1i
	}
	return e
}

func TestFubiniStudy(t *testing.T) {
	const h = 1e-3
	for _, z := range [][]complex128{{0.3 + 0.4i}, {-0.7i}, {0}, {0.2 - 0.5i, 0.4 + 0.3i}, {0.1i, 0.8}} {
		n := len(z)
		diff := func(k int) []complex128 {
			at := func(s float64) []complex128 {
				p := append([]complex128(nil), z...)
				for i, c := range unit(n, k) {
					p[i] += complex(s*h, 0) * c
				}
				return Ball(p)
			}
			a, b, c, d := at(1), at(-1), at(2), at(-2)
			for i := range a {
				a[i] = (8*(a[i]-b[i]) - (c[i] - d[i])) / (12 * h)
			}
			return a
		}
		for j := 0; j < 2*n; j++ {
			for k := 0; k < 2*n; k++ {
				want := 0.0
				if j/2 == k/2 {
					want = float64(k - j)
				}
				near(t, "pullback by the ball map", FubiniStudy(Ball(z), diff(j), diff(k)), want, 1e-8)
			}
		}
	}
	// The area of the disc |w| < R by the midpoint rule.
	for _, r := range []float64{1, 2, 10} {
		s, m := 0.0, 200000
		for i := 0; i < m; i++ {
			x := (float64(i) + 0.5) * r / float64(m)
			w := []complex128{complex(x, 0)}
			s += 2 * math.Pi * x * FubiniStudy(w, []complex128{1}, []complex128{1i}) * r / float64(m)
		}
		near(t, "area", s, math.Pi*r*r/(1+r*r), 1e-7)
	}
}

func TestNilmanifold(t *testing.T) {
	g, h := Gamma{1, -2, 3, 1}, Gamma{-4, 5, 2, 0}
	p := [4]float64{0.25, 0.5, -0.75, 2}
	if g.Mul(h).Apply(p) != g.Apply(h.Apply(p)) || g.Mul(g.Inv()) != (Gamma{}) {
		t.Error("the product is not the composition")
	}
	c := g.Mul(h).Mul(g.Inv()).Mul(h.Inv())
	if c != (Gamma{0, 0, 1*5 - (-4)*(-2), 0}) {
		t.Errorf("commutator %v", c)
	}
	if r := AbelianRank(); r != 3 {
		t.Errorf("rank %d", r)
	}
	if b := InvariantBetti(); b != [5]int{1, 3, 4, 3, 1} {
		t.Errorf("Betti numbers %v", b)
	}
	// omega = e_1 e_2 + e_3 e_4 is closed, and its square is 2 e_1 e_2 e_3 e_4.
	var w [16]float64
	w[3], w[12] = 1, 1
	if D(w) != [16]float64{} {
		t.Error("omega is not closed")
	}
	s, q := wedge(3, 12)
	s2, q2 := wedge(12, 3)
	if s+s2 != 2 || q != 15 || q2 != 15 {
		t.Error("omega^2 is not 2 e_1 e_2 e_3 e_4")
	}
	var e4 [16]float64
	e4[8] = 1
	if d := D(e4); d[6] != -1 {
		t.Errorf("de_4 = %v", d)
	}
}
