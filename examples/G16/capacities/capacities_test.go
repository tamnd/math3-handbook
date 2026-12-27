package capacities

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

func TestShear(t *testing.T) {
	r, eta := 1.0, 0.1
	e := ShearEnergy(r, eta, 200000)
	if !(e > math.Pi*r*r && e < math.Pi*(r+eta)*(r+eta)) {
		t.Errorf("energy %v not between pi and pi r1^2", e)
	}
	near(t, "energy", e, 3.7206, 5e-4)
	near(t, "translation", 4*r*r, 4, 0)
	// The image of each point of the disc lies to the right of the disc.
	worst := math.Inf(1)
	for i := 1; i < 400; i++ {
		p := -1 + float64(i)/200
		c := math.Sqrt(1 - p*p)
		worst = min(worst, -c+ShearSpeed(p, r, eta)-c)
	}
	if worst <= 0 {
		t.Errorf("shear does not displace the disc: %v", worst)
	}
	near(t, "largest speed", ShearSpeed(0, r, eta), 2.2, 1e-12)
}

func TestTerms(t *testing.T) {
	want := []int{0, 1, 1, 2, 2, 2, 3, 3, 3, 3}
	for k, v := range Terms(1, 1, 9) {
		if v != want[k] {
			t.Fatalf("N(1,1): %v", Terms(1, 1, 9))
		}
	}
	want = []int{0, 100, 200, 200, 300, 300}
	for k, v := range Terms(100, 200, 5) {
		if v != want[k] {
			t.Fatalf("N(100,200): %v", Terms(100, 200, 5))
		}
	}
}

func TestLowerBound(t *testing.T) {
	cases := []struct {
		m, num, den, arg int
	}{
		{200, 2, 1, 2}, {400, 2, 1, 2}, {500, 5, 2, 5}, {600, 5, 2, 5},
		{650, 13, 5, 0}, {700, 8, 3, 0}, {750, 11, 4, 44}, {800, 17, 6, 27},
	}
	for _, c := range cases {
		num, den, arg := LowerBound(c.m, 4000)
		if num*c.den != c.num*den || (c.arg != 0 && arg != c.arg) {
			t.Errorf("a = %v: got %v/%v at k = %v", float64(c.m)/100, num, den, arg)
		}
	}
	// For a = 17/2 and K = 4000 the bound 169/58 is below the volume bound.
	num, den, arg := LowerBound(850, 4000)
	if num*58 != 169*den || arg != 3915 || 2*num*num >= 17*den*den {
		t.Errorf("a = 8.5: %v/%v at %v", num, den, arg)
	}
}

func TestStaircase(t *testing.T) {
	for _, c := range []struct{ a, c float64 }{
		{1, 1}, {1.5, 1.5}, {2, 2}, {3, 2}, {4, 2}, {4.5, 2.25}, {5, 2.5},
		{6, 2.5}, {6.25, 2.5}, {6.5, 2.6}, {6.7, 2.6}, {6.8, 34.0 / 13}, {7, 8.0 / 3},
	} {
		near(t, "staircase", Staircase(c.a), c.c, 1e-12)
	}
	// The staircase agrees with the lower bounds of LowerBound on a grid.
	for m := 100; m <= 700; m += 5 {
		num, den, _ := LowerBound(m, 4000)
		near(t, "grid", Staircase(float64(m)/100), float64(num)/float64(den), 1e-12)
	}
	tau4 := math.Pow((1+math.Sqrt(5))/2, 4)
	near(t, "tau^4", tau4, 6.8541, 5e-5)
	near(t, "continuous at tau^4", Staircase(tau4-1e-9), (tau4+1)/3, 1e-6)
}

func TestPentagon(t *testing.T) {
	c, area, q := Pentagon()
	near(t, "capacity", c, 3.440955, 5e-7)
	near(t, "area", area, 2.377641, 5e-7)
	near(t, "quotient", q, (3+math.Sqrt(5))/5, 1e-12)
	near(t, "quotient value", q, 1.047214, 5e-7)
}

func TestGrid(t *testing.T) {
	var equal, below []int
	for m := 100; m <= 900; m++ {
		num, den, _ := LowerBound(m, 4000)
		switch d := 100*num*num - m*den*den; {
		case d == 0:
			equal = append(equal, m)
		case d < 0:
			below = append(below, m)
		}
	}
	want := []int{100, 400, 625, 676, 900}
	if len(equal) != len(want) {
		t.Fatalf("equal to sqrt(a) at %v", equal)
	}
	for i := range want {
		if equal[i] != want[i] {
			t.Errorf("equal to sqrt(a) at %v", equal)
		}
	}
	if len(below) != 151 || below[0] != 712 || below[150] != 899 {
		t.Errorf("below sqrt(a): %d values from %v", len(below), below[:1])
	}
}
