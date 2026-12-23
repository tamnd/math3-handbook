package convexdist

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func seeded(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 2026)) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func TestHandExamples(t *testing.T) {
	x := []int{1, 1, 1}
	for _, c := range []struct {
		name string
		x    []int
		a    [][]int
		want float64
	}{
		{"one point", x, [][]int{{0, 1, 0}}, math.Sqrt2},
		{"two points", x, [][]int{{0, 0, 1}, {1, 1, 0}}, math.Sqrt(2.0 / 3)},
		{"exercise, two points", x, [][]int{{0, 1, 1}, {1, 0, 1}}, math.Sqrt(1.0 / 2)},
		{"exercise, three points", x, [][]int{{0, 1, 1}, {1, 0, 1}, {1, 1, 0}}, math.Sqrt(1.0 / 3)},
		{"check, two points", []int{0, 0}, [][]int{{1, 0}, {0, 1}}, math.Sqrt(1.0 / 2)},
		{"point of the set", x, [][]int{{0, 1, 1}, {1, 1, 1}}, 0},
	} {
		near(t, c.name, Distance(c.x, c.a), c.want, 1e-8)
	}
}

func ones(x []int) int {
	s := 0
	for _, v := range x {
		s += v
	}
	return s
}

func TestLevels(t *testing.T) {
	const n = 6
	pts := Cube(n)
	for m := range n {
		var a [][]int
		for _, y := range pts {
			if ones(y) <= m {
				a = append(a, y)
			}
		}
		for j := m + 1; j <= n; j++ {
			x := make([]int, n)
			for i := range j {
				x[i] = 1
			}
			near(t, "level", Distance(x, a), float64(j-m)/math.Sqrt(float64(j)), 1e-8)
		}
	}
}

func TestInequality(t *testing.T) {
	pts := Cube(3)
	for _, p := range []float64{0.5, 0.2, 0.05} {
		best, arg := 0.0, 0
		for mask := 1; mask < 256; mask++ {
			var a [][]int
			for k, y := range pts {
				if mask>>k&1 == 1 {
					a = append(a, y)
				}
			}
			prob, mean := Product(3, p, a, Distances(3, a, 1e-9))
			if prob*mean > 1+1e-9 {
				t.Errorf("p = %v, set %b: the product is %v", p, mask, prob*mean)
			}
			if prob*mean > best {
				best, arg = prob*mean, mask
			}
		}
		if arg != 255 {
			t.Errorf("p = %v: the largest product is for the set %b", p, arg)
		}
		near(t, "largest product", best, 1, 1e-9)
	}
}

func TestLeastNorm(t *testing.T) {
	rng := seeded(3)
	for range 20 {
		us := make([][]float64, 3)
		for j := range us {
			us[j] = Uniform(rng, 4)
		}
		lower, upper := LeastNorm(us, 1e-6)
		if lower > upper+1e-12 || upper-lower > 1e-6 {
			t.Fatalf("bounds %v and %v", lower, upper)
		}
		grid := math.Inf(1)
		const k = 100
		for a := 0; a <= k; a++ {
			for b := 0; a+b <= k; b++ {
				v := make([]float64, 4)
				for i := range v {
					v[i] = (float64(a)*us[0][i] + float64(b)*us[1][i] + float64(k-a-b)*us[2][i]) / k
				}
				grid = min(grid, math.Sqrt(Dot(v, v)))
			}
		}
		if grid < lower-1e-12 || grid > upper+0.02 {
			t.Errorf("the grid gives %v, the bounds are %v and %v", grid, lower, upper)
		}
	}
}

