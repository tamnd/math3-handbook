package plateau

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

// check verifies the proof in r: the form is at most 1, its sum over the
// boundary of each cell is 0, the chain differs from c by a boundary as far as
// the form can see, and both numbers agree.
func check(t *testing.T, d [][]int, c []int, r Result) {
	t.Helper()
	mass, gain := new(big.Rat), new(big.Rat)
	one := big.NewRat(1, 1)
	for i := range d {
		if new(big.Rat).Abs(r.Form[i]).Cmp(one) > 0 {
			t.Fatalf("the form is %v on facet %d", r.Form[i], i)
		}
		mass.Add(mass, new(big.Rat).Abs(r.Chain[i]))
		gain.Add(gain, new(big.Rat).Mul(r.Form[i], big.NewRat(int64(c[i]), 1)))
	}
	for j := range d[0] {
		sum := new(big.Rat)
		for i := range d {
			sum.Add(sum, new(big.Rat).Mul(r.Form[i], big.NewRat(int64(d[i][j]), 1)))
		}
		if sum.Sign() != 0 {
			t.Fatalf("the form is not closed at cell %d", j)
		}
	}
	if mass.Cmp(r.Mass) != 0 || gain.Cmp(r.Mass) != 0 {
		t.Fatalf("mass %v, gain %v, value %v", mass, gain, r.Mass)
	}
}

func whole(r Result) bool {
	for _, z := range r.Chain {
		if !z.IsInt() {
			return false
		}
	}
	return true
}

// boundary returns the sum of the signed ends of a chain of edges in the box
// of w times h squares.
func boundary(w, h int, facet func(int, ...int) int, c []*big.Rat) map[[2]int]int64 {
	b := map[[2]int]int64{}
	add := func(x, y int, z int64) {
		b[[2]int{x, y}] += z
		if b[[2]int{x, y}] == 0 {
			delete(b, [2]int{x, y})
		}
	}
	for x := range w + 1 {
		for y := range h + 1 {
			if y < h { // the edge up from (x, y)
				z := c[facet(0, x, y)].Num().Int64()
				add(x, y+1, z)
				add(x, y, -z)
			}
			if x < w { // the edge to the right, facet of axis 1
				z := c[facet(1, x, y)].Num().Int64()
				add(x+1, y, z)
				add(x, y, -z)
			}
		}
	}
	return b
}

func TestFourCorners(t *testing.T) {
	for _, k := range []int{1, 2, 3} {
		d, facet := Box(k, k)
		c := make([]int, len(d))
		for x := range k {
			c[facet(1, x, 0)] = 1
			c[facet(1, x, k)] = -1
		}
		r := Least(d, c)
		check(t, d, c, r)
		if !whole(r) || r.Mass.Cmp(big.NewRat(int64(2*k), 1)) != 0 {
			t.Fatalf("k = %d: mass %v", k, r.Mass)
		}
		b := boundary(k, k, facet, r.Chain)
		want := map[[2]int]int64{{k, 0}: 1, {0, k}: 1, {0, 0}: -1, {k, k}: -1}
		if len(b) != 4 {
			t.Fatalf("boundary %v", b)
		}
		for p, z := range want {
			if b[p] != z {
				t.Fatalf("boundary %v", b)
			}
		}
	}
}

// On a grid the distance of (0, 0) and (3, 4) is 7, not 5.
func TestGridDistance(t *testing.T) {
	d, facet := Box(3, 4)
	c := make([]int, len(d))
	for x := range 3 {
		c[facet(1, x, 0)] = 1
	}
	for y := range 4 {
		c[facet(0, 3, y)] = 1
	}
	r := Least(d, c)
	check(t, d, c, r)
	if r.Mass.Cmp(big.NewRat(7, 1)) != 0 {
		t.Fatalf("mass %v", r.Mass)
	}
}

func TestCubeWithoutLid(t *testing.T) {
	k := 2
	d, facet := Box(k, k, k)
	c := make([]int, len(d))
	mass := 0
	for i := range d { // the boundary of the whole cube
		for j := range d[i] {
			c[i] -= d[i][j]
		}
	}
	for x := range k {
		for y := range k {
			c[facet(2, x, y, k)] = 0
		}
	}
	for _, z := range c {
		mass += max(z, -z)
	}
	r := Least(d, c)
	check(t, d, c, r)
	if mass != 20 || !whole(r) || r.Mass.Cmp(big.NewRat(4, 1)) != 0 {
		t.Fatalf("mass %d before and %v after", mass, r.Mass)
	}
}

// Two squares of side k at the distance h: a tube costs 4kh, two squares 2k^2.
func TestTwoSquares(t *testing.T) {
	k := 3
	for i, want := range []int64{12, 18, 18} {
		h := i + 1
		d, facet := Box(k, k, h)
		c := make([]int, len(d))
		for x := range k {
			for y := range k {
				c[facet(2, x, y, h)] = 1
				c[facet(2, x, y, 0)] = -1
			}
		}
		r := Least(d, c)
		check(t, d, c, r)
		if !whole(r) || r.Mass.Cmp(big.NewRat(want, 1)) != 0 || want != int64(min(4*k*h, 2*k*k)) {
			t.Fatalf("h = %d: mass %v, want %d", h, r.Mass, want)
		}
	}
}

