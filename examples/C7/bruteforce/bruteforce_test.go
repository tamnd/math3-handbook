package bruteforce

import (
	"math/big"
	"math/rand/v2"
	"slices"
	"strings"
	"testing"
)

func names(edges []Edge, F []int) string {
	var out []string
	for _, i := range F {
		out = append(out, Name(edges[i]))
	}
	return strings.Join(out, " ")
}

func equal(t *testing.T, what string, got, want []int) {
	t.Helper()
	if !slices.Equal(got, want) {
		t.Errorf("%s: got %v, want %v", what, got, want)
	}
}

// optima returns the smallest cost, all optimal solutions by name, and the number of feasible sets.
func optima(family Family, edges []Edge) (value int, best []string, count int) {
	for F := range family {
		count++
		v := Cost(Costs(edges), F)
		if len(best) == 0 || v < value {
			value, best = v, nil
		}
		if v == value {
			best = append(best, names(edges, F))
		}
	}
	return value, best, count
}

// The five answers of Section 1.1: 15, 31, 18, 38 and 48.
func TestFiveQuestions(t *testing.T) {
	roads := Roads()
	d := Distances(8, roads)
	pairs := Complete(d)
	total, all := 0, 0
	for _, e := range roads {
		total += e.Cost
	}
	for _, e := range pairs {
		all += e.Cost
	}
	if total != 57 || all != 226 || len(pairs) != 28 {
		t.Fatalf("roads %d, distances %d", total, all)
	}
	v, best, count := optima(Routes(8, roads, 0, 6), roads)
	if v != 15 || count != 18 || !slices.Equal(best, []string{"DG CD AC"}) {
		t.Errorf("route: %d %v %d", v, best, count)
	}
	v, best, count = optima(Networks(8, roads), roads)
	if v != 31 || count != 814 || len(best) != 12 || best[0] != "BE BH DE DG AB BC CF" {
		t.Errorf("network: %d %v %d", v, best, count)
	}
	v, best, count = optima(Pairings(8, pairs), pairs)
	if v != 18 || count != 105 || !slices.Equal(best, []string{"AB CF DG EH", "AH BE CF DG"}) {
		t.Errorf("pairs: %d %v %d", v, best, count)
	}
	v, best, count = optima(Tours(8), pairs)
	if v != 38 || count != 2520 || len(best) != 3 {
		t.Errorf("tour: %d %v %d", v, best, count)
	}
	if h := HeldKarp(d); h != 38 {
		t.Errorf("Held-Karp: %d", h)
	}
	// The best split has the largest cost, so the program gets the costs with the sign changed.
	c := Costs(roads)
	for i := range c {
		c[i] = -c[i]
	}
	F, v, _ := Best(Splits(8, roads), c)
	if v != -48 {
		t.Errorf("split: %d %s", v, names(roads, F))
	}
	count = 0
	for range Splits(8, roads) {
		count++
	}
	if count != 128 {
		t.Errorf("%d splits", count)
	}
}

// The 29 calls of Section 1.5 for the pairs of the eight towns.
func TestSelfReductionPairs(t *testing.T) {
	pairs := Complete(Distances(8, Roads()))
	S, answers, ok := SelfReduce(Costs(pairs), ValueOf(Pairings(8, pairs)))
	if !ok || names(pairs, S) != "AH BE CF DG" || len(answers) != 29 {
		t.Fatalf("%s %v", names(pairs, S), answers)
	}
	for i, v := range answers[1:] {
		want := 18
		if slices.Contains(S, i) {
			want = 19
		}
		if v != want {
			t.Errorf("call %d for %s: %d", i+2, Name(pairs[i]), v)
		}
	}
}

