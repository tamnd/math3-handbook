package covering

import (
	"math"
	"testing"
)

// near checks a number that the chapter prints with the given decimals.
func near(t *testing.T, name string, got, want float64, decimals int) {
	t.Helper()
	if math.Abs(got-want) > 0.5000001*math.Pow(10, -float64(decimals)) {
		t.Errorf("%s = %v, the chapter has %v", name, got, want)
	}
}

// check tests the two properties of the covering theorem and the bound 9^2.
func check(t *testing.T, d []Disc, families [][]int) {
	t.Helper()
	if len(families) > 81 {
		t.Errorf("%d families", len(families))
	}
	for _, f := range families {
		for a, i := range f {
			for _, k := range f[:a] {
				if dist(d[i], d[k]) <= d[i].R+d[k].R {
					t.Fatalf("the discs %d and %d meet", i, k)
				}
			}
		}
	}
	for i := range d {
		covered := false
		for _, f := range families {
			for _, k := range f {
				covered = covered || dist(d[i], d[k]) <= d[k].R
			}
		}
		if !covered {
			t.Fatalf("the center %d is not covered", i)
		}
	}
}

func chosen(families [][]int) (n int) {
	for _, f := range families {
		n += len(f)
	}
	return n
}

func TestGreedyTable(t *testing.T) {
	for _, c := range []struct{ m, families, discs int }{{60, 4, 18}, {100, 4, 19}, {1000, 5, 22}, {10000, 6, 22}} {
		d := Random(c.m, 1, 0.05, 0.2)
		f := Greedy(d)
		check(t, d, f)
		if len(f) != c.families || chosen(f) != c.discs {
			t.Errorf("m = %d: %d families with %d discs", c.m, len(f), chosen(f))
		}
	}
}

func TestGreedyRandom(t *testing.T) {
	for start := int64(1); start <= 40; start++ {
		for _, b := range []float64{0.05, 0.2, 1} {
			d := Random(300, start, 0, b)
			check(t, d, Greedy(d))
		}
	}
	if len(Greedy(nil)) != 0 {
		t.Error("no centers need no families")
	}
}

func TestEightIntervals(t *testing.T) {
	x := []float64{1, 2, 3, 4, 6, 7, 9, 10}
	r := []float64{1, 1.2, 0.6, 2, 1.9, 0.5, 1.6, 1}
	d := make([]Disc, len(x))
	for i := range d {
		d[i] = Disc{x[i], 0, r[i]}
	}
	f := Greedy(d)
	check(t, d, f)
	if len(f) != 2 || f[0][0] != 3 || f[0][1] != 6 || f[1][0] != 0 || f[1][1] != 5 {
		t.Errorf("families %v", f)
	}
}

func TestSquaredDiameters(t *testing.T) {
	for _, c := range []struct{ h, squares, hexagons float64 }{
		{0.1, 2.4, 2.2}, {0.01, 2.0464, 1.594}, {0.001, 2.0045, 1.5448},
	} {
		near(t, "squares", Squares(c.h), c.squares, 4)
		near(t, "hexagons", Hexagons(c.h), c.hexagons, 4)
	}
	near(t, "triangle", 4/math.Sqrt(3), 2.309, 3)
	near(t, "hexagon", 8/(3*math.Sqrt(3)), 1.540, 3)
	near(t, "disc", 4/math.Pi, 1.273, 3)
}

func TestConstants(t *testing.T) {
	for s, want := range []float64{1, 2, math.Pi, 4 * math.Pi / 3, math.Pi * math.Pi / 2, 8 * math.Pi * math.Pi / 15} {
		near(t, "omega", Omega(float64(s)), want, 12)
	}
	near(t, "omega_4", Omega(4), 4.935, 3)
	near(t, "omega_5", Omega(5), 5.264, 3)
	s := math.Log(2) / math.Log(3)
	near(t, "dimension", s, 0.6309, 4)
	near(t, "Cantor set", Omega(s)/math.Pow(2, s), 1.0351, 4)
	near(t, "2^-s", math.Pow(2, -s), 0.6458, 4)
	near(t, "(3/4)^s", math.Pow(0.75, s), 0.8340, 4)
	near(t, "(3/2)^s", math.Pow(1.5, s), 1.2915, 4)
	top := 0.0
	for s := 0.0; s < 6; s += 0.001 {
		top = math.Max(top, Omega(s)/math.Pow(2, s))
	}
	near(t, "largest constant", top, 1.039, 3)
}

