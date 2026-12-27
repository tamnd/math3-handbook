package maxcut

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C7/bruteforce"
)

func want(t *testing.T, name string, got, want any) {
	t.Helper()
	if g, w := fmt.Sprint(got), fmt.Sprint(want); g != w {
		t.Errorf("%s: got %s, want %s", name, g, w)
	}
}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12g, want %.12g", name, got, want)
	}
}

// solve returns vectors in r dimensions, their value and the bound of the certificate.
func solve(n, r int, edges []Edge, seed uint64) (v [][]float64, value, bound float64) {
	v, values := Vectors(n, r, edges, 1e-12, rand.New(rand.NewPCG(11, seed)))
	_, b := Certificate(n, edges, v, 10000)
	bound, _ = b.Float64()
	return v, values[len(values)-1], bound
}

func towns() []Edge { return bruteforce.Complete(bruteforce.Distances(8, bruteforce.Roads())) }

// The unit vectors of the pentagon with an angle of 144 degrees between neighbors.
func turns(n int, angle float64) [][]float64 {
	var v [][]float64
	for i := range n {
		a := float64(i) * angle * math.Pi / 180
		v = append(v, []float64{math.Cos(a), math.Sin(a)})
	}
	return v
}

func TestConstant(t *testing.T) {
	angle, alpha := Constant()
	near(t, "angle", angle*180/math.Pi, 133.563473, 1e-6)
	near(t, "alpha", alpha, 0.878567, 1e-6)
	near(t, "cosine", math.Cos(angle), -0.689158, 1e-6)
	if alpha < 0.878567 || alpha*(1-4e-4) < 0.8782 {
		t.Error("the constant is rounded down in the text")
	}
	for k := 1; k <= 10000; k++ {
		a := math.Pi * float64(k) / 10000
		if a/math.Pi < alpha*(1-math.Cos(a))/2-1e-15 {
			t.Fatal("the line is not below the curve at", a)
		}
	}
}

func TestPentagon(t *testing.T) {
	v := turns(5, 144)
	near(t, "value", Value(Cycle(5), v), 4.522542, 1e-6)
	near(t, "expected", Expected(Cycle(5), v), 4, 1e-12)
	near(t, "quotient", 4/Value(Cycle(5), v), 0.884458, 1e-6)
	rng := rand.New(rand.NewPCG(11, 5))
	cuts, _ := GoemansWilliamson(Cycle(5), v, 1000, rng)
	for _, c := range cuts {
		if c != 4 {
			t.Fatal("a line cuts", c)
		}
	}
}

// The table of Section 11.4 and the figure of the cycles.
func TestCycles(t *testing.T) {
	table := map[int]string{3: "2.2500", 5: "4.5225", 7: "6.6534", 9: "8.7286", 11: "10.7772", 13: "12.8111", 15: "14.8361"}
	for n := 3; n <= 15; n++ {
		exact, cut := float64(n), n
		if n%2 == 1 {
			exact, cut = float64(n)*(1+math.Cos(math.Pi/float64(n)))/2, n-1
			want(t, "table", fmt.Sprintf("%.4f", exact), table[n])
		}
		_, value, bound := solve(n, Dimension(n), Cycle(n), 1)
		near(t, "value", value, exact, 1e-6)
		if bound < exact || bound > exact+0.01 || Largest(n, Cycle(n)) != cut {
			t.Errorf("cycle %d: bound %f, cut %d", n, bound, Largest(n, Cycle(n)))
		}
	}
}