// Random families with sets that contain each other, negative costs and many ties, and the empty family.
func TestSelfReductionRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 1))
	for range 2000 {
		m := r.IntN(6)
		c := make([]int, m)
		for i := range c {
			c[i] = r.IntN(7) - 3
		}
		var sets [][]int
		for F := range Subsets(m, func([]int) bool { return r.IntN(4) == 0 }) {
			sets = append(sets, slices.Clone(F))
		}
		family := slices.Values(sets)
		S, answers, ok := SelfReduce(c, ValueOf(family))
		if ok != (len(sets) > 0) {
			t.Fatal("empty family")
		}
		if !ok {
			continue
		}
		_, opt, _ := Best(family, c)
		feasible := slices.ContainsFunc(sets, func(F []int) bool { return slices.Equal(F, S) })
		if !feasible || Cost(c, S) != opt || len(answers) != m+1 {
			t.Fatalf("sets %v, costs %v: %v", sets, c, S)
		}
	}
}

var four = [][]int64{{2, 1, 1, 3}, {1, 3, 2, 1}, {1, 1, 4, 2}, {3, 2, 1, 5}}

// The elimination of Section 1.3 and its subdeterminants.
func TestStages(t *testing.T) {
	stages, _ := Stages(Rational(four))
	want := [][]string{
		{"2 1 1 3", "0 5/2 3/2 -1/2", "0 1/2 7/2 1/2", "0 1/2 -1/2 1/2"},
		{"2 1 1 3", "0 5/2 3/2 -1/2", "0 0 16/5 3/5", "0 0 -4/5 3/5"},
		{"2 1 1 3", "0 5/2 3/2 -1/2", "0 0 16/5 3/5", "0 0 0 3/4"},
	}
	for k, rows := range want {
		for i, row := range rows {
			var got []string
			for _, x := range stages[k+1][i] {
				got = append(got, x.RatString())
			}
			if s := strings.Join(got, " "); s != row {
				t.Errorf("after %d pivots, row %d: %s", k+1, i+1, s)
			}
		}
	}
	var minors []int64
	for k := 1; k <= 4; k++ {
		minors = append(minors, Subdeterminant(four, []int{0, 1, 2, 3}[:k], []int{0, 1, 2, 3}[:k]))
	}
	if !slices.Equal(minors, []int64{2, 5, 16, 12}) {
		t.Errorf("minors %v", minors)
	}
	if x := Subdeterminant(four, []int{0, 1, 3}, []int{0, 1, 2}); x != -4 {
		t.Errorf("rows 1, 2, 4 and columns 1, 2, 3: %d", x)
	}
	if x := Bareiss(four); x.Int64() != 12 {
		t.Errorf("Bareiss: %v", x)
	}
}

// Each entry is a quotient of two subdeterminants, also when rows are exchanged, and Bareiss agrees.
func TestSubdeterminants(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 2))
	for range 300 {
		n := 1 + r.IntN(5)
		a := make([][]int64, n)
		for i := range a {
			for range n {
				a[i] = append(a[i], int64(r.IntN(5)-2))
			}
		}
		all := []int{0, 1, 2, 3, 4}[:n]
		if Bareiss(a).Int64() != Subdeterminant(a, all, all) {
			t.Fatalf("Bareiss on %v", a)
		}
		stages, order := Stages(Rational(a))
		last := stages[len(stages)-1]
		k := len(stages) - 1
		bottom := Subdeterminant(a, order[:k], all[:k])
		for i := k; i < n; i++ {
			for j := k; j < n; j++ {
				top := Subdeterminant(a, append(slices.Clone(order[:k]), order[i]), append(slices.Clone(all[:k]), j))
				if last[i][j].Cmp(big.NewRat(top, bottom)) != 0 {
					t.Fatalf("%v after %d pivots at %d, %d", a, k, i, j)
				}
			}
		}
	}
}

// The numbers of the figure on repeated squaring.
func TestBits(t *testing.T) {
	equal(t, "squaring", SquaringBits(8), []int{2, 3, 5, 9, 17, 33, 65, 129, 257})
	equal(t, "reduced", LongestEntry(Digits(8)), []int{5, 10, 12, 17, 23, 29, 34, 37, 37})
	equal(t, "unreduced", Unreduced(Digits(8)), []int{5, 11, 32, 113, 437, 1741, 6955, 27809, 27809})
}