func TestAreas(t *testing.T) {
	area := (math.Pi - math.Sqrt(3)) / 2
	near(t, "Reuleaux", area, 0.7048, 4)
	near(t, "Reuleaux", 1/area, 1.419, 3)
	near(t, "Reuleaux and disc", 4*area/math.Pi, 0.897, 3)
	near(t, "disc", math.Pi/4, 0.7854, 4)
	near(t, "smallest radius", 1/math.Sqrt(3), 0.577, 3)
	near(t, "smallest diameter", 2/math.Sqrt(math.Pi), 1.128, 3)
	for k, want := range []float64{1.571, 1.122, 1.026, 1.006} {
		near(t, "square cover", 1+(math.Pi/2-1)*math.Pow(1-math.Pi/4, float64(k)), want, 3)
	}
	near(t, "gap", 1-math.Pi/4, 0.215, 3)
	k := 0
	for p := 1.0; p >= 0.5; k++ {
		p *= 71. / 72
	}
	if k != 50 {
		t.Errorf("%d rounds", k)
	}
	near(t, "many balls", 2/math.Sqrt(3), 1.1547, 4)
}

// TestExerciseRandom checks the table in the solution on random discs with radii between 0 and 0.1.
func TestExerciseRandom(t *testing.T) {
	for _, c := range []struct{ m, families, discs int }{{100, 3, 49}, {1000, 6, 76}, {10000, 6, 74}} {
		d := Random(c.m, 1, 0, 0.1)
		f := Greedy(d)
		check(t, d, f)
		if len(f) != c.families || chosen(f) != c.discs {
			t.Errorf("m = %d: %d families with %d discs", c.m, len(f), chosen(f))
		}
	}
	for start := int64(1); start <= 5; start++ {
		if k := len(Greedy(Random(100, start, 0, 0.1))); k < 3 || k > 4 {
			t.Errorf("start %d, m = 100: %d families", start, k)
		}
		for _, m := range []int{1000, 10000} {
			if k := len(Greedy(Random(m, start, 0, 0.1))); k < 5 || k > 6 {
				t.Errorf("start %d, m = %d: %d families", start, m, k)
			}
		}
	}
}

// TestExerciseOrder compares the two orders for the discs with radius 3^-j around (3^-j, 0).
func TestExerciseOrder(t *testing.T) {
	const m = 20
	var d []Disc
	for j := 1; j <= m; j++ {
		r := math.Pow(3, -float64(j))
		d = append(d, Disc{r, 0, r})
	}
	if f := Greedy(d); len(f) != 1 || chosen(f) != 1 {
		t.Errorf("largest first: %v", f)
	}
	for j := range d {
		for i := j + 1; i < m; i++ { // the disc i is smaller, so it comes before j
			if dist(d[i], d[j]) <= d[i].R {
				t.Errorf("the disc %d covers the center %d", i, j)
			}
			if !meets(d, j, []int{i}) {
				t.Errorf("the discs %d and %d do not meet", i, j)
			}
		}
	}
}

// TestSolutionNumbers checks single numbers of the solutions.
func TestSolutionNumbers(t *testing.T) {
	s := math.Log(2) / math.Log(3)
	near(t, "Reuleaux", 2-2*math.Sqrt(3)/math.Pi, 0.8973, 4)
	near(t, "omega 3", Omega(3), 4.189, 3)
	near(t, "omega 4", Omega(4), 4.935, 3)
	near(t, "omega 5", Omega(5), 5.264, 3)
	near(t, "2^-s", math.Pow(2, -s), 0.6458, 4)
	near(t, "(9/7)^s", math.Pow(9.0/7, s), 1.172, 3)
	near(t, "(3/4)^s", math.Pow(0.75, s), 0.8340, 4)
	near(t, "(3/2)^s", math.Pow(1.5, s), 1.2915, 4)
	near(t, "2/sqrt 3", 2/math.Sqrt(3), 1.155, 3)
	near(t, "2/sqrt pi", 2/math.Sqrt(math.Pi), 1.128, 3)
}