func TestGraphs(t *testing.T) {
	for _, g := range []struct {
		name  string
		n     int
		edges []Edge
		value float64
		cut   int
	}{
		{"triangle", 3, Cycle(3), 9.0 / 4, 2},
		{"Petersen", 10, Petersen(), 12.5, 12},
		{"Clebsch", 16, Clebsch(), 32, 32},
		{"map", 8, bruteforce.Roads(), 48.781020, 48},
		{"towns", 8, towns(), 156, 156},
	} {
		_, value, bound := solve(g.n, Dimension(g.n), g.edges, 1)
		near(t, g.name, value, g.value, 1e-6)
		if c := Largest(g.n, g.edges); c != g.cut || bound < float64(c) || bound > value+0.01 {
			t.Errorf("%s: cut %d, bound %f", g.name, c, bound)
		}
	}
	want(t, "edges", fmt.Sprint(len(Petersen()), len(Clebsch())), "15 40")
	for n := 2; n <= 8; n++ {
		all := Unit(n, func(i, j int) bool { return true })
		_, value, _ := solve(n, max(2, Dimension(n)), all, 1)
		near(t, "complete graph", value, float64(n*n)/4, 1e-6)
		want(t, "cut", Largest(n, all), n*n/4)
	}
}

// The eight numbers of Section 11.9 prove the bound 156 exactly: with 1/k more on each number the test says yes for
// each k, and the first seven pivots without any addition are positive.
func TestTowns(t *testing.T) {
	edges := towns()
	v, _, _ := solve(8, 4, edges, 1)
	degree, s, sum := make([]float64, 8), Pull(edges, v), 0.0
	want(t, "degrees", fmt.Sprint(func() []int {
		d := make([]int, 8)
		for _, e := range edges {
			d[e.U] += e.Cost
			d[e.V] += e.Cost
		}
		for i := range d {
			degree[i] = float64(d[i])
		}
		return d
	}()), "[62 48 48 50 52 70 66 56]")
	halves := []int64{43, 35, 29, 31, 35, 49, 47, 43}
	var y []*big.Rat
	for i := range 8 {
		near(t, "y", (degree[i]+math.Sqrt(Dot(s[i], s[i])))/4, float64(halves[i])/2, 1e-4)
		y = append(y, big.NewRat(halves[i], 2))
		sum += float64(halves[i]) / 2
	}
	near(t, "sum", sum, 156, 0)
	if Dominates(8, edges, y) {
		t.Error("the matrix has a zero pivot")
	}
	for _, k := range []int64{10, 1000, 1000000} {
		var z []*big.Rat
		for i := range y {
			z = append(z, new(big.Rat).Add(y[i], big.NewRat(1, k)))
		}
		if !Dominates(8, edges, z) {
			t.Error("not semidefinite with 1 /", k)
		}
	}
	// The cut of the vectors.
	_, side := GoemansWilliamson(edges, v, 10, rand.New(rand.NewPCG(11, 2)))
	group := ""
	for i := range side {
		if side[i] == side[0] {
			group += bruteforce.Names[i : i+1]
		}
	}
	want(t, "group", fmt.Sprint(group, " ", Cut(edges, side)), "ABEH 156")
}

// The largest cut is never above the bound, for all graphs with six vertices up to the names of the vertices.
func TestSixVertices(t *testing.T) {
	var place [6][6]int
	k := 0
	for i := range 6 {
		for j := i + 1; j < 6; j++ {
			place[i][j], place[j][i] = k, k
			k++
		}
	}
	var moves [][15]int
	var extend func(p []int)
	extend = func(p []int) {
		if len(p) == 6 {
			var q [15]int
			for i := range 6 {
				for j := i + 1; j < 6; j++ {
					q[place[i][j]] = place[p[i]][p[j]]
				}
			}
			moves = append(moves, q)
			return
		}
		for i := range 6 {
			if used := func() bool {
				for _, a := range p {
					if a == i {
						return true
					}
				}
				return false
			}(); !used {
				extend(append(p[:len(p):len(p)], i))
			}
		}
	}
	extend(nil)
	seen := make([]bool, 1<<15)
	graphs, exact, worst := 0, 0, 1.0
	for mask := range 1 << 15 {
		if seen[mask] {
			continue
		}
		graphs++
		for _, q := range moves {
			image := 0
			for b := range 15 {
				image |= mask >> b & 1 << q[b]
			}
			seen[image] = true
		}
		if mask == 0 {
			continue
		}
		edges := Unit(6, func(i, j int) bool { return mask>>place[i][j]&1 == 1 })
		_, value, bound := solve(6, 4, edges, uint64(mask))
		cut := float64(Largest(6, edges))
		if bound < cut || value > bound || bound > value+0.01 {
			t.Fatalf("%v: cut %f, value %f, bound %f", edges, cut, value, bound)
		}
		if value < cut+1e-5 {
			exact++
		}
		worst = min(worst, cut/value)
	}
	want(t, "graphs", fmt.Sprint(graphs, " ", exact), "156 82")
	near(t, "worst quotient", worst, 0.884458, 1e-6)
}

