package submodular

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C7/flows"
	"github.com/tamnd/math3-handbook/examples/C7/matroid"
)

func same(t *testing.T, what string, got, want any) {
	t.Helper()
	if fmt.Sprint(got) != fmt.Sprint(want) {
		t.Errorf("%s: got %v, want %v", what, got, want)
	}
}

// random returns the cut function of a random graph plus a random modular function.
func random(n int, rng *rand.Rand) (Function, []Edge, []int) {
	edges := flows.RandomGraph(n, 0.5, 9, rng)
	m := RandomModular(n, 15, rng)
	return Plus(Cut(n, edges), m), edges, m
}

func TestWorkshop(t *testing.T) {
	plan := Workshop()
	loss := plan.Loss()
	same(t, "loss", Table(loss), []int{0, 2, 1, -3, 5, 3, 6, -2})
	same(t, "submodular", IsSubmodular(loss), true)
	value, sets := Smallest(loss)
	same(t, "best sets", sets, [][]int{{0, 1}})
	d := plan.Network()
	r, _, _ := flows.Dinitz(d, 0, d.N-1)
	in := r.Reach(0)
	same(t, "cut", flows.Leaving(d, in), 14)
	same(t, "projects of the cut", flows.Members(in[1:4]), []int{0, 1})
	same(t, "profit", 17-flows.Leaving(d, in), -value)
	same(t, "extra cost of project 2", []int{
		plan.Machines().Value(Set(3, 1)),
		plan.Machines().Value(Set(3, 0, 1)) - plan.Machines().Value(Set(3, 0)),
	}, []int{6, 0})
}

func TestTwoForms(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 2))
	yes, no := 0, 0
	for range 3000 {
		v := make([]int, 8)
		for k := range v {
			v[k] = rng.IntN(4)
		}
		f := FromTable(v...)
		a, b := IsSubmodular(f), ExtraFalls(f)
		same(t, "two forms", a, b)
		if a {
			yes++
		} else {
			no++
		}
	}
	if yes < 50 || no < 50 {
		t.Errorf("too few cases: %d and %d", yes, no)
	}
}

func TestFamilies(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 3))
	for range 20 {
		f, _, _ := random(6, rng)
		same(t, "cut plus modular", IsSubmodular(f), true)
	}
	same(t, "cover", IsSubmodular(Cover(Town()[:6])), true)
	m, _ := matroid.Random(5, 7, rng)
	rank := Function{7, func(in []bool) int { return matroid.Rank(m, flows.Members(in)) }}
	same(t, "rank", IsSubmodular(rank), true)
	w := []int{4, -3, 2, -1}
	largest := func(empty int) Function {
		return Function{4, func(in []bool) int {
			top := empty
			for i, e := range flows.Members(in) {
				if i == 0 || w[e] > top {
					top = w[e]
				}
			}
			return top
		}}
	}
	for empty := -6; empty <= 5; empty++ {
		same(t, fmt.Sprint("largest entry with ", empty), IsSubmodular(largest(empty)), empty <= -3)
	}
	same(t, "exercise, first table", IsSubmodular(FromTable(0, 3, 2, 4, 2, 4, 3, 4)), true)
	same(t, "exercise, second table", IsSubmodular(FromTable(0, 2, 2, 3, 2, 3, 3, 5)), false)
}