// The certificate of Section 1.4: 3 times the first, 4 times the second and 5 times the third inequality.
func TestFarkas(t *testing.T) {
	A := [][]int{{3, 1}, {-1, -2}, {-1, 1}}
	b := []int{4, -5, 1}
	u := []int{3, 4, 5}
	sum := []int{0, 0}
	right := 0
	for i := range A {
		sum[0] += u[i] * A[i][0]
		sum[1] += u[i] * A[i][1]
		right += u[i] * b[i]
	}
	if sum[0] != 0 || sum[1] != 0 || right != -3 {
		t.Errorf("%v %d", sum, right)
	}
}

// The covers of Section 1.6 on the map: three edges give six towns, and a smallest cover has five.
func TestCover(t *testing.T) {
	roads := Roads()
	M := MaximalMatching(8, []Edge{{1, 4, 4}, {0, 2, 6}, {5, 6, 6}})
	if len(M) != 3 {
		t.Fatal("not a matching")
	}
	if X := []int{0, 1, 2, 4, 5, 6}; !IsCover(roads, X) {
		t.Error("the ends of BE, AC and FG are not a cover")
	}
	if len(SmallestCover(8, roads)) != 5 || !IsCover(roads, []int{0, 1, 2, 4, 6}) {
		t.Error("the smallest cover does not have five towns")
	}
	r := rand.New(rand.NewPCG(7, 3))
	for range 500 {
		n := 1 + r.IntN(8)
		var edges []Edge
		for i := range n {
			for j := range i {
				if r.IntN(3) == 0 {
					edges = append(edges, Edge{j, i, 1})
				}
			}
		}
		M := MaximalMatching(n, edges)
		X := Ends(n, edges, M)
		if !IsCover(edges, X) || len(X) != 2*len(M) || len(X) > 2*len(SmallestCover(n, edges)) {
			t.Fatalf("%v: %v", edges, X)
		}
	}
}

// The greedy cover takes the whole right side of the layers.
func TestGreedyCover(t *testing.T) {
	for _, c := range []struct{ k, right int }{{3, 2}, {8, 12}, {20, 46}, {60, 201}} {
		n, edges := Layers(c.k)
		X := GreedyCover(n, edges)
		left := make([]int, c.k)
		for i := range left {
			left[i] = i
		}
		if len(X) != n-c.k || len(X) != c.right || slices.Min(X) < c.k || !IsCover(edges, left) {
			t.Errorf("k = %d: greedy takes %d of %d on the right", c.k, len(X), n-c.k)
		}
	}
}

// The network of Section 1.7: the closure, the shortest tour and the shortest closed walk.
func TestClosure(t *testing.T) {
	edges := []Edge{{0, 1, 3}, {1, 2, 2}, {2, 3, 4}, {0, 3, 4}, {1, 4, 1}}
	d := Distances(5, edges)
	equal(t, "closure", Costs(Complete(d)), []int{3, 5, 4, 4, 2, 6, 1, 4, 3, 7})
	v, best, _ := optima(Tours(5), Complete(d))
	if v != 15 || len(best) != 2 {
		t.Errorf("tour %d %v", v, best)
	}
	if w := ShortestClosedWalk(5, edges, []int{0, 1, 2, 3, 4}); w != 15 {
		t.Errorf("closed walk %d", w)
	}
	if w := ShortestClosedWalk(8, Roads(), []int{0, 1, 2, 3, 4, 5, 6, 7}); w != 38 {
		t.Errorf("closed walk on the map %d", w)
	}
	if w := ShortestClosedWalk(8, Roads(), []int{0, 5, 7}); w != 30 {
		t.Errorf("closed walk through A, F and H: %d", w)
	}
}

func TestClosureRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 4))
	for range 200 {
		n := 3 + r.IntN(3)
		var edges []Edge
		for i := 1; i < n; i++ {
			edges = append(edges, Edge{r.IntN(i), i, r.IntN(6)}) // a tree, so the graph is connected
		}
		for range r.IntN(4) {
			if u, v := r.IntN(n), r.IntN(n); u != v {
				edges = append(edges, Edge{u, v, r.IntN(6)})
			}
		}
		all := []int{0, 1, 2, 3, 4}[:n]
		d := Distances(n, edges)
		if w, h := ShortestClosedWalk(n, edges, all), HeldKarp(d); w != h {
			t.Fatalf("%v: walk %d, tour %d", edges, w, h)
		}
	}
}