func TestRandomSets(t *testing.T) {
	rng, pts := seeded(5), Cube(10)
	for _, c := range []struct {
		size                    int
		prob, product, far, low float64
		hamming                 int
	}{
		{10, 0.010, 0.014, 1.66, 0.051, 5},
		{50, 0.049, 0.057, 1.16, 0.003, 3},
		{100, 0.098, 0.108, 0.95, 0.384, 3},
		{300, 0.293, 0.305, 0.69, 0.141, 2},
	} {
		var a [][]int
		for _, i := range rng.Perm(len(pts))[:c.size] {
			a = append(a, pts[i])
		}
		dist := Distances(10, a, 1e-5)
		prob, mean := Product(10, 0.5, a, dist)
		low, lowMean := Product(10, 0.1, a, dist)
		far, ham := 0.0, 0
		for k, x := range pts {
			d, h := dist[k], Hamming(x, a)
			if d < float64(h)/math.Sqrt(10)-1e-9 || d > math.Sqrt(float64(h))+1e-5 {
				t.Errorf("d_T = %v and d_H = %d", d, h)
			}
			far, ham = max(far, d), max(ham, h)
		}
		near(t, "P(A)", prob, c.prob, 5.1e-4)
		near(t, "product", prob*mean, c.product, 5.1e-4)
		near(t, "product for 1/10", low*lowMean, c.low, 5.1e-4)
		near(t, "largest d_T", far, c.far, 5.1e-3)
		if ham != c.hamming {
			t.Errorf("largest d_H = %d, want %d", ham, c.hamming)
		}
		if zero := Hamming(pts[0], a) == 0; zero != (c.size == 100) {
			t.Errorf("size %d: the set contains 0: %v", c.size, zero)
		}
	}
}

// TestStatedBounds checks the values of t in the text: the bound is below the
// stated probability there, and not one unit of the last digit earlier.
func TestStatedBounds(t *testing.T) {
	for _, c := range []struct {
		name          string
		bound         func(t float64) float64
		at, unit, max float64
	}{
		{"cube", func(t float64) float64 { return math.Exp(-t * t) }, 2.2, 0.1, 0.01},
		{"half", func(t float64) float64 { return 2 * math.Exp(-t*t/4) }, 4.61, 0.01, 0.01},
		{"matrix", func(t float64) float64 { return 4 * math.Exp(-t*t/16) }, 8.4, 0.1, 0.05},
		{"differences", func(t float64) float64 { return 2 * math.Exp(-2*t*t/1e4) }, 135.9, 0.1, 0.05},
		{"chain, upper", func(t float64) float64 { return 2 * math.Exp(-t*t/(4*(192+t))) }, 67.5, 0.1, 0.025},
		{"chain, lower", func(t float64) float64 { return 2 * math.Exp(-t*t/(4*192)) }, 58.1, 0.1, 0.025},
	} {
		if c.bound(c.at) >= c.max || c.bound(c.at-c.unit) < c.max {
			t.Errorf("%s: %v at %v, %v before", c.name, c.bound(c.at), c.at, c.bound(c.at-c.unit))
		}
	}
	root := 2 * math.Sqrt(math.Log(4))
	near(t, "median and mean, first part", root, 2.355, 5e-4)
	near(t, "median and mean, second part", 2/root, 0.849, 5e-4)
	near(t, "ten bits that are 0", math.Pow(0.9, 10), 0.349, 5e-4)
	if root+2/root >= 3.21 || math.Pow(math.E*math.E/9, 5) >= 0.38 || math.Exp(0.25) >= 1.285 {
		t.Error("a stated bound is false")
	}
}

func TestLevelTail(t *testing.T) {
	near(t, "P(at least 5100 ones)", LevelTail(10000, 5100), 0.0233, 5e-5)
	near(t, "P(at least 2 of 3)", LevelTail(3, 2), 0.5, 1e-12)
}

func TestNorm(t *testing.T) {
	rng := seeded(1)
	near(t, "norm", Norm(rng, [][]float64{{3, 0}, {4, 5}}), math.Sqrt(45), 1e-9)
	norms := make([]float64, 60)
	for i := range norms {
		norms[i] = SignNorm(rng, 50, 50)
		if norms[i] < math.Sqrt(50) || norms[i] > 50 {
			t.Errorf("norm %v", norms[i])
		}
	}
	m, sd := Summary(norms)
	near(t, "median for n = 50", m, 13.43, 0.25)
	near(t, "deviation for n = 50", sd, 0.35, 0.15)
}