// TestShares has the numbers by hand of Sections 9.3 and 9.5.
func TestShares(t *testing.T) {
	cost := Workshop().Machines()
	same(t, "cost", Table(cost), []int{0, 10, 6, 10, 9, 15, 15, 15})
	same(t, "order 1 2 3", Corner(cost, []int{0, 1, 2}), []int{10, 0, 5})
	same(t, "order 3 2 1", Corner(cost, []int{2, 1, 0}), []int{0, 6, 9})
	same(t, "order 2 1 3", Corner(cost, []int{1, 0, 2}), []int{4, 6, 5})
	same(t, "certificate", InBase(Workshop().Loss(), []int{-2, -1, 1}), true)
	cut := Cut(3, path)
	f := Plus(cut, []int{1, -3, 1})
	value, sets := Smallest(f)
	same(t, "path", []any{value, sets}, "[-1 [[1] [0 1] [1 2] [0 1 2]]]")
	same(t, "certificate of the path", InBase(f, []int{0, -1, 0}), true)
	hexagon := Size(0, 3, 5, 6)
	same(t, "largest", Extension(hexagon, []int{5, 1, 4}), 24)
	same(t, "smallest", -Extension(hexagon, []int{-5, -1, -4}), 16)
	same(t, "path, second point", Extension(cut, []int{2, 9, 5}), 11)
	same(t, "path, third point", Extension(cut, []int{-1, 2, 0}), 5)
}

func TestHexagon(t *testing.T) {
	f := Size(0, 3, 5, 6)
	same(t, "submodular", IsSubmodular(f), true)
	corners := map[string]bool{}
	Orders(3, func(order []int) {
		x := Corner(f, order)
		same(t, "in the base", InBase(f, x), true)
		corners[fmt.Sprint(x)] = true
	})
	same(t, "corners", len(corners), 6)
	same(t, "greedy", Corner(f, []int{1, 0, 2}), []int{2, 3, 1})
	same(t, "path", Corner(Cut(3, path), []int{2, 0, 1}), []int{1, -2, 1})
	same(t, "workshop", Corner(Workshop().Loss(), []int{1, 0, 2}), []int{-4, 1, 1})
}

var path = []Edge{{U: 0, V: 1, Cap: 1}, {U: 1, V: 2, Cap: 1}}

func TestGreedy(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 4))
	for range 200 {
		f, _, _ := random(5, rng)
		w := RandomModular(5, 4, rng)
		x := Corner(f, Falling(w))
		same(t, "base", InBase(f, x), true)
		Orders(5, func(order []int) {
			if dot(w, Corner(f, order)) > dot(w, x) {
				t.Fatal("a corner is better than the greedy vector")
			}
		})
	}
}

func TestExtension(t *testing.T) {
	f := Cut(3, path)
	same(t, "values of the cut", Table(f), []int{0, 1, 2, 1, 1, 2, 1, 0})
	same(t, "ten times the extension", Extension(f, []int{5, 2, 9}), 10)
	rng := rand.New(rand.NewPCG(9, 5))
	convexOnly := 0
	for range 300 {
		v := make([]int, 8)
		for k := 1; k < 8; k++ {
			v[k] = rng.IntN(5)
		}
		g := FromTable(v...)
		for k := range v {
			same(t, "at a set", Extension(g, numbers(subset(3, k))), v[k])
		}
		// Midpoint convexity at all pairs of points with entries 0, 1, 2.
		convex := true
		for a := range 27 {
			for b := range 27 {
				x, y := digits(a), digits(b)
				z := []int{x[0] + y[0], x[1] + y[1], x[2] + y[2]}
				if Extension(g, z) > Extension(g, x)+Extension(g, y) {
					convex = false
				}
			}
		}
		same(t, "convex", convex, IsSubmodular(g))
		if convex {
			convexOnly++
		}
	}
	if convexOnly < 10 {
		t.Error("too few submodular tables", convexOnly)
	}
}

func digits(a int) []int { return []int{a % 3, a / 3 % 3, a / 9} }

func numbers(in []bool) []int {
	w := make([]int, len(in))
	for e, yes := range in {
		if yes {
			w[e] = 1
		}
	}
	return w
}

func check(t *testing.T, f Function, a Answer) {
	t.Helper()
	same(t, "value of the set", f.Value(a.Set), a.Value)
	if gap := a.Value*a.Weight - Negative(a.Sum); gap < 0 || gap >= a.Weight {
		t.Errorf("no certificate: %+v", a)
	}
}

