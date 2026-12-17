package atlas

import (
	"math"
	"math/rand"
	"testing"
)

func TestStereographicTransition(t *testing.T) {
	// The transition from the north chart to the south chart is u / |u|^2, with Jacobian determinant -1/|u|^4.
	rng := rand.New(rand.NewSource(1))
	for k := 0; k < 1000; k++ {
		u := Vec2{4*rng.Float64() - 2, 4*rng.Float64() - 2}
		r := u[0]*u[0] + u[1]*u[1]
		if r < 1e-2 {
			continue
		}
		got, ok := Transition(North, South, u)
		if !ok {
			t.Fatalf("u = %v: not in the overlap", u)
		}
		want := Inversion(u)
		if d := math.Hypot(got[0]-want[0], got[1]-want[1]); d > 1e-12*(1+1/r) {
			t.Errorf("u = %v: transition %v, want %v", u, got, want)
		}
		if _, det := Jacobian(North, South, u, 1e-6); math.Abs(det+1/(r*r)) > 1e-5*(1+1/(r*r)) {
			t.Errorf("u = %v: det %g, want %g", u, det, -1/(r*r))
		}
	}
	if _, ok := Transition(North, South, Vec2{}); ok {
		t.Error("the origin of the north chart is the south pole, which the south chart misses")
	}
}

func TestJacobianTable(t *testing.T) {
	// The numbers of the table of the text.
	for _, c := range []struct {
		u   Vec2
		det float64
	}{{Vec2{1, 0}, -1}, {Vec2{2, 0}, -1.0 / 16}, {Vec2{1, 1}, -0.25}, {Vec2{0.5, 0}, -16}} {
		j, det := Jacobian(North, South, c.u, 1e-6)
		if math.Abs(det-c.det) > 1e-6*math.Abs(c.det) {
			t.Errorf("u = %v: det %g, want %g", c.u, det, c.det)
		}
		t.Logf("u = %v: J = [[%.6f %.6f] [%.6f %.6f]], det %.6f", c.u, j[0][0], j[0][1], j[1][0], j[1][1], det)
	}
}

func TestGraphAtlas(t *testing.T) {
	// Each pair of the six graph charts with overlapping domains has an invertible transition map, and so does each
	// pair of a graph chart and a stereographic chart: the two atlases give one smooth structure.
	charts := append(GraphAtlas(), North, South)
	pairs := 0
	for _, a := range charts {
		for _, b := range charts {
			if a.Name == b.Name {
				continue
			}
			L := 1.0
			if a.Name == "north" || a.Name == "south" {
				L = 1.5
			}
			rep := Check(a, b, 40, L, 0.05)
			if rep.Samples == 0 {
				continue
			}
			pairs++
			if rep.MaxRoundup > 1e-12 {
				t.Errorf("%s: inverse off by %g", a.Name, rep.MaxRoundup)
			}
			if rep.MinAbsDet < 1e-3 {
				t.Errorf("%s -> %s: |det| as small as %g", rep.From, rep.To, rep.MinAbsDet)
			}
		}
	}
	// x+ and x- do not meet; the other 30 - 6 + 26 = 50 ordered pairs of the 8 charts do.
	if pairs != 50 {
		t.Errorf("%d ordered pairs of charts overlap, want 50", pairs)
	}
}

func TestGraphTransitionFormula(t *testing.T) {
	// From the chart z+ (coordinates (x, y)) to the chart x+ (coordinates (y, z)): (u, v) -> (v, sqrt(1 - u^2 - v^2)).
	a, b := Graph(2, 1), Graph(0, 1)
	u := Vec2{0.6, 0.0}
	got, ok := Transition(a, b, u)
	if !ok || math.Abs(got[0]-0) > 1e-15 || math.Abs(got[1]-0.8) > 1e-15 {
		t.Errorf("transition at (0.6, 0) = %v, %v; want (0, 0.8)", got, ok)
	}
	// Its Jacobian determinant is u / sqrt(1 - u^2 - v^2): 0.75 at (0.6, 0).
	if _, det := Jacobian(a, b, u, 1e-6); math.Abs(det-0.75) > 1e-6 {
		t.Errorf("det %g, want 0.75", det)
	}
}

func TestNorthToUpperGraph(t *testing.T) {
	// The exercise exr:smf-compute: from the north chart to the upper graph chart z+ the transition map is
	// 2u/(|u|^2 + 1) on |u| > 1, with the Jacobian determinant 4(1 - |u|^2)/(1 + |u|^2)^3.
	up := Graph(2, 1)
	rng := rand.New(rand.NewSource(5))
	for k := 0; k < 1000; k++ {
		u := Vec2{6*rng.Float64() - 3, 6*rng.Float64() - 3}
		r := u[0]*u[0] + u[1]*u[1]
		got, ok := Transition(North, up, u)
		if ok != (r > 1) {
			t.Fatalf("u = %v: in the overlap %v, want %v", u, ok, r > 1)
		}
		if !ok || r < 1.01 {
			continue
		}
		want := Vec2{2 * u[0] / (r + 1), 2 * u[1] / (r + 1)}
		if d := math.Hypot(got[0]-want[0], got[1]-want[1]); d > 1e-12 {
			t.Errorf("u = %v: transition %v, want %v", u, got, want)
		}
		wdet := 4 * (1 - r) / ((1 + r) * (1 + r) * (1 + r))
		if _, det := Jacobian(North, up, u, 1e-6); math.Abs(det-wdet) > 1e-6 {
			t.Errorf("u = %v: det %g, want %g", u, det, wdet)
		}
	}
	_, det := Jacobian(North, up, Vec2{2, 0}, 1e-6)
	t.Logf("u = (2, 0): det %.6f, closed form %.6f", det, 4*(1-4.0)/125)
}