// Row steps in the plane can stop too early: twelve vectors on a cycle, each at 150 degrees to the next.
func TestStuck(t *testing.T) {
	edges := Cycle(12)
	v := turns(12, 150)
	near(t, "value", Value(edges, v), 11.196152, 1e-6)
	s := Pull(edges, v)
	for i := range v {
		length := math.Sqrt(Dot(s[i], s[i]))
		near(t, "pull", length, math.Sqrt(3), 1e-9)
		near(t, "row step", Dot(s[i], v[i]), -length, 1e-9)
	}
	_, bound := Certificate(12, edges, v, 10000)
	if b, _ := bound.Float64(); b < 12 {
		t.Error("bound", b)
	}
}

// The cuts of 1000 random planes for a cubic graph with 100 vertices.
func TestThousandPlanes(t *testing.T) {
	edges := Cubic(100, rand.New(rand.NewPCG(11, 1)))
	want(t, "edges", len(edges), 150)
	rng := rand.New(rand.NewPCG(11, 1))
	v, values := Vectors(100, Dimension(100), edges, 1e-9, rng)
	_, b := Certificate(100, edges, v, 10000)
	bound, _ := b.Float64()
	near(t, "value", values[len(values)-1], 143.6940, 1e-4)
	if bound < 143.694 || bound > 143.7 {
		t.Error("bound", bound)
	}
	near(t, "expected", Expected(edges, v), 132.385, 2e-2)
	cuts, _ := GoemansWilliamson(edges, v, 1000, rng)
	count, sum := make([]int, 14), 0
	for _, c := range cuts {
		if c < 124 || c > 137 {
			t.Fatal("cut", c)
		}
		count[c-124]++
		sum += c
	}
	want(t, "planes", fmt.Sprint(count, sum), "[4 7 7 27 26 64 95 112 148 151 118 120 90 31] 132406")
}

// Ratios of the best of 100 cuts and the bound for random cubic graphs, ten graphs for each size.
func TestCubic(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 1))
	table := ""
	for _, n := range []int{10, 20, 50} {
		low, high, total, one := 2.0, 0.0, 0.0, 0.0
		for range 10 {
			edges := Cubic(n, rng)
			v, _ := Vectors(n, Dimension(n), edges, 1e-9, rng)
			_, b := Certificate(n, edges, v, 10000)
			bound, _ := b.Float64()
			cuts, best := GoemansWilliamson(edges, v, 100, rng)
			for _, c := range cuts {
				one += float64(c) / 1000 / bound
			}
			q := float64(Cut(edges, best)) / bound
			low, high, total = min(low, q), max(high, q), total+q/10
		}
		table += fmt.Sprintf("%d: %.3f %.3f %.3f %.3f; ", n, one, low, total, high)
	}
	want(t, "table", table, "10: 0.924 0.947 0.964 0.996; 20: 0.921 0.937 0.960 0.973; 50: 0.922 0.955 0.968 0.977; ")
}

