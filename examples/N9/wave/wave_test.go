package wave

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N9/laplace"
)

func zero(Point) float64        { return 0 }
func noGrad(Point) Point        { return Point{} }
func near(a, b, e float64) bool { return math.Abs(a-b) <= e }

func norm2(p Point) float64 { return p[0]*p[0] + p[1]*p[1] + p[2]*p[2] }

// ball is 1 in the unit ball and 0 elsewhere.
func ball(p Point) float64 {
	if norm2(p) < 1 {
		return 1
	}
	return 0
}

// plane returns the error of the rule for the plane wave cos(x.e - t).
func plane(m int) float64 {
	e := Point{1. / 3, 2. / 3, 2. / 3}
	dot := func(p Point) float64 { return p[0]*e[0] + p[1]*e[1] + p[2]*e[2] }
	g := func(p Point) float64 { return math.Cos(dot(p)) }
	h := func(p Point) float64 { return math.Sin(dot(p)) }
	grad := func(p Point) Point {
		s := -math.Sin(dot(p))
		return Point{s * e[0], s * e[1], s * e[2]}
	}
	x := Point{0.3, -0.2, 0.5}
	return math.Abs(Kirchhoff(g, grad, h, x, 2, m) - math.Cos(dot(x)-2))
}

func TestPlaneWave(t *testing.T) {
	if e := plane(12); e > 1e-9 {
		t.Errorf("error %g for m = 12", e)
	}
}

// The case g = 0, h = |x|^2 of chk:pwv-kirchhoff: u = t|x|^2 + t^3.
func TestSquare(t *testing.T) {
	x := Point{0.3, -0.7, 1.1}
	for _, s := range []float64{0.5, 1, 3} {
		want := s*norm2(x) + s*s*s
		if u := Kirchhoff(zero, noGrad, norm2, x, s, 6); !near(u, want, 1e-12*want) {
			t.Errorf("t = %g: %g, want %g", s, u, want)
		}
	}
}

// ex:pwv-sound: (1 - (d-t)^2)/(4d) for |d - t| <= 1.
func TestSoundFromBall(t *testing.T) {
	x := Point{0, 0, 5}
	u := Kirchhoff(zero, noGrad, ball, x, 5, 400)
	t.Logf("m = 400, t = 5: %.6f", u)
	if !near(u, 0.0489, 5e-5) {
		t.Errorf("u = %g, want 0.0489, with the exact value 0.05", u)
	}
	for _, s := range []float64{4.5, 5.5} {
		want := (1 - (5-s)*(5-s)) / 20
		if u := Kirchhoff(zero, noGrad, ball, x, s, 400); !near(u, want, 2e-3) {
			t.Errorf("t = %g: %g, want %g", s, u, want)
		}
	}
	for _, s := range []float64{3.9, 6.1, 9} {
		if u := Kirchhoff(zero, noGrad, ball, x, s, 60); u != 0 {
			t.Errorf("t = %g: %g, want 0", s, u)
		}
	}
}

// ex:pwv-focus: the values at the center are gamma + t gamma'.
func TestFocus(t *testing.T) {
	gamma := func(s float64) float64 { return math.Pow(math.Max(0, 1-(s-3)*(s-3)), 4) }
	slope := func(s float64) float64 {
		return -8 * (s - 3) * math.Pow(math.Max(0, 1-(s-3)*(s-3)), 3)
	}
	g := func(p Point) float64 { return gamma(math.Sqrt(norm2(p))) }
	grad := func(p Point) Point {
		r := math.Sqrt(norm2(p))
		if r == 0 {
			return Point{}
		}
		k := slope(r) / r
		return Point{k * p[0], k * p[1], k * p[2]}
	}
	for _, c := range []struct{ t, want float64 }{{1.5, 0}, {2.667, 5.62}, {3.414, -5.96}, {4, 0}, {5, 0}} {
		if u := Kirchhoff(g, grad, zero, Point{}, c.t, 8); !near(u, c.want, 0.005) {
			t.Errorf("t = %g: %g, want %g", c.t, u, c.want)
		}
	}
	// Away from the center, against eq:pwv-radial.
	for _, c := range []struct{ r, t, want float64 }{{2, 5, -0.75}, {8, 5, 0.1875}, {1.5, 1.5, 1}} {
		if u := Kirchhoff(g, grad, zero, Point{0, c.r, 0}, c.t, 100); !near(u, c.want, 2e-3) {
			t.Errorf("r = %g, t = %g: %g, want %g", c.r, c.t, u, c.want)
		}
	}
}