func TestRandomChains(t *testing.T) {
	rnd := rand.New(rand.NewSource(9))
	d, _ := Box(2, 2)
	for range 30 {
		c := make([]int, len(d))
		for i := range c {
			c[i] = rnd.Intn(5) - 2
		}
		r := Least(d, c)
		check(t, d, c, r)
		if !whole(r) || r.Mass.Cmp(big.NewRat(int64(LeastWhole(d, c, 4)), 1)) != 0 {
			t.Fatalf("mass %v, whole %d", r.Mass, LeastWhole(d, c, 4))
		}
	}
}

func TestStrip(t *testing.T) {
	for _, k := range []int{5, 7, 6, 8} {
		det := Det(Strip(k)[:k])
		if want := 2 * (k % 2); det != want {
			t.Fatalf("k = %d: determinant %d, want %d", k, det, want)
		}
	}
	if Unimodular(Strip(5)) || !Unimodular(Strip(6)) {
		t.Fatal("the Moebius strip or the annulus is wrong")
	}
	d := Strip(5)
	c := []int{1, 1, 1, 1, 1, 0, 0, 0, 0, 0}
	r := Least(d, c)
	check(t, d, c, r)
	if r.Mass.Cmp(big.NewRat(5, 2)) != 0 || whole(r) || LeastWhole(d, c, 3) != 3 {
		t.Fatalf("mass %v, whole %d", r.Mass, LeastWhole(d, c, 3))
	}
	for i, z := range r.Chain {
		if i < 5 && z.Sign() != 0 || i >= 5 && z.Cmp(big.NewRat(1, 2)) != 0 {
			t.Fatalf("the chain is %v", r.Chain)
		}
	}
}

func TestUnimodular(t *testing.T) {
	for _, dims := range [][]int{{2, 2}, {3, 1}, {2, 1, 2}} {
		if d, _ := Box(dims...); !Unimodular(d) {
			t.Fatalf("the box %v", dims)
		}
	}
}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f", name, got, want)
	}
}

func TestCatenoid(t *testing.T) {
	// The widest catenoid has t tanh t = 1 for t = h/2c.
	s := Root(func(s float64) float64 { return s*math.Tanh(s) - 1 }, 0.5, 3)
	low := 1 / math.Cosh(s)
	widest, _ := Catenoid(low)
	near(t, "largest distance", widest, 1.3255, 5e-5)
	at := func(h float64) (c, area float64) {
		c = Root(func(c float64) float64 { d, _ := Catenoid(c); return d - h }, low, 1-1e-12)
		_, area = Catenoid(c)
		return c, area
	}
	for _, row := range [][3]float64{
		{0.5, 0.9675, 3.108}, {1.0, 0.8483, 5.992}, {1.1, 0.8046, 6.512},
		{1.2, 0.7451, 7.000}, {1.3, 0.6416, 7.440},
	} {
		c, area := at(row[0])
		near(t, "c", c, row[1], 5e-5)
		near(t, "area", area, row[2], 5e-4)
	}
	c := Root(func(c float64) float64 { _, a := Catenoid(c); return a - 2*math.Pi }, low, 1-1e-12)
	h, _ := Catenoid(c)
	near(t, "distance of equal areas", h, 1.0554, 5e-5)
}

func TestCusp(t *testing.T) {
	near(t, "area", CuspArea(1), 7.635, 5e-4)
	near(t, "ratio at 1", CuspArea(1)/math.Pi, 2.430, 5e-4)
	near(t, "ratio at 0", CuspArea(1e-4)/(math.Pi*1e-8), 2, 1e-3)
}

// The cone over two circles of radius 0.3 at the distance 4 and the two discs.
func TestTwoSmallCircles(t *testing.T) {
	near(t, "cone", 2*math.Pi*0.3*math.Hypot(0.3, 2), 3.81, 5e-3)
	near(t, "discs", 2*math.Pi*0.09, 0.57, 5e-3)
}

// Three faces of the cube of side 2 at one corner have least mass.
func TestThreeFaces(t *testing.T) {
	k := 2
	d, facet := Box(k, k, k)
	c := make([]int, len(d))
	inner := func(row int) int { // the sign in the boundary of the cube
		s := 0
		for _, z := range d[row] {
			s += z
		}
		return s
	}
	for x := range k {
		for y := range k {
			for _, row := range []int{facet(0, 0, x, y), facet(1, x, 0, y), facet(2, x, y, 0)} {
				c[row] = inner(row)
			}
		}
	}
	r := Least(d, c)
	check(t, d, c, r)
	if !whole(r) || r.Mass.Cmp(big.NewRat(12, 1)) != 0 {
		t.Fatalf("mass %v", r.Mass)
	}
}

// The hexagon in the unit circle: the area between them and both lengths.
func TestHexagon(t *testing.T) {
	near(t, "area", math.Pi-3*math.Sin(math.Pi/3), 0.544, 5e-4)
	near(t, "mass", 2*math.Pi+6*2*math.Sin(math.Pi/6), 12.28, 5e-3)
}
