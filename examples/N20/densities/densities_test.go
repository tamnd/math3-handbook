package densities

import (
	"math"
	"math/big"
	"testing"
)

var cantor = []int64{0, 2}

func near(t *testing.T, name string, got, want float64, decimals int) {
	t.Helper()
	if math.Abs(got-want) > 0.5000001*math.Pow10(-decimals) {
		t.Errorf("%s = %.8f, want %v", name, got, want)
	}
}

func at(x, r *big.Rat) (string, float64) {
	m, q := Quotient(3, cantor, x, r)
	return m.RatString(), q
}

func TestExtremesAtZero(t *testing.T) {
	zero := new(big.Rat)
	for _, c := range []struct {
		r    *big.Rat
		mass string
		q    float64
	}{
		{big.NewRat(1, 9), "1/4", 0.6458},
		{big.NewRat(2, 9), "1/4", 0.4170},
		{big.NewRat(1, 3), "1/2", 0.6458},
		{big.NewRat(2, 3), "1/2", 0.4170},
		{big.NewRat(1, 1), "1", 0.6458},
	} {
		m, q := at(zero, c.r)
		if m != c.mass {
			t.Errorf("mass at 0 for r = %s is %s, want %s", c.r, m, c.mass)
		}
		near(t, "q(0, "+c.r.String()+")", q, c.q, 4)
	}
	s := math.Log(2) / math.Log(3)
	lo, hi := 9.0, 0.0
	for i := int64(243); i <= 729; i++ {
		_, q := at(zero, big.NewRat(i, 729))
		lo, hi = min(lo, q), max(hi, q)
	}
	near(t, "smallest", lo, math.Pow(4, -s), 12)
	near(t, "largest", hi, math.Pow(2, -s), 12)
}

func TestQuarter(t *testing.T) {
	x := big.NewRat(1, 4)
	if f := Distribution(3, cantor, x).RatString(); f != "1/3" {
		t.Errorf("F(1/4) = %s, want 1/3", f)
	}
	lo, hi := 9.0, 0.0
	for i := int64(500); i <= 1500; i++ {
		_, q := at(x, big.NewRat(i, 3600))
		lo, hi = min(lo, q), max(hi, q)
	}
	s := math.Log(2) / math.Log(3)
	near(t, "smallest", lo, math.Pow(1.2, s)/2, 12)
	near(t, "largest", hi, math.Pow(2, s-1), 12)
	near(t, "smallest", lo, 0.5610, 4)
	near(t, "largest", hi, 0.7743, 4)
	if m, _ := at(x, big.NewRat(1, 12)); m != "1/4" {
		t.Errorf("mass of the ball with radius 1/12 is %s, want 1/4", m)
	}
}

func TestDistributionDyadic(t *testing.T) {
	// All digits in base 2 give Lebesgue measure.
	for _, v := range []*big.Rat{big.NewRat(1, 3), big.NewRat(5, 7), big.NewRat(3, 8)} {
		if f := Distribution(2, []int64{0, 1}, v); f.Cmp(v) != 0 {
			t.Errorf("F(%s) = %s", v, f)
		}
	}
}

func TestCorner(t *testing.T) {
	lo, hi := 9.0, 0.0
	for i := 0; i <= 6000; i++ {
		r := math.Pow(4, float64(i)/6000) * math.Sqrt2 / 4
		a, b := Corner(9, r)
		if b-a > 0.001 {
			t.Fatalf("bounds %v and %v at %v", a, b, r)
		}
		lo, hi = min(lo, b/(2*r)), max(hi, a/(2*r))
	}
	near(t, "smallest quotient", lo, 1.0/6, 3)
	near(t, "largest quotient", hi, 0.364, 3)
	a, b := Corner(9, 0.7499999)
	near(t, "quotient at 3/4", a/1.5, 1.0/6, 4)
	near(t, "quotient at 3/4", b/1.5, 1.0/6, 4)
}

// Marked is the set of squares of the figure in Section 5.6.
func Marked() [][2]int {
	var m [][2]int
	for y := 0; y < 4; y++ {
		for x := 0; x < 4; x++ {
			m = append(m, [2]int{x, y})
		}
	}
	return append(m, [][2]int{{6, 0}, {7, 0}, {6, 1}, {7, 1}, {5, 6}}...)
}

func TestLoads(t *testing.T) {
	load := Loads(3, Marked())
	for j, m := range load {
		for q, v := range m {
			if v < 0 || v > 1<<j {
				t.Errorf("size %d, square %v: load %d above the capacity", j, q, v)
			}
		}
	}
	if load[3][[2]int{0, 0}] != 7 {
		t.Errorf("total load %d, want 7", load[3][[2]int{0, 0}])
	}
	if load[2][[2]int{0, 0}] != 4 || load[1][[2]int{3, 0}] != 2 || load[0][[2]int{5, 6}] != 1 {
		t.Error("the full squares are wrong")
	}
	// Another order gives other loads and the same sum.
	m := Marked()
	for i, j := 0, len(m)-1; i < j; i, j = i+1, j-1 {
		m[i], m[j] = m[j], m[i]
	}
	if v := Loads(3, m)[3][[2]int{0, 0}]; v != 7 {
		t.Errorf("total load %d in the other order, want 7", v)
	}
}

func TestEnergy(t *testing.T) {
	s := math.Log(2) / math.Log(3)
	for _, c := range []struct {
		t    float64
		want [4]float64
	}{
		{0.5, [4]float64{2.040, 2.702, 3.199, 3.572}},
		{s, [4]float64{2.650, 3.988, 5.327, 6.665}},
		{0.7, [4]float64{3.073, 5.016, 7.277, 9.908}},
	} {
		for i, w := range c.want {
			near(t, "energy", Energy(4+2*i, c.t), w, 3)
		}
	}
}

func TestCone(t *testing.T) {
	for _, r := range []float64{0.3, 1, 1.5, 3.7} {
		near(t, "cone", ConeBall(r, 200000)/(4*math.Pi/3*r*r*r), 1, 6)
	}
}