// eq:pwv-five for g = 0, h = |x|^2: M_h = |x|^2 + t^2, and the solution in
// R^5 is t|x|^2 + (5/3)t^3. This checks the arithmetic of exr:pwv-five.
func TestFiveDimensions(t *testing.T) {
	const s, r2, e = 1.3, 0.7, 1e-4
	n := func(t float64) float64 { return t * t * t * (r2 + t*t) }
	u := (n(s+e) - n(s-e)) / (2 * e) / (3 * s)
	if want := s*r2 + 5*s*s*s/3; !near(u, want, 1e-6) {
		t.Errorf("u = %g, want %g", u, want)
	}
}

// solve runs the scheme for g on the grid points from -n to n, with h = 0.
func solve(g func(float64) float64, delta, lambda float64, n, steps int) []float64 {
	row := make([]float64, 2*n+1)
	for j := range row {
		row[j] = g(float64(j-n) * delta)
	}
	return Leapfrog(row, Start(row, make([]float64, len(row)), lambda, lambda*delta), lambda, steps)
}

func bump(x float64) float64 { return math.Pow(math.Max(0, 1-x*x), 3) }

func TestExactAtOne(t *testing.T) {
	for _, k := range []int{1, 2, 18, 29} {
		s := 0.1 * float64(k)
		for i, u := range solve(bump, 0.1, 1, 40, k) {
			x := float64(i-40) * 0.1
			if want := (bump(x+s) + bump(x-s)) / 2; !near(u, want, 1e-12) {
				t.Errorf("k = %d, x = %g: %g, want %g", k, x, u, want)
			}
		}
	}
}

// The rows of fig:pwv-leapfrog.
func TestFigure(t *testing.T) {
	lo, hi := 0.0, 0.0
	for _, u := range solve(bump, 0.1, 1.05, 40, 18) {
		lo, hi = math.Min(lo, u), math.Max(hi, u)
	}
	t.Logf("lambda = 1.05: %.4f to %.4f", lo, hi)
	if !near(lo, -2.997, 1e-3) || !near(hi, 3.023, 1e-3) {
		t.Errorf("range %g to %g", lo, hi)
	}
}

// Row number k of the pattern (-1)^(j+k) q^k, and its growth.
func TestPattern(t *testing.T) {
	for _, lambda := range []float64{1.05, 1.5, 2} {
		s := lambda + math.Sqrt(lambda*lambda-1)
		q := s * s
		pattern := func(k int) []float64 {
			row := make([]float64, 41)
			for j := range row {
				row[j] = math.Pow(q, float64(k)) * float64(1-2*((j+k)%2))
			}
			return row
		}
		got, want := Leapfrog(pattern(0), pattern(1), lambda, 5), pattern(5)
		for j := 5; j <= 35; j++ {
			if !near(got[j], want[j], 1e-9*math.Abs(want[j])) {
				t.Errorf("lambda = %g, j = %d: %g, want %g", lambda, j, got[j], want[j])
			}
		}
	}
}