// Both directions of the change between matchings of largest weight and perfect matchings of smallest cost.
func TestMatchingTransform(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 5))
	matchings := func(n int, edges []Edge) Family {
		return Subsets(len(edges), func(F []int) bool {
			return len(F) == 0 || slices.Max(degrees(n, edges, F)) <= 1
		})
	}
	for range 200 {
		n := 1 + r.IntN(5)
		var edges, minus []Edge
		sum := 0
		for i := range n {
			for j := range i {
				if r.IntN(3) > 0 {
					c := r.IntN(12) - 3
					edges = append(edges, Edge{j, i, c})
					minus = append(minus, Edge{j, i, -c})
					sum += max(c, -c)
				}
			}
		}
		// The largest weight in the graph is minus the smallest cost of a perfect matching in the doubled graph.
		_, v, _ := Best(matchings(n, minus), Costs(minus))
		double := slices.Clone(minus)
		for _, e := range edges {
			double = append(double, Edge{e.U + n, e.V + n, 0})
		}
		for i := range n {
			double = append(double, Edge{i, i + n, 0})
		}
		if _, w, _ := Best(Pairings(2*n, double), Costs(double)); w != v {
			t.Fatalf("%v: %d and %d", edges, v, w)
		}
		// The weights sum + 1 - c(e) find a cheapest perfect matching, or show that there is none.
		weights := Costs(edges)
		for i, c := range weights {
			weights[i] = -(sum + 1 - c)
		}
		M, _, _ := Best(matchings(n, edges), weights)
		_, best, ok := Best(Pairings(n, edges), Costs(edges))
		if perfect := 2*len(M) == n; perfect != ok || ok && Cost(Costs(edges), M) != best {
			t.Fatalf("%v: %v", edges, M)
		}
	}
}

var five = []Thing{{36, 7}, {23, 4}, {29, 6}, {14, 3}, {41, 8}}

// The five things of Section 1.8 with the limit 15.
func TestKnapsack(t *testing.T) {
	S := ByValue(five, 15)
	v, w := Total(five, S)
	if v != 78 || w != 15 {
		t.Errorf("%v: value %d, weight %d", S, v, w)
	}
	equal(t, "best things", S, []int{1, 3, 4})
	rounded := Rounded(five, 1, 2)
	var got []int
	for _, x := range rounded {
		got = append(got, x.Value)
	}
	equal(t, "rounded", got, []int{8, 5, 7, 3, 10})
	small := func(S []int) bool { _, w := Total(five, S); return w <= 15 }
	count := 0
	var values []int
	for S := range Subsets(5, small) {
		count++
		if r, _ := Total(rounded, S); r == 18 {
			v, _ := Total(five, S)
			values = append(values, v)
		} else if r > 18 {
			t.Errorf("%v has the rounded value %d", S, r)
		}
	}
	equal(t, "true values", values, []int{77, 78})
	if count != 19 {
		t.Errorf("%d sets fit", count)
	}
	if v, _ := Total(five, Approximate(five, 15, 1, 2)); v < 77 {
		t.Errorf("approximate value %d", v)
	}
	equal(t, "greedy", Greedy(five, 15), []int{1, 0}) // the value 59
}

// The table of the exercise on the table over the values.
func TestSmallTable(t *testing.T) {
	things := []Thing{{3, 4}, {2, 3}, {4, 6}}
	v, w := Total(things, ByValue(things, 9))
	if v != 6 || w != 9 {
		t.Errorf("value %d, weight %d", v, w)
	}
}

func TestApproximateRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 6))
	for range 1000 {
		things := make([]Thing, 1+r.IntN(6))
		for i := range things {
			things[i] = Thing{r.IntN(100), 1 + r.IntN(20)}
		}
		limit := r.IntN(30)
		opt, w := Total(things, ByValue(things, limit))
		if w > limit {
			t.Fatal("too heavy")
		}
		fits := func(S []int) bool { _, w := Total(things, S); return w <= limit }
		minus := make([]int, len(things))
		for i := range things {
			minus[i] = -things[i].Value
		}
		if _, v, _ := Best(Subsets(len(things), fits), minus); -v != opt {
			t.Fatalf("%v, limit %d: %d and %d", things, limit, opt, -v)
		}
		for _, e := range [][2]int{{1, 2}, {1, 5}, {9, 10}} {
			v, w := Total(things, Approximate(things, limit, e[0], e[1]))
			if w > limit || v*e[1] < opt*(e[1]-e[0]) {
				t.Fatalf("%v, limit %d, eps %v: %d of %d", things, limit, e, v, opt)
			}
		}
		if limit >= 20 {
			v, w := Total(things, Greedy(things, limit))
			if w > limit || 2*v < opt {
				t.Fatalf("%v, limit %d: greedy %d of %d", things, limit, v, opt)
			}
		}
	}
}

// The table of Section 1.9.
func TestGrowth(t *testing.T) {
	for _, want := range []Growth{
		{6, 60, 360, 32, 165},
		{7, 360, 2520, 64, 486},
		{8, 2520, 20160, 128, 1351},
		{9, 20160, 181440, 256, 3592},
		{10, 181440, 1814400, 512, 9225},
		{11, 1814400, 19958400, 1024, 23050},
	} {
		if got := CountGrowth(want.Towns); got != want {
			t.Errorf("got %+v, want %+v", got, want)
		}
	}
}

// The map without the road DG, from the first check question and from the exercise about your own map.
func TestClosedRoad(t *testing.T) {
	roads := slices.DeleteFunc(Roads(), func(e Edge) bool { return Name(e) == "DG" })
	d := Distances(8, roads)
	pairs := Complete(d)
	if v, best, _ := optima(Routes(8, roads, 0, 6), roads); v != 17 || !slices.Equal(best, []string{"CF AC FG"}) {
		t.Errorf("route: %d %v", v, best)
	}
	if v, best, _ := optima(Networks(8, roads), roads); v != 33 || !slices.Contains(best, "BE BH DE AB BC CF FG") {
		t.Errorf("network: %d %v", v, best)
	}
	if v, best, _ := optima(Pairings(8, pairs), pairs); v != 20 || !slices.Contains(best, "AB CD EH FG") {
		t.Errorf("pairs: %d %v", v, best)
	}
	if v, _, _ := optima(Tours(8), pairs); v != 50 || HeldKarp(d) != 50 || d[3][6] != 16 {
		t.Errorf("tour: %d", v)
	}
	c := Costs(roads)
	for i := range c {
		c[i] = -c[i]
	}
	if _, v, _ := Best(Splits(8, roads), c); v != -44 {
		t.Errorf("split: %d", -v)
	}
}

// The large numbers of Sections 1.1 to 1.3.
func TestLargeNumbers(t *testing.T) {
	tours := func(n int64) *big.Int {
		f := new(big.Int).MulRange(1, n-1)
		return f.Rsh(f, 1)
	}
	limit := new(big.Int).Exp(big.NewInt(10), big.NewInt(29), nil)
	if tours(30).Cmp(limit.Mul(limit, big.NewInt(44))) <= 0 {
		t.Error("29!/2 is too small")
	}
	years := new(big.Int).Div(tours(30), big.NewInt(1e9*366*24*3600))
	if years.Cmp(big.NewInt(1e14)) <= 0 {
		t.Error("the years are too few")
	}
	if tours(20).Int64() != 60822550204416000 {
		t.Error("19!/2", tours(20))
	}
	pairings := 1
	for k := 29; k > 1; k -= 2 {
		pairings *= k
	}
	if pairings != 6190283353629375 {
		t.Error("pairings", pairings)
	}
	for _, x := range []struct{ power, n int64 }{{2, 6}, {3, 7}, {5, 10}} {
		for n := int64(3); n < 30; n++ {
			p := new(big.Int).Exp(big.NewInt(n), big.NewInt(x.power), nil)
			if (tours(n).Cmp(p) > 0) != (n >= x.n) {
				t.Errorf("n = %d against the power %d", n, x.power)
			}
		}
	}
}
