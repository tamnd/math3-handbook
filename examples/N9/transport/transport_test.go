package transport

import (
	"math"
	"testing"
)

func bump(x float64) float64 { return math.Exp(-4 * x * x) }

func step(x float64) float64 {
	if x <= 0 {
		return 1
	}
	return 0
}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %g", name, got, want, tol)
	}
}

func bounds(u []float64) (lo, hi float64) {
	lo, hi = math.Inf(1), math.Inf(-1)
	for _, v := range u {
		lo, hi = math.Min(lo, v), math.Max(hi, v)
	}
	return lo, hi
}

// The numbers after the listing of alg:pfo-characteristics.
func TestCharacteristics(t *testing.T) {
	b := func(x []float64) []float64 { return []float64{x[0]} }
	g := func(x []float64) float64 { return math.Exp(-x[0] * x[0]) }
	x := []float64{2}
	want := math.Exp(-4 * math.Exp(-2))
	e10 := math.Abs(Characteristics(b, g, x, 1, 10) - want)
	e20 := math.Abs(Characteristics(b, g, x, 1, 20) - want)
	if e10 >= 1e-6 {
		t.Errorf("error with 10 steps = %g", e10)
	}
	near(t, "ratio of the errors", e10/e20, 16, 1.6)
	if x[0] != 2 {
		t.Error("the point was changed")
	}
}

// Question 3 of chk:pfo-flow: the particle turns by the angle pi.
func TestShear(t *testing.T) {
	b := func(x []float64) []float64 {
		w := 2 / (1 + x[0]*x[0] + x[1]*x[1])
		return []float64{-w * x[1], w * x[0]}
	}
	g := func(x []float64) float64 { return x[0] }
	near(t, "u(1,0,pi)", Characteristics(b, g, []float64{1, 0}, math.Pi, 200), -1, 1e-7)
}

// Part 1 of thm:pfo-upwind.
func TestUpwindBounds(t *testing.T) {
	data := map[string]func(float64) float64{
		"bump": bump, "step": step,
		"wave": func(x float64) float64 { return math.Sin(37 * x) },
	}
	for name, g := range data {
		u := make([]float64, 401)
		for j := range u {
			u[j] = g(float64(j-200) / 50)
		}
		lo, hi := bounds(u)
		for i := 1; i <= 10; i++ {
			l, m := bounds(Upwind(u, float64(i)/10, 100))
			if l < lo-1e-12 || m > hi+1e-12 {
				t.Errorf("%s, Courant number %d/10: [%g, %g] leaves [%g, %g]", name, i, l, m, lo, hi)
			}
		}
	}
}

// Part 2 of thm:pfo-upwind and the table of exr:pfo-order.
func TestUpwindOrder(t *testing.T) {
	for _, c := range []struct {
		lambda   float64
		sup, sum []float64
	}{
		{0.8, []float64{0.03775, 0.01942, 0.00985, 0.00496, 0.00249}, []float64{0.0784, 0.0559, 0.0397, 0.0281, 0.0199}},
		{0.5, []float64{0.08729, 0.04656, 0.02410, 0.01227, 0.00619}, []float64{0.1254, 0.0889, 0.0630, 0.0446, 0.0315}},
	} {
		last := 0.0
		for i := range c.sup {
			cells := 20 << i
			h := 1 / float64(cells)
			sup, _ := Errors(bump, cells, c.lambda)
			_, sum := Errors(step, cells, c.lambda)
			near(t, "largest error of the bump", sup, c.sup[i], 1e-5)
			near(t, "sum of the errors of the step", sum, c.sum[i], 1e-4)
			if bound := (1 - c.lambda) * 8 * h / 2; sup > bound {
				t.Errorf("error %g exceeds the bound %g", sup, bound)
			}
			if i > 0 {
				near(t, "ratio", last/sup, 2, 0.2)
			}
			last = sup
			sigma := math.Sqrt((1 - c.lambda) * h)
			if sum > sigma || sum < sigma/2 {
				t.Errorf("step error %g not in [%g, %g]", sum, sigma/2, sigma)
			}
		}
	}
	if sup, _ := Errors(bump, 40, 1); sup > 1e-15 {
		t.Errorf("Courant number 1: error %g", sup)
	}
}

// The numbers in fig:pfo-upwind and prop:pfo-centered.
func TestCentered(t *testing.T) {
	u := make([]float64, 201)
	for j := range u {
		if j < 100 {
			u[j] = 1
		}
	}
	lo, hi := bounds(Centered(u, 0.8, 10))
	near(t, "maximum of the centered scheme", hi, 3.16, 0.005)
	near(t, "minimum of the centered scheme", lo, -1.18, 0.005)

	for j := range u {
		u[j] = math.Cos(float64(j-100) * math.Pi / 2)
	}
	v := Centered(u, 0.8, 20)
	if got, want := math.Max(math.Abs(v[100]), math.Abs(v[101])), math.Pow(1.64, 10)/math.Sqrt2; got < want {
		t.Errorf("wave: %g, want at least %g", got, want)
	}
}

// ex:pfo-breaking-bump and ex:pfo-breaking-sine.
func TestBreakingTime(t *testing.T) {
	T, xi := BreakingTime(func(x float64) float64 { return -2 * x / math.Pow(1+x*x, 2) }, -5, 5, 100000)
	near(t, "breaking time of the bump", T, 8/(3*math.Sqrt(3)), 1e-8)
	near(t, "breaking time of the bump", T, 1.5396, 1e-4)
	near(t, "breaking place of the bump", xi+T/(1+xi*xi), math.Sqrt(3), 1e-4)
	T, _ = BreakingTime(math.Cos, 0, 2*math.Pi, 1000)
	near(t, "breaking time of the sine", T, 1, 1e-9)
	if T, _ = BreakingTime(func(x float64) float64 { return 1 / (1 + x*x) }, -5, 5, 1000); !math.IsInf(T, 1) {
		t.Errorf("arctan breaks at %g", T)
	}
}
