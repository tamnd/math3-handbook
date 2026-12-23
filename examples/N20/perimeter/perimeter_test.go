package perimeter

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
func half(a float64) func(x, y float64) bool {
	s, c := math.Sincos(a * math.Pi / 180)
	return func(x, y float64) bool { return y*c < x*s }
}

func same(a, b []bool) bool {
	for v := range a {
		if a[v] != b[v] {
			return false
		}
	}
	return true
}

func TestTable(t *testing.T) {
	for _, m := range []int{10, 20, 40, 80} {
		for _, a := range []float64{35, 55, 45} {
			l, s, g := Disc(m, Eight, cone(a)).Solve()
			t.Logf("cone %v m %d: %.4f same %v", a, m, l, same(s, g))
		}
		for _, a := range []float64{0, 22.5, 45} {
			l4, s4, g4 := Disc(m, Four, half(a)).Solve()
			l8, s8, g8 := Disc(m, Eight, half(a)).Solve()
			t.Logf("half %v m %d: %.4f %v  %.4f %v", a, m, l4, same(s4, g4), l8, same(s8, g8))
		}
	}
}