// Part 1 of exr:pwv-order.
func TestOrder(t *testing.T) {
	exact := func(x, s float64) float64 {
		return math.Sin(math.Pi*x)*math.Cos(math.Pi*s) + math.Sin(3*math.Pi*x)*math.Cos(3*math.Pi*s)/2
	}
	errorAt := func(lambda float64, n int) float64 {
		row := make([]float64, n+1)
		for j := range row {
			row[j] = exact(float64(j)/float64(n), 0)
		}
		row[0], row[n] = 0, 0
		first := Start(row, make([]float64, n+1), lambda, lambda/float64(n))
		k := int(math.Round(0.75 * float64(n) / lambda))
		worst := 0.0
		for j, u := range Leapfrog(row, first, lambda, k) {
			worst = math.Max(worst, math.Abs(u-exact(float64(j)/float64(n), 0.75)))
		}
		return worst
	}
	last := 0.0
	want := []float64{1.73e-2, 4.47e-3, 1.12e-3, 2.81e-4}
	for i, n := range []int{20, 40, 80, 160} {
		half, one := errorAt(0.5, n), errorAt(1, n)
		if !near(half/want[i], 1, 5e-3) {
			t.Errorf("N = %d: error %g for lambda = 1/2", n, half)
		}
		t.Logf("N = %d: lambda 1/2: %.3e, ratio %.3f; lambda 1: %.1e", n, half, last/half, one)
		if one > 1e-14 {
			t.Errorf("N = %d: error %g for lambda = 1", n, one)
		}
		if last > 0 && !near(math.Log2(last/half), 2, 0.1) {
			t.Errorf("N = %d: order %g", n, math.Log2(last/half))
		}
		last = half
	}
}

// Part 2 of exr:pwv-order.
func TestGrowth(t *testing.T) {
	row := make([]float64, 401)
	row[200] = 1
	norm := func(k int) float64 {
		sum := 0.0
		for _, u := range Leapfrog(row, row, 1.05, k) {
			sum += u * u
		}
		return math.Sqrt(sum)
	}
	for _, c := range []struct {
		k    int
		want float64
	}{{50, 1.8678}, {100, 1.8726}, {150, 1.8742}} {
		if r := norm(c.k+1) / norm(c.k); !near(r, c.want, 1e-4) {
			t.Errorf("k = %d: ratio %g, want %g", c.k, r, c.want)
		}
	}
}

// ex:pwv-flat-sound, by the method of descent: the sound in R^2 is the sound
// in R^3 of a cylinder. The integral over the disc uses polar coordinates
// around the point x, and rho = t sin a.
func TestFlatSound(t *testing.T) {
	const d, n = 5.0, 20000
	value := func(s float64) float64 {
		a0, a1 := math.Asin((d-1)/s), math.Pi/2
		if s > d+1 {
			a1 = math.Asin((d + 1) / s)
		}
		sum := 0.0
		for i := 0; i < n; i++ {
			rho := s * math.Sin(a0+(a1-a0)*(float64(i)+0.5)/n)
			c := math.Max(-1, math.Min(1, (rho*rho+d*d-1)/(2*rho*d)))
			sum += rho * 2 * math.Acos(c)
		}
		return sum * (a1 - a0) / n / (2 * math.Pi)
	}
	for _, c := range []struct{ t, want float64 }{{5, 0.1736}, {6, 0.1828}, {10, 0.0580}, {20, 0.0258}} {
		if u := value(c.t); !near(u, c.want, 6e-5) {
			t.Errorf("t = %g: %g, want %g", c.t, u, c.want)
		}
	}
	// The same from the cylinder in R^3, with a coarse rule.
	cylinder := func(p Point) float64 {
		if p[0]*p[0]+p[1]*p[1] < 1 {
			return 1
		}
		return 0
	}
	if u := 10 * laplace.Mean(cylinder, Point{d, 0, 0}, 10, 400); !near(u, 0.0580, 2e-3) {
		t.Errorf("cylinder: %g, want 0.0580", u)
	}
}

// The table of ex:pwv-plucked.
func TestPlucked(t *testing.T) {
	g := func(x float64) float64 {
		x = math.Mod(math.Mod(x, 2)+2, 2)
		if x > 1 {
			x = 2 - x
			return -math.Min(4*x, 4*(1-x)/3)
		}
		return math.Min(4*x, 4*(1-x)/3)
	}
	table := map[float64][8]float64{
		0.25: {3, 1, -1, -1, -1, -1, -1, 1},
		0.5:  {2, 2, 0, -2, -2, -2, 0, 2},
		0.75: {1, 1, 1, -1, -3, -1, 1, 1},
	}
	for x, row := range table {
		for k, third := range row {
			s := float64(k) / 4
			if u := (g(x+s) + g(x-s)) / 2; !near(u, third/3, 1e-12) {
				t.Errorf("x = %g, t = %g: %g, want %g", x, s, u, third/3)
			}
		}
	}
}