func TestMinimize(t *testing.T) {
	f, asked := Counted(Workshop().Loss())
	a, proved := Minimize(f, 100)
	same(t, "workshop", []any{proved, flows.Members(a.Set), a.Value, a.Sum, a.Weight, a.Rounds, *asked},
		"[true [0 1] -3 [-24 -14 18] 10 4 12]")
	rng := rand.New(rand.NewPCG(9, 6))
	for i := range 200 {
		n := i % 13
		g, edges, m := random(n, rng)
		a, proved := Minimize(g, 1<<20)
		same(t, "proved", proved, true)
		check(t, g, a)
		value, _ := Smallest(g)
		same(t, "value", a.Value, value)
		flow, set := ByFlow(n, edges, m)
		same(t, "flow", flow, value)
		same(t, "set of the flow", g.Value(set), value)
	}
}

// TestCertificate checks the numbers of Sections 9.5, 9.6 and 9.9 that are found by hand.
func TestCertificate(t *testing.T) {
	path := Plus(Cut(3, []Edge{{U: 0, V: 1, Cap: 1}, {U: 1, V: 2, Cap: 1}}), []int{1, -3, 1})
	same(t, "path", Table(path), "[0 2 -1 -1 2 4 -1 -1]")
	same(t, "in the base polytope", InBase(path, []int{0, -1, 0}), true)
	value, sets := Smallest(path)
	same(t, "smallest", []any{value, sets}, "[-1 [[1] [0 1] [1 2] [0 1 2]]]")
	// The gap of the workshop at the corner x = (2, -5, 1): the rising order is 2, 3, 1.
	f, x := Workshop().Loss(), []int{2, -5, 1}
	same(t, "corner", Corner(f, []int{0, 1, 2}), x)
	order := []int{1, 2, 0}
	same(t, "gap", dot(x, x)-dot(x, Corner(f, order)), 46)
	in, delta := make([]bool, 3), 0
	for _, e := range order {
		in[e] = true
		delta = min(delta, f.Value(in))
	}
	same(t, "delta", delta-Negative(x), 3)
	a, proved := Minimize(FromTable(0, 1, -1, -1), 9)
	same(t, "two rounds", []any{proved, flows.Members(a.Set), a.Value, a.Sum, a.Weight, a.Rounds}, "[true [0 1] -1 [1 -4] 3 2]")
}

// scaled multiplies f by c, so that rational points become integer.
func scaled(f Function, c int) Function {
	return Function{f.N, func(in []bool) int { return c * f.Value(in) }}
}

// nearest finds the point of the base polytope that is nearest to 0, for a small f: the largest set S that makes
// f(S) - t|S| smallest at the mean t splits the problem in two.
func nearest(f Function) []*big.Rat {
	x := make([]*big.Rat, f.N)
	var solve func(done, open int)
	v := Table(f)
	size := func(k int) int { return len(flows.Members(subset(f.N, k))) }
	solve = func(done, open int) {
		if open == 0 {
			return
		}
		p, q := v[done|open]-v[done], size(open)
		best, value := open, 0
		for k := range v {
			if k&^open == 0 && k != 0 {
				if c := q*(v[done|k]-v[done]) - p*size(k); c < value {
					best, value = k, c
				}
			}
		}
		if value == 0 {
			for e := range f.N {
				if open>>e&1 == 1 {
					x[e] = big.NewRat(int64(p), int64(q))
				}
			}
			return
		}
		solve(done, best)
		solve(done|best, open&^best)
	}
	solve(0, 1<<f.N-1)
	return x
}

