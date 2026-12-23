package perimeter

import (
	"fmt"
	"math"
	"slices"
	"testing"
)

// near checks a number that the chapter prints with the given decimals.
func near(t *testing.T, name string, got, want float64, decimals int) {
	t.Helper()
	if math.Abs(got-want) > 0.5000001*math.Pow(10, -float64(decimals)) {
		t.Errorf("%s = %v, the chapter has %v", name, got, want)
	}
}

func TestPixels(t *testing.T) {
	for _, c := range []struct {
		h     float64
		count int
		area  float64
	}{{1. / 4, 52, 3.2500}, {1. / 8, 208, 3.2500}, {1. / 16, 812, 3.1719}, {1. / 32, 3228, 3.1523}, {1. / 64, 12892, 3.1475}} {
		count, area, length := Pixels(1, c.h)
		if count != c.count {
			t.Errorf("h = %v: %d pixels, the chapter has %d", c.h, count, c.count)
		}
		near(t, "area", area, c.area, 4)
		near(t, "length", length, 8, 9)
	}
	_, area, length := Pixels(1, 0.001/math.Sqrt2)
	near(t, "limit of the area", area, math.Pi, 3)
	near(t, "limit of the length", length, 8, 2)
	near(t, "quotient", 4/math.Pi, 1.273, 3)
}

// brute returns the least cost over the list of all sets.
func brute(nodes int, pairs []Pair, black, white []bool) int {
	best := math.MaxInt
	for s := range 1 << nodes {
		cost := 0
		for v := range nodes {
			if in := s>>v&1 == 1; black[v] && !in || white[v] && in {
				cost = math.MaxInt / 2
			}
		}
		for _, p := range pairs {
			if s>>p.A&1 != s>>p.B&1 {
				cost += p.Cap
			}
		}
		best = min(best, cost)
	}
	return best
}

// cost returns the cost of a set.
func cost(pairs []Pair, set []bool) int {
	sum := 0
	for _, p := range pairs {
		if set[p.A] != set[p.B] {
			sum += p.Cap
		}
	}
	return sum
}

func TestAllCuts(t *testing.T) {
	x := uint32(1)
	next := func(n int) int { x = x*1664525 + 1013904223; return int(x>>8) % n }
	const n = 4 // a grid of 4 x 4 pixels with random costs and random data
	for range 60 {
		var pairs []Pair
		for v := range n * n {
			i, j := v%n, v/n
			for _, d := range [][2]int{{1, 0}, {0, 1}, {1, 1}, {-1, 1}} {
				if a, b := i+d[0], j+d[1]; a >= 0 && a < n && b < n {
					pairs = append(pairs, Pair{v, b*n + a, next(10)})
				}
			}
		}
		black, white := make([]bool, n*n), make([]bool, n*n)
		for v := range n * n {
			switch next(4) {
			case 0:
				black[v] = true
			case 1:
				white[v] = true
			}
		}
		got, set := MinCut(n*n, pairs, black, white)
		if want := brute(n*n, pairs, black, white); got != want || cost(pairs, set) != want {
			t.Fatalf("cut %d with the set of cost %d, the list has %d", got, cost(pairs, set), want)
		}
	}
}

// cone is the double cone with the half-angle a in degrees.
func cone(a float64) func(x, y float64) bool {
	s := math.Tan(a * math.Pi / 180)
	return func(x, y float64) bool { return math.Abs(y) < s*math.Abs(x) }
}

// half is the half-plane below the line through 0 with the angle a in degrees.
// The small number keeps the centers on the line out of it.
func half(a float64) func(x, y float64) bool {
	s, c := math.Sincos(a * math.Pi / 180)
	return func(x, y float64) bool { return y*c < x*s-1e-9 }
}

func TestNorms(t *testing.T) {
	a, b := math.Sqrt2-1, 1-1/math.Sqrt2
	near(t, "a", a, 0.4142, 4)
	near(t, "b", b, 0.2929, 4)
	near(t, "side weight", float64(Eight.Side)/1e5, a, 5)
	near(t, "diagonal weight", float64(Eight.Diagonal)/1e5, b, 5)
	near(t, "maximum", 1/math.Cos(math.Pi/8), 1.0824, 4)
	for _, c := range []struct{ angle, four, eight float64 }{
		{0, 2, 2}, {22.5, 2.6131, 2.1648}, {45, 2.8284, 2}, {slope(1. / 2), 2.6833, 2.1593}, {slope(1. / 3), 2.5298, 2.1593},
	} {
		y, x := math.Sincos(c.angle * math.Pi / 180)
		near(t, "four neighbors", 2*(x+y), c.four, 4)
		near(t, "eight neighbors", 2*(a*(x+y)+b*(x+y+x-y)), c.eight, 4)
		near(t, "with the cosine", 2*math.Cos((c.angle-22.5)*math.Pi/180)/math.Cos(math.Pi/8), c.eight, 4)
	}
}

// slope returns the angle in degrees of a line with the slope m.
func slope(m float64) float64 { return math.Atan(m) * 180 / math.Pi }

// sizes are the values of 1/h. A short test leaves out the last one.
func sizes() []int {
	if testing.Short() {
		return []int{8, 16}
	}
	return []int{8, 16, 32}
}

func TestCones(t *testing.T) {
	near(t, "true length", 4*math.Sin(35*math.Pi/180), 2.2943, 4)
	for k, m := range sizes() {
		for _, a := range []float64{35, 55} {
			t.Run(fmt.Sprintf("%v/%d", a, m), func(t *testing.T) {
				t.Parallel()
				length, _, _ := Disc(m, Eight, cone(a)).Solve()
				near(t, "cost", length, []float64{2.3535, 2.2500, 2.3384}[k], 4)
			})
		}
	}
}

func TestHalfPlanes(t *testing.T) {
	for _, c := range []struct {
		angle       float64
		four, eight []float64
	}{
		{0, []float64{2, 2, 2}, []float64{2.0732, 2.0366, 2.0183}},
		{22.5, []float64{2.7500, 2.6250, 2.6250}, []float64{2.2374, 2.2222, 2.1673}},
		{45, []float64{3.0000, 2.8750, 2.8750}, []float64{2.1213, 2.0146, 2.0329}},
		{slope(1. / 2), []float64{2.7500, 2.7500, 2.7500}, []float64{2.2374, 2.2008, 2.2008}},
		{slope(1. / 3), []float64{2.7500, 2.5000, 2.5625}, []float64{2.3106, 2.1705, 2.1781}},
	} {
		for k, m := range sizes() {
			t.Run(fmt.Sprintf("%.1f/%d", c.angle, m), func(t *testing.T) {
				t.Parallel()
				for _, w := range []Weights{Four, Eight} {
					want := c.four[k]
					if w == Eight {
						want = c.eight[k]
					}
					p := Disc(m, w, half(c.angle))
					length, small, large := p.Solve()
					near(t, "cost", length, want, 4)
					one := slices.Equal(small, large)
					t.Logf("cost %.4f, one minimum cut: %v", length, one)
					if c.angle != 0 {
						if m == 32 && one || c.angle != 22.5 && c.angle != 45 && one {
							t.Error("the chapter has more than one minimum cut")
						}
						continue
					}
					for v := range small {
						if _, y := p.Center(v); !one || small[v] != (y < 0) {
							t.Fatal("the chapter has only the data as the minimum cut")
						}
					}
				}
			})
		}
	}
}
