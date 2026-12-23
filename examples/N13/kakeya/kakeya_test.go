package kakeya

import (
	"math"
	"testing"
)

var first = Triangle{{0, 0}, {1, 0}, {0.5, 1}}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.10f, want %.10f", name, got, want)
	}
}

func relative(ratios []float64) float64 {
	return UnionArea(Tree(first, ratios)) / first.Area()
}

// Two triangles with known unions.
func TestUnionArea(t *testing.T) {
	shift := func(s Triangle, x, y float64) Triangle {
		for i := range s {
			s[i].X += x
			s[i].Y += y
		}
		return s
	}
	near(t, "one", UnionArea([]Triangle{first}), 0.5, 1e-12)
	near(t, "twice", UnionArea([]Triangle{first, first, first}), 0.5, 1e-12)
	near(t, "far", UnionArea([]Triangle{first, shift(first, 3, 0)}), 1, 1e-12)
	// The common part is the triangle made smaller by the factor 3/4.
	near(t, "shift", UnionArea([]Triangle{first, shift(first, 0.25, 0)}), 1-0.5*9/16, 1e-12)
	c := Triangle{{0, 0}, {2, 0}, {0, 2}} // ex:hkk-union
	near(t, "hand", UnionArea([]Triangle{c, shift(c, -1, 0)}), 3.5, 1e-12)
	// A square of two halves, and a triangle inside it.
	a, b := Triangle{{0, 0}, {1, 0}, {1, 1}}, Triangle{{0, 0}, {1, 1}, {0, 1}}
	near(t, "square", UnionArea([]Triangle{a, b, {{0.2, 0.2}, {0.8, 0.3}, {0.4, 0.9}}}), 1, 1e-12)
	// A hexagram: two triangles of area 1 have 4/3 of it.
	s := math.Sqrt(3)
	up, down := Triangle{{-1, -s / 3}, {1, -s / 3}, {0, 2 * s / 3}}, Triangle{{1, s / 3}, {-1, s / 3}, {0, -2 * s / 3}}
	near(t, "star", UnionArea([]Triangle{up, down})/up.Area(), 4.0/3, 1e-12)
}

// One step has the area a^2+2(1-a)^2 (lem:hkk-step).
func TestStep(t *testing.T) {
	for _, a := range []float64{0.5, 2.0 / 3, 0.75, 0.9} {
		near(t, "step", relative([]float64{a}), a*a+2*(1-a)*(1-a), 1e-12)
	}
	near(t, "three quarters", Bound([]float64{0.75}), 11.0/16, 1e-15)
}

// The table of ex:hkk-bound and the captions of the figures.
func TestAreaBelowBound(t *testing.T) {
	area := map[int]float64{2: 0.534, 4: 0.360, 5: 0.314, 6: 0.280, 10: 0.198}
	for k := 2; k <= 10; k++ {
		r := Constant(k)
		a, plan := relative(r), math.Pow(r[0], float64(2*k))+2*(1-r[0])
		if !(a < Bound(r) && Bound(r) < plan) {
			t.Errorf("k = %d: area %f, bounds %f %f", k, a, Bound(r), plan)
		}
		if want, ok := area[k]; ok {
			near(t, "area", a, want, 0.0005)
		}
		if k <= 10 {
			near(t, "equal steps", relative(Equal(k)), 2/float64(k+2), 1e-9)
		}
		near(t, "bound for equal steps", Bound(Equal(k)), 2/float64(k+2), 1e-12)
	}
	for _, c := range []struct {
		k                    int
		ratio, plan, smaller float64
	}{{5, 0.8363, 0.495, 0.346}, {10, 0.8859, 0.317, 0.210}, {20, 0.9261, 0.194, 0.123}, {50, 0.9613, 0.0967, 0.0587},
		{100, 0.9771, 0.0555, 0.0329}, {1000, 0.9966, 0.0079, 0.0045}} {
		a := Constant(c.k)[0]
		tol := 0.0005
		if c.k >= 50 {
			tol = 0.00005
		}
		near(t, "ratio", a, c.ratio, 0.00005)
		near(t, "plan", math.Pow(a, float64(2*c.k))+2*(1-a), c.plan, tol)
		near(t, "smaller", math.Pow(a, float64(2*c.k))+2*(1-a)/(1+a), c.smaller, tol)
	}
	// exr:hkk-three-steps
	r := []float64{0.75, 0.75, 0.75}
	near(t, "k = 3", math.Pow(0.75, 6)+0.5, 0.678, 0.0005)
	near(t, "k = 3, sum of the ears", Bound(r), 0.413, 0.0005)
	near(t, "k = 3, area", relative(r), 0.407, 0.0005)
}

// The thin triangles have all directions of the first one: they begin and end
// with its sides, and neighbors have a common direction. The bases stay in the
// first base, and the reflections at the vertices are disjoint.
func TestDirections(t *testing.T) {
	ts := Tree(first, Constant(6))
	side := func(s Triangle, i int) Point { return sub(s[2], s[i]) }
	same := func(p, q Point) {
		near(t, "direction", math.Hypot(p.X-q.X, p.Y-q.Y), 0, 1e-12)
	}
	same(side(ts[0], 0), side(first, 0))
	same(side(ts[len(ts)-1], 1), side(first, 1))
	for j := range ts {
		if j > 0 {
			same(side(ts[j-1], 1), side(ts[j], 0))
			if !(ts[j][2].X < ts[j-1][2].X) {
				t.Errorf("vertex %d is not left of vertex %d", j, j-1)
			}
		}
		if ts[j][0].X < -1e-12 || ts[j][1].X > 1+1e-12 {
			t.Errorf("base %d leaves the first base", j)
		}
	}
	all := 0.0
	up := make([]Triangle, len(ts))
	for j, s := range ts {
		for i, p := range s {
			up[j][i] = Point{2*s[2].X - p.X, 2*s[2].Y - p.Y}
		}
		all += up[j].Area()
	}
	near(t, "reflections", UnionArea(up), all, 1e-12)
	near(t, "reflections", all, first.Area(), 1e-12)
}

// Ratios with a smaller area than 2/(k+2), the least bound (exr:hkk-search).
func TestSmallerThanLeastBound(t *testing.T) {
	near(t, "k = 3", relative([]float64{2.0 / 3, 7.0 / 8, 2.0 / 3}), 1553.0/3888, 1e-12)
	near(t, "k = 4", relative([]float64{4.0 / 5, 2.0 / 3, 9.0 / 10, 2.0 / 3}), 3731.0/11250, 1e-12)
	near(t, "k = 6", relative([]float64{0.856, 0.760, 0.945, 0.660, 0.894, 0.681}), 0.248, 0.0005)
	for _, r := range [][]float64{{2.0 / 3, 7.0 / 8, 2.0 / 3}, {4.0 / 5, 2.0 / 3, 9.0 / 10, 2.0 / 3}, {0.856, 0.760, 0.945, 0.660, 0.894, 0.681}} {
		least := 2 / float64(len(r)+2)
		if a := relative(r); !(a < least && least < Bound(r)) {
			t.Errorf("k = %d: area %f, least bound %f, bound %f", len(r), a, least, Bound(r))
		}
		t.Logf("k = %d: area %.6f, bound %.6f", len(r), relative(r), Bound(r))
	}
}

// The search of exr:hkk-search.
func TestSearch(t *testing.T) {
	r, a := Search(first, Constant(6), 1e-3)
	near(t, "k = 6", a/first.Area(), 0.25, 0.0005)
	t.Logf("ratios %.3f, area %.6f", r, a/first.Area())
}