func TestNearest(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 7))
	for range 100 {
		f, _, _ := random(6, rng)
		x := nearest(f)
		negative, notPositive := []int{}, []int{}
		total := new(big.Rat)
		for e, xe := range x {
			if xe.Sign() < 0 {
				negative = append(negative, e)
				total.Add(total, xe)
			}
			if xe.Sign() <= 0 {
				notPositive = append(notPositive, e)
			}
		}
		value, sets := Smallest(f)
		same(t, "value", total.RatString(), value)
		small, large := sets[0], sets[0]
		for _, S := range sets {
			if len(S) < len(small) {
				small = S
			}
			if len(S) > len(large) {
				large = S
			}
		}
		same(t, "smallest minimizer", negative, small)
		same(t, "largest minimizer", notPositive, large)
		// No corner is closer: x is nearest exactly if x(s - x) >= 0 for the greedy vector s of -x.
		scale := int64(3600)
		w := make([]int, 6)
		for e, xe := range x {
			w[e] = -int(new(big.Rat).Mul(xe, big.NewRat(scale, 1)).Num().Int64())
		}
		s := Corner(scaled(f, int(scale)), Falling(w))
		same(t, "nearest", -dot(w, s), dot(w, w))
	}
	same(t, "workshop", nearest(Workshop().Loss()), "[-3/2 -3/2 1/1]")
}

// TestRounding tests the bound of Section 9.6 with integers: x = z/T for a sum z of T corners.
func TestRounding(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 8))
	closest := 0.0
	for range 400 {
		n := 2 + rng.IntN(6)
		f, _, _ := random(n, rng)
		z, T := make([]int, n), 1+rng.IntN(6)
		for range T {
			for e, xe := range Corner(f, rng.Perm(n)) {
				z[e] += xe
			}
		}
		up := make([]int, n)
		for e := range z {
			up[e] = -z[e]
		}
		order := Falling(up)
		s := Corner(f, order)
		// gap = x (x - s), times T*T.
		gap := dot(z, z) - T*dot(z, s)
		in, best := make([]bool, n), 0
		for _, e := range order {
			in[e] = true
			best = min(best, f.Value(in))
		}
		delta := best*T - Negative(z)
		if gap < 0 || 2*delta*delta > n*gap {
			t.Fatalf("the bound fails: n %d, gap %d, delta %d", n, gap, delta)
		}
		if gap > 0 {
			closest = max(closest, float64(2*delta*delta)/float64(n*gap))
		}
	}
	if closest < 0.3 {
		t.Error("no case is near the bound", closest)
	}
}

func TestMinimizeTable(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 9))
	var rows []string
	for _, n := range []int{10, 20, 40, 80} {
		edges := flows.RandomGraph(n, 4/float64(n), 9, rng)
		m := RandomModular(n, 15, rng)
		f, asked := Counted(Plus(Cut(n, edges), m))
		a, proved := Minimize(f, 1<<20)
		questions := *asked
		same(t, "proved", proved, true)
		check(t, f, a)
		value, _ := ByFlow(n, edges, m)
		same(t, "flow", a.Value, value)
		rows = append(rows, fmt.Sprint(n, " ", len(edges), " ", a.Value, " ", len(flows.Members(a.Set)), " ", a.Rounds, " ", questions))
	}
	same(t, "table", rows, []string{"10 16 -1 1 9 90", "20 45 -23 19 28 560", "40 83 -91 33 49 1960", "80 158 -69 50 193 15440"})
}

func TestTown(t *testing.T) {
	f, asked := Counted(Cover(Town()))
	chosen, values := Choose(f, 6)
	same(t, "chosen", chosen, []int{3, 6, 4, 8, 0, 7})
	same(t, "values", values, []int{25, 41, 56, 67, 77, 83})
	same(t, "questions", *asked, 45)
	var best []int
	for k := 1; k <= 6; k++ {
		_, v := Largest(f, k)
		best = append(best, v)
	}
	same(t, "best", best, []int{25, 50, 66, 77, 83, 87})
	pair, _ := Largest(f, 2)
	same(t, "best pair", pair, []int{4, 6})
	chosen, _ = Choose(f, 20)
	same(t, "k larger than n", len(chosen), 10)
}

