package fixedpoints

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func check(t *testing.T, name string, got, want []Point, tol float64) {
	t.Helper()
	if len(got) != len(want) {
		t.Fatalf("%s: %d points, want %d: %v", name, len(got), len(want), got)
	}
	for i, p := range got {
		q := want[i]
		near(t, name+" value", p.Value, q.Value, tol)
		if p.Index != q.Index {
			t.Errorf("%s: index %d of %v, want %d", name, p.Index, p, q.Index)
		}
	}
}

// mixing is the motion of the opening figure: four shears.
func mixing(a float64) []Step {
	return []Step{Shears(a, 0, a, 0), Shears(a, 0.25, a, 0.25)}
}

func TestDerivatives(t *testing.T) {
	steps := []Step{Scale(0.05, Three), Shears(0.3, 0.1, 0.2, 0.7), Scale(-0.04, Three)}
	x, y := []float64{0.1, 0.35, 0.8}, []float64{0.6, 0.22, 0.47}
	g, h := Derivatives(steps, x, y)
	const d = 1e-5
	at := func(i int, e float64) *float64 {
		w := &x[i%3]
		if i >= 3 {
			w = &y[i-3]
		}
		*w += e
		return w
	}
	for i := 0; i < 6; i++ {
		at(i, d)
		p, gp := Action(steps, x, y), first(Derivatives(steps, x, y))
		at(i, -2*d)
		m, gm := Action(steps, x, y), first(Derivatives(steps, x, y))
		at(i, d)
		near(t, "gradient", (p-m)/(2*d), g[i], 1e-8)
		for j := 0; j < 6; j++ {
			near(t, "Hessian", (gp[j]-gm[j])/(2*d), h[j][i], 1e-7)
		}
	}
}

func first(g []float64, _ [][]float64) []float64 { return g }

// The generating function of a flow: V = <y, x' - x> - integral(y dx - H dt)
// has the two partial derivatives of its definition, and it is close to t H.
func TestFlowFunction(t *testing.T) {
	const e, T = 0.05, 1.0
	H := Scale(e, Three)
	v := func(x1, y float64) (float64, float64, float64) {
		x := x1
		var a, b, s float64
		for i := 0; i < 60; i++ {
			a, b, s = Flow(H, x, y, T, 200)
			x += x1 - a
		}
		return y*(x1-x) - s, x1 - x, b - y
	}
	const d = 1e-4
	x1, y := 0.31, 0.62
	V, dx, dy := v(x1, y)
	p, _, _ := v(x1, y+d)
	m, _, _ := v(x1, y-d)
	near(t, "V_y", (p-m)/(2*d), dx, 1e-7)
	p, _, _ = v(x1+d, y)
	m, _, _ = v(x1-d, y)
	near(t, "V_x", (p-m)/(2*d), -dy, 1e-7)
	near(t, "V and tH", V, H(x1, y).V*T, 0.02)
	q, _, _ := v(x1+1, y)
	near(t, "period in x'", q, V, 1e-9)
	q, _, _ = v(x1, y+1)
	near(t, "period in y", q, V, 1e-9)
}

// H = 0.01 (cos 2 pi x + cos 2 pi y) in two equal steps with V = H/2.
func TestTwoSteps(t *testing.T) {
	const e = 0.01
	s := Shears(-e*math.Pi, 0, -e*math.Pi, 0)
	near(t, "V", s(0, 0).V, e, 1e-15)
	got := Critical([]Step{s, s}, 12)
	check(t, "two steps", got, []Point{{Value: -2 * e, Index: 1}, {Value: 0, Index: 2}, {Value: 0, Index: 2}, {Value: 2 * e, Index: 3}}, 1e-12)
	for _, p := range got {
		near(t, "2x", 2*p.X, math.Round(2*p.X), 1e-9)
		near(t, "2y", 2*p.Y, math.Round(2*p.Y), 1e-9)
		if (p.Det > 0) != (p.Index != 2) {
			t.Errorf("sign of the determinant at %v", p)
		}
	}
}

