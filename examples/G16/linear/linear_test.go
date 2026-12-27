package linear

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.6f, want %.6f", name, got, want)
	}
}

// Order of the coordinates in R^4: q1, q2, p1, p2.
var (
	stretch = Diag(1./3, 1./3, 3, 3)
	squeeze = Diag(1./3, 3, 1./3, 3) // keeps the volume, not the form
	mixing  = Mat{{1, 0, 0, 1}, {0, 1, 1, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}
)

func TestShadows(t *testing.T) {
	if !IsSymplectic(stretch, 1e-12) || !IsSymplectic(mixing, 1e-12) || IsSymplectic(squeeze, 1e-12) {
		t.Fatal("wrong test for symplectic matrices")
	}
	near(t, "stretch q1 p1", Shadow(stretch, 0, 2, 1), math.Pi, 1e-12)
	near(t, "squeeze q1 p1", Shadow(squeeze, 0, 2, 1), .349, 5e-4)
	near(t, "mixing q1 p1", Shadow(mixing, 0, 2, 1), 4.443, 5e-4)
	near(t, "stretch q1 q2", Shadow(stretch, 0, 1, 1), .349, 5e-4)
	near(t, "shear by 3", Shadow(Mat{{1, 3}, {0, 1}}, 0, 1, 1), math.Pi, 1e-9)
	c := math.Sqrt(1e6 - 1)
	big := Mat{{1, 0, 0, c}, {0, 1, c, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}
	near(t, "area 1000 pi", Shadow(big, 0, 2, 1)/math.Pi, 1000, 1e-6)
	near(t, "check", Omega([]float64{1, 2, 0, 1}, []float64{0, 1, 3, -1}), 0, 0)
}

func TestWilliamson(t *testing.T) {
	inv := func(a ...float64) Mat {
		for i, x := range a {
			a[i] = 1 / (x * x)
		}
		return Diag(a...)
	}
	for _, c := range []struct {
		s    Mat
		want []float64
	}{
		{inv(1, 3, 2, 4), []float64{2, 12}},
		{inv(1, 2, 3, 4), []float64{3, 8}},
		{Mat{{2, 1, 0, 0}, {1, 2, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}, []float64{1 / math.Sqrt(3), 1}},
		{Diag(1, 9), []float64{1. / 3}},
		{Diag(1, 4), []float64{.5}},
	} {
		got := Williamson(c.s)
		for j := range c.want {
			near(t, "r^2", got[j], c.want[j], 1e-9)
		}
	}
	near(t, "area 1", math.Pi/math.Sqrt(3), 1.814, 5e-4)
	near(t, "area of the section", math.Pi/math.Sqrt2, 2.221, 5e-4)
	near(t, "complex section", 2*math.Pi*9/82, .690, 5e-4)
}

func TestPolar(t *testing.T) {
	u, s := Polar(Mat{{1, 1}, {0, 1}})
	r := math.Sqrt(5)
	want := []Mat{{{2 / r, 1 / r}, {-1 / r, 2 / r}}, {{2 / r, 1 / r}, {1 / r, 3 / r}}}
	for k, m := range []Mat{u, s} {
		for i := range m {
			for j := range m[i] {
				near(t, "entry", m[i][j], want[k][i][j], 1e-9)
			}
		}
	}
	near(t, "angle", math.Atan2(-u[1][0], u[0][0])*180/math.Pi, 26.57, 5e-3)
	w, _ := Eigen(s)
	near(t, "large", math.Max(w[0], w[1]), 1.618, 5e-4)
	near(t, "small", math.Min(w[0], w[1]), .618, 5e-4)
}

func TestSymplecticBasis(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for k := 0; k < 50; k++ {
		m := New(6, 6)
		for i := range m {
			for j := range m {
				m[i][j] = rng.NormFloat64()
			}
		}
		w := Mul(T(m), T(J0(3)), m) // w(a, b) = a^T w b
		p, err := SymplecticBasis(w)
		if err != nil {
			t.Fatal(err)
		}
		g := Mul(T(p), w, p)
		for i := range g {
			for j := range g {
				near(t, "form", g[i][j], J0(3)[j][i], 1e-7)
			}
		}
	}
	z := [][]float64{{1, 0, 0, 1}, {0, 1, 1, 0}}
	p, err := SymplecticBasis(T(J0(2)), z...)
	if err != nil || !IsSymplectic(p, 1e-9) {
		t.Fatal("no basis that starts with a Lagrangian plane", err)
	}
	for k := range z {
		for i := range z[k] {
			near(t, "first vectors", p[i][k], z[k][i], 1e-9)
		}
	}
}

// line returns the frame of the line with the angle a.
func line(a float64) Mat { return Mat{{math.Cos(a)}, {math.Sin(a)}} }

// sum returns the frame of a direct sum of two lines.
func sum(a, b float64) Mat {
	return Mat{{math.Cos(a), 0}, {0, math.Cos(b)}, {math.Sin(a), 0}, {0, math.Sin(b)}}
}

// turn returns diag(e^{ia}, e^{ib}) as a real matrix.
func turn(a, b float64) Mat {
	return Mat{
		{math.Cos(a), 0, -math.Sin(a), 0}, {0, math.Cos(b), 0, -math.Sin(b)},
		{math.Sin(a), 0, math.Cos(a), 0}, {0, math.Sin(b), 0, math.Cos(b)},
	}
}

func TestIndices(t *testing.T) {
	pi := math.Pi
	for _, c := range []struct {
		name string
		loop func(float64) Mat
		want int
	}{
		{"half turn", func(t float64) Mat { return line(pi * t) }, 1},
		{"clockwise", func(t float64) Mat { return line(-pi * t) }, -1},
		{"swing", func(t float64) Mat { return line(pi / 3 * math.Sin(2*pi*t)) }, 0},
		{"one line turns", func(t float64) Mat { return sum(pi*t, 0) }, 1},
		{"both turn", func(t float64) Mat { return sum(pi*t, pi*t) }, 2},
		{"check", func(t float64) Mat { return sum(2*pi*t, -pi*t) }, 1},
		{"flow", func(t float64) Mat { return sum(-2*pi*t, -2*pi*t) }, -4},
	} {
		if got := LagrangianIndex(c.loop, 200); got != c.want {
			t.Errorf("%s: got %d, want %d", c.name, got, c.want)
		}
	}
	a := Mul(mixing, stretch)
	for _, c := range []struct {
		x, y float64
		want int
	}{{1, 0, 1}, {2, -1, 1}, {-1, -1, -2}} {
		loop := func(t float64) Mat { return Mul(a, turn(2*pi*c.x*t, 2*pi*c.y*t)) }
		if got := GroupIndex(loop, 400); got != c.want {
			t.Errorf("group: got %d, want %d", got, c.want)
		}
		moved := func(t float64) Mat { return Mul(loop(t), sum(pi*t, 0)) }
		if got := LagrangianIndex(moved, 400); got != 1+2*c.want {
			t.Errorf("rule 3: got %d, want %d", got, 1+2*c.want)
		}
	}
	if x := Rho(line(pi / 4)); cmplx.Abs(x-1i) > 1e-12 {
		t.Errorf("rho of the line of 1 + i: %v", x)
	}
}

func TestTriple(t *testing.T) {
	a, b, c := line(0), line(math.Pi/3), line(2*math.Pi/3)
	if TripleIndex(a, b, c) != 1 || TripleIndex(b, a, c) != -1 || TripleIndex(a, b, a) != 0 {
		t.Error("wrong index of three lines")
	}
}

// randomMap returns a product of six shears with symmetric random blocks.
func randomMap(rng *rand.Rand) Mat {
	p := Diag(1, 1, 1, 1)
	for k := 0; k < 6; k++ {
		s := Diag(1, 1, 1, 1)
		a, b, c := rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64()
		if k%2 == 0 {
			s[0][2], s[0][3], s[1][2], s[1][3] = a, b, b, c
		} else {
			s[2][0], s[2][1], s[3][0], s[3][1] = a, b, b, c
		}
		p = Mul(p, s)
	}
	return p
}

func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	m := New(4, 4)
	for i := range m {
		for j := range m {
			m[i][j] = rng.NormFloat64()
		}
	}
	s := Mul(T(m), m)
	r := Williamson(s)
	t.Logf("r1^2 = %.4f, r2^2 = %.4f", r[0], r[1])
	worst := 0.0
	for k := 0; k < 100; k++ {
		p := randomMap(rng)
		x := Williamson(Mul(T(p), s, p))
		worst = math.Max(worst, math.Max(math.Abs(x[0]/r[0]-1), math.Abs(x[1]/r[1]-1)))
	}
	t.Logf("largest relative change %.1e", worst)
	if worst > 1e-3 {
		t.Errorf("the numbers change by the factor %g", worst)
	}
	good, bad := math.Inf(1), math.Inf(1)
	for k := 0; k < 10000; k++ {
		p := randomMap(rng)
		good = math.Min(good, Shadow(p, 0, 2, 1))
		bad = math.Min(bad, Shadow(p, 0, 1, 1))
	}
	t.Logf("smallest shadows: %.6f pi and %.4f pi", good/math.Pi, bad/math.Pi)
	if good < math.Pi*(1-1e-9) || bad > math.Pi/2 {
		t.Error("the shadow theorem fails")
	}
}