// The quadratic form of Section 11.6. The cost of an edge is minus four times the entry, so the constant is 16.
func TestQuadratic(t *testing.T) {
	edges := []Edge{{U: 0, V: 1, Cost: -8}, {U: 0, V: 2, Cost: -8}, {U: 1, V: 2, Cost: 16}}
	v, values := Vectors(3, 3, edges, 1e-13, rand.New(rand.NewPCG(11, 1)))
	base := 16.0 + 4 + 4 - 8 // all vectors equal
	near(t, "value", base+values[len(values)-1], 25, 1e-6)
	near(t, "angle 12", Dot(v[0], v[1]), 0.25, 1e-5)
	near(t, "angle 23", Dot(v[1], v[2]), -0.875, 1e-5)
	near(t, "expected", base+Expected(edges, v), 22.7131, 1e-4)
	near(t, "largest", base+float64(Largest(3, edges)), 24, 0)
}

// Six clauses for the triangle: x or y, y or z, z or x, and the same with three negations. Then the clause of the figure.
func TestClauses(t *testing.T) {
	v := turns(3, 120)
	sum := 0.0
	for i := range 3 {
		sum += (3 - Dot(v[i], v[(i+1)%3])) / 2
	}
	near(t, "value", sum, 5.25, 1e-12)
	best := 0
	for mask := range 8 {
		count := 0
		for i := range 3 {
			a, b := mask>>i&1, mask>>((i+1)%3)&1
			count += max(a, b) + max(1-a, 1-b)
		}
		best = max(best, count)
	}
	want(t, "satisfied", best, 5)
	c := math.Cos(math.Pi / 3)
	near(t, "one clause", (3+c+c-math.Cos(2*math.Pi/3))/4, 1.125, 1e-12)
}

// The directed cut of the exercise: the probability is 1/2 and the term is 5/8.
func TestDirected(t *testing.T) {
	v0, u, w := []float64{1, 0, 0}, []float64{0.5, math.Sqrt(3) / 2, 0}, []float64{-0.5, -1 / math.Sqrt(12), math.Sqrt(2.0 / 3)}
	near(t, "length", Dot(w, w), 1, 1e-12)
	near(t, "term", (1+Dot(v0, u)-Dot(v0, w)-Dot(u, w))/4, 0.625, 1e-12)
	rng := rand.New(rand.NewPCG(11, 1))
	hits := 0
	for range 100000 {
		s := Side([][]float64{v0, u, w}, RandomVector(3, rng))
		if s[0] == s[1] && s[0] != s[2] {
			hits++
		}
	}
	near(t, "probability", float64(hits)/100000, 0.5, 0.01)
}

// Vectors for the graph of Mycielski with 11 vertices in three dimensions: each edge has the inner product -1/2 or less.
func TestMycielski(t *testing.T) {
	top := []float64{0, 0, -1}
	worst := -1.0
	for i := range 5 {
		a, b := turns(5, 144)[i], turns(5, 144)[(i+1)%5]
		x := func(p []float64) []float64 { return []float64{p[0], p[1], 0} }
		y := func(p []float64) []float64 { return []float64{p[0] * math.Sqrt(3) / 2, p[1] * math.Sqrt(3) / 2, 0.5} }
		for _, d := range []float64{Dot(x(a), x(b)), Dot(x(a), y(b)), Dot(y(a), x(b)), Dot(y(a), top)} {
			worst = max(worst, d)
		}
	}
	near(t, "largest inner product", worst, -0.5, 1e-12)
	near(t, "x and y", math.Cos(4*math.Pi/5)*math.Sqrt(3)/2, -0.700629, 1e-6)
}

// With weights below 0 the largest cut can be 0 while the program has the value 1/4.
func TestNegativeWeights(t *testing.T) {
	edges := []Edge{{U: 0, V: 1, Cost: 1}, {U: 1, V: 2, Cost: -1}, {U: 0, V: 2, Cost: -1}}
	v, values := Vectors(3, 3, edges, 1e-13, rand.New(rand.NewPCG(11, 1)))
	want(t, "largest", Largest(3, edges), 0)
	near(t, "value", values[len(values)-1], 0.25, 1e-9)
	near(t, "expected", Expected(edges, v), 0, 1e-6)
}