func TestChain(t *testing.T) {
	rng := seeded(2)
	for range 50 {
		a := Uniform(rng, 60)
		best := make([]int, len(a))
		for i := range a {
			best[i] = 1
			for j := range i {
				if a[j] < a[i] {
					best[i] = max(best[i], best[j]+1)
				}
			}
		}
		if got, want := Chain(a), slices.Max(best); got != want {
			t.Fatalf("Chain = %d, want %d", got, want)
		}
	}
	lens := make([]float64, 200)
	for i := range lens {
		lens[i] = float64(Chain(Uniform(rng, 10000)))
	}
	m, sd := Summary(lens)
	near(t, "median", m, 192, 2)
	near(t, "deviation", sd, 4, 1)
}

// shortest returns the length of the shortest tour, by trying all orders.
func shortest(pts []Point) float64 {
	best := math.Inf(1)
	var walk func(tour, rest []int)
	walk = func(tour, rest []int) {
		if len(rest) == 0 {
			l, _ := Steps(pts, tour)
			best = min(best, l)
			return
		}
		for i := range rest {
			walk(append(slices.Clone(tour), rest[i]), slices.Concat(rest[:i], rest[i+1:]))
		}
	}
	rest := make([]int, len(pts)-1)
	for i := range rest {
		rest[i] = i + 1
	}
	walk([]int{0}, rest)
	return best
}

func TestTourLemma(t *testing.T) {
	rng := seeded(4)
	sets := [][]Point{
		{{0.3, 0.3}},
		{{0, 0}, {1, 1}},
		{{0, 0}, {1, 0}, {1, 1}, {0, 1}},
		{{0.2, 0.7}, {0.2, 0.7}, {0.2, 0.7}, {0.9, 0.1}},
	}
	for _, n := range []int{2, 3, 5, 10, 50, 400} {
		for range 40 {
			sets = append(sets, Square(rng, n))
		}
	}
	for _, pts := range sets {
		tour := SquareTour(pts)
		seen := slices.Sorted(slices.Values(tour))
		for i, v := range seen {
			if i != v || len(seen) != len(pts) {
				t.Fatalf("%v is not a tour of %d points", tour, len(pts))
			}
		}
		length, squares := Steps(pts, tour)
		if squares > 4+1e-9 || length > 2*math.Sqrt(float64(len(pts)))+1e-9 {
			t.Errorf("N = %d: length %v, sum of the squares %v", len(pts), length, squares)
		}
	}
	_, squares := Steps(sets[1], SquareTour(sets[1]))
	near(t, "two corners", squares, 4, 1e-12)
}

func TestTourWeights(t *testing.T) {
	rng := seeded(6)
	const n = 6
	for range 60 {
		x, y := Square(rng, n), Square(rng, n)
		tour := SquareTour(x)
		tx := shortest(x)
		short, _ := Steps(x, Improve(x, tour))
		if short < tx-1e-9 {
			t.Errorf("a tour of the length %v, but the shortest is %v", short, tx)
		}
		for mask := range 1 << n {
			z, sum := slices.Clone(y), 0.0
			for k, i := range tour {
				if mask>>i&1 == 1 {
					z[i] = x[i]
				} else {
					sum += dist(x[i], x[tour[(k+n-1)%n]])
				}
			}
			if mask%9 == 0 && tx > shortest(z)+2*sum+1e-9 {
				t.Errorf("T(x) = %v, T(y) = %v, detours %v", tx, shortest(z), sum)
			}
		}
	}
}

func TestShortTours(t *testing.T) {
	rng := seeded(1)
	lens := make([]float64, 10)
	for i := range lens {
		pts := Square(rng, 100)
		lens[i], _ = Steps(pts, Improve(pts, SquareTour(pts)))
	}
	m, _ := Summary(lens)
	near(t, "median for N = 100", m, 8, 0.6)
}