// Four shears of the amplitude 0.4 and less.
func TestMixing(t *testing.T) {
	want := []Point{{Value: -0.22000, Index: 0}, {Value: -0.21317, Index: 1}, {Value: -0.21317, Index: 1},
		{Value: 0.03698, Index: 2}, {Value: 0.03698, Index: 2}, {Value: 0.04316, Index: 1},
		{Value: 0.0625, Index: 2}, {Value: 0.0625, Index: 2}, {Value: 0.0625, Index: 2}, {Value: 0.0625, Index: 2},
		{Value: 0.09062, Index: 3}, {Value: 0.09062, Index: 3}, {Value: 0.09062, Index: 3}, {Value: 0.09062, Index: 3}}
	got := Critical(mixing(0.4), 24)
	check(t, "mixing", got, want, 6e-6)
	sum := 0
	for _, p := range got {
		sum += 1 - 2*(p.Index%2)
		x, y := Path(mixing(0.4), p.X, p.Y)
		near(t, "closed x", x[2], x[0], 1e-9)
		near(t, "closed y", y[2], y[0], 1e-9)
	}
	if sum != 0 {
		t.Errorf("sum of signs %d", sum)
	}
	if n := len(Critical(mixing(0.4), 60)); n != 14 {
		t.Errorf("fine grid: %d points", n)
	}
	for _, c := range []struct {
		a float64
		n int
	}{{0.1, 4}, {0.2, 4}, {0.3, 12}} {
		if n := len(Critical(mixing(c.a), 24)); n != c.n {
			t.Errorf("amplitude %v: %d points, want %d", c.a, n, c.n)
		}
	}
}

// The exercise with four steps.
func TestFourSteps(t *testing.T) {
	var steps []Step
	for j := 0; j < 4; j++ {
		steps = append(steps, Shears(0.2, float64(j)/4, 0.2, float64(j)/8))
	}
	got := Critical(steps, 24)
	check(t, "four steps", got, []Point{{Value: -0.11479, Index: 3}, {Value: -0.03147, Index: 4}, {Value: 0.03147, Index: 4}, {Value: 0.11479, Index: 5}}, 6e-6)
	for i, w := range [][2]float64{{0.2169, 0.3520}, {0.4067, 0.9090}, {0.8265, 0.5910}, {0.7478, 0.1480}} {
		near(t, "x", got[i].X, w[0], 6e-5)
		near(t, "y", got[i].Y, w[1], 6e-5)
	}
}

func TestThree(t *testing.T) {
	near(t, "value", Three(1.0/3, 1.0/3).V, math.Pow(3, 1.5)/8, 1e-15)
	near(t, "value", Three(1.0/3, 1.0/3).V, 0.6495, 5e-5)
	near(t, "value", Three(2.0/3, 2.0/3).V, -0.6495, 5e-5)
	near(t, "period", Three(0.3, 1.45).V, Three(0.3, 0.45).V, 1e-14)

	for i, w := range []struct {
		x, y float64
		n    int
	}{{0, 0, -2}, {1.0 / 3, 1.0 / 3, 1}, {2.0 / 3, 2.0 / 3, 1}} {
		j := Three(w.x, w.y)
		near(t, "f_x", j.X, 0, 1e-14)
		near(t, "f_y", j.Y, 0, 1e-14)
		if n := FieldIndex(Three, w.x, w.y, 0.05); n != w.n {
			t.Errorf("point %d: field index %d, want %d", i, n, w.n)
		}
	}
	// One step of the flow has no other fixed point on a grid.
	const e = 0.01
	least := math.Inf(1)
	for i := 0; i < 60; i++ {
		for k := 0; k < 60; k++ {
			x, y := (float64(i)+0.5)/60, (float64(k)+0.5)/60
			a, b, _ := Flow(Scale(e, Three), x, y, 1, 40)
			j := Three(x, y)
			r := math.Hypot(a-x, b-y) / (e * math.Hypot(j.X, j.Y))
			least = math.Min(least, r)
		}
	}
	if least < 0.8 {
		t.Errorf("displacement ratio %v", least)
	}
}