func TestThreeQuarters(t *testing.T) {
	f := Cover([][]int{{0, 1}, {0, 2}, {1, 3}})
	chosen, values := Choose(f, 2)
	same(t, "greedy", []any{chosen, values}, "[[0 1] [2 3]]")
	best, value := Largest(f, 2)
	same(t, "best", []any{best, value}, "[[1 2] 4]")
	rng := rand.New(rand.NewPCG(9, 10))
	least := 1.0
	for range 20000 {
		reach := make([][]int, 4)
		for p := range reach {
			for b := range 5 {
				if rng.IntN(2) == 0 {
					reach[p] = append(reach[p], b)
				}
			}
		}
		g := Cover(reach)
		for k := 1; k <= 3; k++ {
			_, values := Choose(g, k)
			_, top := Largest(g, k)
			if top == 0 {
				continue
			}
			ratio := float64(values[k-1]) / float64(top)
			if bound := 1 - math.Pow(1-1/float64(k), float64(k)); ratio < bound-1e-12 {
				t.Fatalf("k = %d: %v is below %v", k, ratio, bound)
			}
			if k == 2 {
				least = min(least, ratio)
			}
		}
	}
	same(t, "least ratio with two places", least, 0.75)
}

func TestCosts(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 11))
	least := 1.0
	for range 2000 {
		reach := make([][]int, 6)
		cost := make([]int, 6)
		for p := range reach {
			cost[p] = 1 + rng.IntN(8)
			for b := range 12 {
				if rng.IntN(3) == 0 {
					reach[p] = append(reach[p], b)
				}
			}
		}
		g, budget := Cover(reach), 8
		top := 0
		for k, v := range Table(g) {
			if sum(cost, subset(6, k)) <= budget {
				top = max(top, v)
			}
		}
		chosen, value := ChooseWithCosts(g, cost, budget)
		same(t, "value", g.Value(Set(6, chosen...)), value)
		if sum(cost, Set(6, chosen...)) > budget {
			t.Fatal("too expensive")
		}
		if top > 0 {
			least = min(least, float64(value)/float64(top))
		}
	}
	if least < (1-1/math.E)/2 {
		t.Error("the bound fails", least)
	}
	// The quotient greedy choice without the best single element: 2 of 100.
	g := Function{2, func(in []bool) int { return sum([]int{2, 100}, in) }}
	_, value := ChooseWithCosts(g, []int{1, 100}, 100)
	same(t, "single", value, 100)
}

func TestSymmetric(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 12))
	for range 200 {
		n := 2 + rng.IntN(6)
		f := Cut(n, flows.RandomGraph(n, 0.6, 9, rng))
		value, set := SmallestProper(f)
		least := math.MaxInt
		v := Table(f)
		for _, x := range v[1 : len(v)-1] {
			least = min(least, x)
		}
		same(t, "value", value, least)
		same(t, "set", f.Value(Set(n, set...)), value)
	}
	square := Cut(4, []Edge{{U: 0, V: 1, Cap: 3}, {U: 1, V: 2, Cap: 2}, {U: 2, V: 3, Cap: 4}, {U: 0, V: 3, Cap: 1}, {U: 0, V: 2, Cap: 2}})
	same(t, "order", PairOrder(square, [][]int{{0}, {1}, {2}, {3}}), []int{0, 1, 2, 3})
	value, set := SmallestProper(square)
	same(t, "square", []any{value, set}, "[5 [3]]")
}

// between finds all integer c and x with g(S) <= c + x(S) <= f(S) for three elements or fewer.
func between(f, g Function, top int) (lines [][]int) {
	a, b := Table(f), Table(g)
	x := make([]int, f.N+1)
	var try func(i int)
	try = func(i int) {
		if i == len(x) {
			for k := range a {
				if h := x[0] + sum(x[1:], subset(f.N, k)); h < b[k] || h > a[k] {
					return
				}
			}
			lines = append(lines, slices.Clone(x))
			return
		}
		for x[i] = -top; x[i] <= top; x[i]++ {
			try(i + 1)
		}
	}
	try(0)
	return lines
}

