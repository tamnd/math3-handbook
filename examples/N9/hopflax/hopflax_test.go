package hopflax

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.17g, want %.17g within %g", name, got, want, tol)
	}
}

// line returns the values of g at the points -w, -w + h, ..., w.
func line(g func(float64) float64, w float64, m int) (v []float64, h float64) {
	h = w / float64(m)
	for i := -m; i <= m; i++ {
		v = append(v, g(float64(i)*h))
	}
	return v, h
}

// ramp is the solution for g = |x|, corner the solution for g = -|x|.
func ramp(x, t float64) float64 {
	if math.Abs(x) >= t {
		return math.Abs(x) - t/2
	}
	return x * x / (2 * t)
}

func corner(x, t float64) float64 { return -math.Abs(x) - t/2 }

// The two worked solutions, at the grid points whose minimum lies in the grid.
func TestWorkedSolutions(t *testing.T) {
	const w, m = 4.0, 400
	up, h := line(math.Abs, w, m)
	down, _ := line(func(x float64) float64 { return -math.Abs(x) }, w, m)
	for _, time := range []float64{0.5, 1, 1.5} {
		a, b := HopfLax(up, h, time), HopfLax(down, h, time)
		for i := range a {
			x := float64(i-m) * h
			if math.Abs(x) > w-time {
				continue
			}
			near(t, "u for |x|", a[i], ramp(x, time), 1e-12)
			near(t, "u for -|x|", b[i], corner(x, time), 1e-12)
		}
	}
}

func TestEnvelopeEqualsDirect(t *testing.T) {
	rng := rand.New(rand.NewSource(9))
	for trial := 0; trial < 200; trial++ {
		g := make([]float64, 1+rng.Intn(120))
		for i := range g {
			g[i] = 3 * rng.NormFloat64()
		}
		h, time := 0.01+rng.Float64(), 0.01+3*rng.Float64()
		a, b := HopfLax(g, h, time), Direct(g, h, time)
		for i := range a {
			near(t, "envelope", a[i], b[i], 1e-9*(1+math.Abs(b[i])))
		}
	}
}

// The error of the minimum over the grid is between 0 and Kh + h^2/(8t).
func TestGridError(t *testing.T) {
	const time = 1.0 / 3
	for _, m := range []int{40, 80, 160, 320} {
		g, h := line(math.Abs, 2, m)
		u, worst := HopfLax(g, h, time), 0.0
		for i := range u {
			x := float64(i-m) * h
			if math.Abs(x) > 1 {
				continue
			}
			e := u[i] - ramp(x, time)
			if e < -1e-12 || e > h+h*h/(8*time)+1e-12 {
				t.Errorf("h = %g, x = %g: error %g", h, x, e)
			}
			worst = math.Max(worst, e)
		}
		t.Logf("grid h = %g: worst error %.3e, bound %.3e", h, worst, h+h*h/(8*time))
	}
}

// Two steps in time give the values of one step with the double length, up to
// the errors of the grid.
func TestStepsInTime(t *testing.T) {
	g, h := line(func(x float64) float64 { return math.Abs(math.Sin(3 * x)) }, 6, 2400)
	one, two := HopfLax(g, h, 0.8), HopfLax(HopfLax(g, h, 0.4), h, 0.4)
	for i := 1200; i <= 3600; i++ {
		near(t, "two steps", two[i], one[i], 4*3*h)
	}
}

func TestSweeping(t *testing.T) {
	for _, n := range []int{20, 40, 80, 160, 320} {
		h := 1 / float64(n)
		_, worst, rounds := Distance([][2]float64{{0.5, 0.5}}, n)
		t.Logf("one point, n = %d: error %.5f, error/(h|log h|) %.4f, rounds %d", n, worst, worst/(h*math.Abs(math.Log(h))), rounds)
		if worst > 0.5*h*math.Abs(math.Log(h)) {
			t.Errorf("n = %d: error %g", n, worst)
		}
		p := [][2]float64{{0.2, 0.3}, {0.8, 0.4}, {0.4, 0.9}}
		_, worst, rounds = Distance(p, n)
		t.Logf("three points, n = %d: error %.5f, error/(h|log h|) %.4f, rounds %d", n, worst, worst/(h*math.Abs(math.Log(h))), rounds)
		if worst > 0.5*h*math.Abs(math.Log(h)) {
			t.Errorf("n = %d: error %g", n, worst)
		}
	}
}

// The value next to a corner of three known points, computed by hand.
func TestUpdate(t *testing.T) {
	near(t, "diagonal", update(1, 1, 1), 1+math.Sqrt2/2, 1e-15)
	near(t, "one side", update(0, 5, 1), 1, 0)
	near(t, "infinite", update(math.Inf(1), 0, 0.5), 0.5, 0)
	if !math.IsInf(update(math.Inf(1), math.Inf(1), 1), 1) {
		t.Error("two infinite neighbors must give an infinite value")
	}
}

// Without convexity of L two steps can give less than one step: the exercise
// with L(q) = (q^2 - 1)^2 and g(x) = 2|x|, at x = 0 and t = 1.
func TestNotConvex(t *testing.T) {
	l := func(q float64) float64 { return (q*q - 1) * (q*q - 1) }
	step := func(f func(float64) float64, x, s float64) float64 {
		v := math.Inf(1)
		for i := -800; i <= 800; i++ {
			y := x + float64(i)/400
			v = math.Min(v, s*l((x-y)/s)+f(y))
		}
		return v
	}
	g := func(x float64) float64 { return 2 * math.Abs(x) }
	near(t, "one step", step(g, 0, 1), 1, 1e-12)
	near(t, "two steps", step(func(x float64) float64 { return step(g, x, 0.5) }, 0, 0.5), 0, 1e-12)
}