func TestSeparation(t *testing.T) {
	f, g := FromTable(0, 3, 2, 4), FromTable(0, 1, 0, 3)
	same(t, "lines", between(f, g, 5), "[[0 1 2] [0 2 1] [0 2 2] [0 3 0] [0 3 1]]")
	rng := rand.New(rand.NewPCG(9, 13))
	found := 0
	for range 40000 {
		u, l := make([]int, 8), make([]int, 8)
		for k := range u {
			u[k], l[k] = rng.IntN(5), rng.IntN(5)-2
		}
		below := true
		for k := range u {
			below = below && l[k] <= u[k]
		}
		up := make([]int, 8)
		for k := range l {
			up[k] = -l[k]
		}
		if !below || !IsSubmodular(FromTable(u...)) || !IsSubmodular(FromTable(up...)) {
			continue
		}
		found++
		if len(between(FromTable(u...), FromTable(l...), 8)) == 0 {
			t.Fatal("no line between", u, l)
		}
	}
	if found < 10 {
		t.Error("too few pairs", found)
	}
	// The roles changed: the submodular function is below, and no line fits.
	low, high := FromTable(0, 1, 0, 0, 1, 1, 1, 0), FromTable(1, 1, 0, 0, 1, 1, 1, 1)
	same(t, "low is submodular", IsSubmodular(low), true)
	minus := make([]int, 8)
	for k, v := range Table(high) {
		minus[k] = -v
		if low.Value(subset(3, k)) > v {
			t.Error("low is not below high")
		}
	}
	same(t, "high is supermodular", IsSubmodular(FromTable(minus...)), true)
	same(t, "no line", len(between(high, low, 6)), 0)
}

func TestTwoPolymatroids(t *testing.T) {
	for _, two := range [][2][]int{{{0, 3, 2, 4}, {0, 1, 4, 4}}, {{0, 2, 2, 3}, {0, 3, 1, 3}}} {
		f1, f2 := two[0], two[1]
		same(t, "two elements", IsSubmodular(FromTable(f1...)) && IsSubmodular(FromTable(f2...)), true)
		same(t, "largest", min(min(f1[1], f2[1])+min(f1[2], f2[2]), f1[3], f2[3]), 3)
		same(t, "smallest", min(f1[0]+f2[3], f1[1]+f2[2], f1[2]+f2[1], f1[3]+f2[0]), 3)
	}
	rng := rand.New(rand.NewPCG(9, 14))
	for range 300 {
		f1, f2 := Table(first(random(3, rng))), Table(first(random(3, rng)))
		least := math.MaxInt
		for k := range f1 {
			least = min(least, f1[k]+f2[7&^k])
		}
		most := math.MinInt
		for a := -60; a <= min(f1[1], f2[1]); a++ {
			for b := -60; b <= min(f1[2], f2[2]); b++ {
				if a+b > min(f1[3], f2[3]) {
					break
				}
				c := min(f1[4], f2[4], f1[5]-a, f2[5]-a, f1[6]-b, f2[6]-b, f1[7]-a-b, f2[7]-a-b)
				most = max(most, a+b+c)
			}
		}
		same(t, "largest sum", most, least)
	}
}

func first(f Function, _ []Edge, _ []int) Function { return f }

func TestQuarter(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 15))
	for range 200 {
		v := Table(Cut(6, flows.RandomGraph(6, 0.5, 9, rng)))
		total, top := 0, 0
		for _, x := range v {
			total, top = total+x, max(top, x)
		}
		if 4*total < top*len(v) {
			t.Fatal("the mean is below a quarter")
		}
	}
	// One arc: only the set with its start has the value 1, so the mean is exactly a quarter.
	arc := FromTable(0, 1, 0, 0)
	same(t, "arc", []any{IsSubmodular(arc), Table(arc)}, "[true [0 1 0 0]]")
}
