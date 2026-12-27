package tour

import (
	"fmt"
	"math/big"
	"math/rand/v2"
	"slices"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C7/matching"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func same(t *testing.T, what string, got, want any) {
	t.Helper()
	if g, w := fmt.Sprint(got), fmt.Sprint(want); g != w {
		t.Errorf("%s: %s, want %s", what, g, w)
	}
}

func isRat(t *testing.T, what string, got *big.Rat, a, b int64) {
	t.Helper()
	if got.Cmp(rat(a, b)) != 0 {
		t.Errorf("%s: %s, want %s", what, got.RatString(), rat(a, b).RatString())
	}
}

// word gives the towns of a word of capital letters.
func word(s string) (w []int) {
	for _, c := range s {
		w = append(w, int(c-'A'))
	}
	return w
}

func pairs(s ...string) (p [][2]int) {
	for _, x := range s {
		w := word(x)
		p = append(p, [2]int{w[0], w[1]})
	}
	return p
}

// part returns the costs between the towns of a word.
func part(d [][]int, towns []int) [][]int {
	c := make([][]int, len(towns))
	for i, u := range towns {
		for _, v := range towns {
			c[i] = append(c[i], d[u][v])
		}
	}
	return c
}

func set(n int, towns ...int) []bool {
	in := make([]bool, n)
	for _, v := range towns {
		in[v] = true
	}
	return in
}

func points(n int, seed uint64) [][]int {
	g, _ := matching.RandomPoints(n, rand.New(rand.NewPCG(seed, 12)))
	return Matrix(g)
}

// TestEightTowns has the numbers of Sections 12.1 to 12.3.
func TestEightTowns(t *testing.T) {
	d := EightTowns()
	length, best := Best(d)
	var names []string
	for _, b := range best {
		names = append(names, Name(b))
	}
	same(t, "best", length, 38)
	same(t, "best tours", names, "[ABCFGDEH ABHEDGFC ACFGDEBH ACFGDEHB AHBEDGFC AHEDGFCB]")
	same(t, "alphabet", Length(d, word("ABCDEFGH")), 56)
	s := Christofides(d)
	same(t, "tree", s.Tree, pairs("BE", "BH", "DE", "DG", "AB", "BC", "CF"))
	same(t, "cost of the tree", Cost(d, s.Tree), 31)
	same(t, "odd", Name(s.Odd), "AFGH")
	same(t, "matching", s.Match, pairs("AH", "FG"))
	same(t, "cost of the matching", Cost(d, s.Match), 11)
	same(t, "walk", Name(s.Walk), "ABEDGFCBH")
	same(t, "length of the walk", Length(d, s.Walk), 42)
	same(t, "tour", Name(s.Tour), "ABEDGFCH")
	same(t, "length of the tour", Length(d, s.Tour), 42)
	same(t, "another circuit", Length(d, word("ABCFGDEBH")), 42)
	same(t, "its shortcut", Length(d, word("ABCFGDEH")), 38)
	walk, tour := DoubleTree(d, 0)
	same(t, "doubled tree", Name(walk), "ABEDGDEBHBCFCB")
	same(t, "its length", Length(d, walk), 62)
	same(t, "its tour", Name(tour), "ABEDGHCF")
	same(t, "length of its tour", Length(d, tour), 54)
	// The tour through A, F, G, H of the best tour ABCFGDEH, as two matchings.
	same(t, "tour of the odd towns", Length(d, word("AFGH")), 11+6+12+5)
}

// TestSimple has the table of nearest neighbor and nearest insertion.
func TestSimple(t *testing.T) {
	d := EightTowns()
	neighbor := []string{"ABEDGFCH 42", "BEDGFCAH 38", "CBEDGFAH 48", "DEBHACFG 38", "EBHACDGF 48", "FCBEDGHA 50",
		"GDEBHACF 38", "HBEDGFCA 38"}
	insertion := []int{42, 48, 38, 42, 50, 38, 42, 42}
	for s := range 8 {
		tour := NearestNeighbor(d, s)
		same(t, "nearest neighbor", fmt.Sprint(Name(tour), " ", Length(d, tour)), neighbor[s])
		tour, lengths := NearestInsertion(d, s)
		same(t, "nearest insertion", lengths[len(lengths)-1], insertion[s])
		if err := CheckTour(8, tour); err != nil {
			t.Error(err)
		}
		if s == 0 {
			same(t, "steps from A", Name(tour), "AHCFGDEB")
			same(t, "lengths from A", lengths, "[10 18 24 32 34 40 42]")
		}
	}
}

// TestRelaxationOfEightTowns has the numbers of Sections 12.4 and 12.6.
func TestRelaxationOfEightTowns(t *testing.T) {
	d := EightTowns()
	r, err := Relax(d)
	if err != nil {
		t.Fatal(err)
	}
	isRat(t, "value", r.Value, 38, 1)
	same(t, "rounds", len(r.Rounds), 2)
	isRat(t, "round 1", r.Rounds[0].Value, -36, 1) // the loop maximizes minus the costs
	for i, x := range r.Rounds[0].X {
		switch e := Name(r.Pairs[i][:]); e {
		case "AH", "BE", "CF", "DG":
			isRat(t, e, x, 2, 1)
		default:
			isRat(t, e, x, 0, 1)
		}
	}
	last := ""
	for i, x := range r.X {
		if x.Sign() != 0 {
			isRat(t, "the last solution", x, 1, 1)
			last += Name(r.Pairs[i][:]) + " "
		}
	}
	same(t, "the tour ACFGDEBH", len(strings.Fields(last)), 8)
	for _, e := range []string{"AC", "CF", "FG", "DG", "DE", "BE", "BH", "AH"} {
		if !strings.Contains(last, e) {
			t.Errorf("the pair %s is not in %s", e, last)
		}
	}
	// The dual solution of the program: the prices 3, 2, 3, 1, 2, 2, 3, 2 and the width 1 for the set of D and G.
	for v, want := range []int64{3, 2, 3, 1, 2, 2, 3, 2} {
		isRat(t, "price", r.Prices[v], want, 1)
	}
	same(t, "sets", len(r.Sets), 1)
	isRat(t, "width", r.Widths[0], 1, 1)
	for v, in := range r.Sets[0] {
		if (in == r.Sets[0][3]) != (v == 3 || v == 6) {
			t.Errorf("the set %v is not that of D and G", r.Sets[0])
		}
	}
	// The dual solution of the text: radii 3 at A and F, 2 at the other towns, and a ring of width 1 around C and F.
	hand := Node{Prices: Zero(8), Sets: [][]bool{set(8, 2, 5)}, Widths: []*big.Rat{rat(1, 1)}}
	for v := range hand.Prices {
		hand.Prices[v] = rat(2, 1)
	}
	hand.Prices[0], hand.Prices[5] = rat(3, 1), rat(3, 1)
	bound, err := CheckProof(d, []Node{hand}, 38)
	if err != nil {
		t.Error(err)
	}
	isRat(t, "bound of the text", bound, 38, 1)
	if _, err := CheckProof(d, []Node{{Branch: [2]int{0, 1}, In: 1, Out: 1}, hand}, 38); err == nil {
		t.Error("a proof with the same child twice passes")
	}
	tight := ""
	for _, e := range AllPairs(8) {
		if hand.rest(d, e).Sign() == 0 {
			tight += Name(e[:]) + " "
		}
	}
	same(t, "tight pairs", tight, "AB AC AH BC BE BH CD CF DE DG EH FG ")
	// Two short tours satisfy all equations of the degrees.
	same(t, "two short tours", Length(d, word("ABEH"))+Length(d, word("CDGF")), 38)
	for s, want := range []int64{36, 35, 37, 37, 36, 37, 37, 35} {
		isRat(t, "one-tree", FindOneTree(d, Zero(8), s).Bound, want, 1)
	}
	same(t, "degrees", FindOneTree(d, Zero(8), 0).Degree, "[2 4 2 2 2 1 1 2]")
}

func one(int, OneTree) *big.Rat { return rat(1, 1) }

// TestSixTowns has the three rounds of Section 12.6 for the towns C, ..., H with the special town G.
func TestSixTowns(t *testing.T) {
	d := part(EightTowns(), word("CDEFGH"))
	length, _ := Best(d)
	same(t, "best", length, 32)
	log, best := Ascent(d, 4, 5, one)
	isRat(t, "bound", best, 32, 1)
	same(t, "rounds", len(log), 3)
	for k, want := range []struct {
		bound  int64
		degree string
		pairs  [][2]int
	}{
		{28, "[2 3 2 2 2 1]", [][2]int{{1, 2}, {2, 5}, {0, 1}, {0, 3}, {1, 4}, {3, 4}}},
		{30, "[2 3 2 2 2 1]", [][2]int{{1, 2}, {2, 5}, {0, 1}, {0, 3}, {1, 4}, {3, 4}}},
		{32, "[2 2 2 2 2 2]", [][2]int{{1, 2}, {2, 5}, {0, 3}, {0, 5}, {1, 4}, {3, 4}}},
	} {
		tree := log[k].Tree
		isRat(t, "bound", tree.Bound, want.bound, 1)
		same(t, "degrees", tree.Degree, want.degree)
		for _, e := range want.pairs {
			if !slices.Contains(tree.Pairs, e) {
				t.Errorf("round %d: the pair %v is missing in %v", k+1, e, tree.Pairs)
			}
		}
		isRat(t, "price of D", log[k].Prices[1], int64(k), 1)
		isRat(t, "price of H", log[k].Prices[5], int64(-k), 1)
	}
	same(t, "tour", Length(d, []int{0, 3, 4, 1, 2, 5}), 32)
}

// TestThreePaths has the numbers of Section 12.7: the relaxation 3k+3, a best tour 4k+2, the algorithm.
func TestThreePaths(t *testing.T) {
	for k := 1; k <= 3; k++ {
		d, _ := matching.Distances(ThreePaths(k))
		r, err := Relax(d)
		if err != nil {
			t.Fatal(err)
		}
		isRat(t, "relaxation", r.Value, int64(3*k+3), 1)
		want := 4*k + 2
		if k <= 2 {
			length, _ := Best(d)
			same(t, "best tour", length, want)
		} else {
			run, err := BranchAndCut(d, Christofides(d).Tour, 8)
			if err != nil {
				t.Fatal(err)
			}
			if _, err := CheckProof(d, run.Nodes, want); err != nil {
				t.Error(err)
			}
			same(t, "best tour", Length(d, run.Tour), want)
		}
		same(t, "algorithm", Length(d, Christofides(d).Tour), 4*k+3)
	}
}

// TestStrip has the answer 3k against the optimum 2k+1.
func TestStrip(t *testing.T) {
	for k := 2; k <= 12; k++ {
		d := Strip(k)
		var zigzag [][2]int
		for i := range 2 * k {
			zigzag = append(zigzag, [2]int{i, i + 1})
		}
		same(t, "the tree is a cheapest one", Cost(d, zigzag), Cost(d, Tree(d)))
		s := FromTree(d, zigzag)
		same(t, "matching", s.Match, [][2]int{{0, 2 * k}})
		same(t, "length", Length(d, s.Tour), 3*k)
		var up, down []int
		for v := range 2*k + 1 {
			if v%2 == 0 {
				up = append(up, v)
			} else {
				down = append([]int{v}, down...)
			}
		}
		same(t, "short tour", Length(d, append(up, down...)), 2*k+1)
	}
	length, _ := Best(Strip(4))
	same(t, "optimum for k = 4", length, 9)
}

// TestWheel is Exercise 12.6: the doubled star gives 2n−2 against n.
func TestWheel(t *testing.T) {
	for n := 6; n <= 9; n++ {
		d := Wheel(n)
		length, _ := Best(d)
		same(t, "best", length, n)
		same(t, "order of the leaves", Length(d, wheelOrder(d)), 2*n-2)
	}
}

// wheelOrder returns a tour from the hub on which no two neighbors of the rim follow each other.
func wheelOrder(d [][]int) []int {
	tour, used := []int{0}, make([]bool, len(d))
	var try func() bool
	try = func() bool {
		if len(tour) == len(d) {
			return true
		}
		for v := 1; v < len(d); v++ {
			if !used[v] && (len(tour) == 1 || d[tour[len(tour)-1]][v] == 2) {
				used[v], tour = true, append(tour, v)
				if try() {
					return true
				}
				used[v], tour = false, tour[:len(tour)-1]
			}
		}
		return false
	}
	try()
	return tour
}

// TestPaths has the numbers of Section 12.8 for the algorithm of Hoogeveen.
func TestPaths(t *testing.T) {
	d := EightTowns()
	for _, c := range []struct {
		ends, wrong, walk, path string
		match, length, best     int
	}{
		{"AG", "FH", "ABHFCBEDG", "ABHFCEDG", 14, 45, 33},
		{"AH", "FG", "ABEDGFCBH", "ABEDGFCH", 6, 37, 33},
	} {
		e := word(c.ends)
		h := Hoogeveen(d, e[0], e[1])
		same(t, c.ends, fmt.Sprint(Name(h.Wrong), Name(h.Walk), Name(h.Path), Cost(d, h.Match), PathLength(d, h.Path)),
			fmt.Sprint(c.wrong, c.walk, c.path, c.match, c.length))
		same(t, "best", bestPath(d, e[0], e[1]), c.best)
	}
	for s := range 8 {
		for u := range s {
			h, best := Hoogeveen(d, s, u), bestPath(d, s, u)
			if err := CheckTour(8, h.Path); err != nil || h.Path[0] != s || h.Path[7] != u {
				t.Error(err, h.Path)
			}
			if 3*PathLength(d, h.Path) > 5*best {
				t.Errorf("%d to %d: %d against %d", s, u, PathLength(d, h.Path), best)
			}
		}
	}
}

// bestPath makes the step from t to s so cheap that a best tour uses it.
func bestPath(d [][]int, s, t int) int {
	c := part(d, []int{0, 1, 2, 3, 4, 5, 6, 7})
	c[s][t], c[t][s] = -1000, -1000
	length, _ := Best(c)
	return length + 1000
}

// TestDirected has the numbers of Section 12.8 for the five towns.
func TestDirected(t *testing.T) {
	d := FiveTowns()
	same(t, "costs", d, "[[0 2 7 9 7] [2 0 5 7 9] [6 8 0 2 4] [4 6 4 0 2] [8 10 2 4 0]]")
	rounds, walk, tour := Directed(d)
	same(t, "rounds", rounds, "[{[0 1 2 3 4] [[0 1] [2 3 4]] 10} {[0 2] [[0 2]] 13}]")
	same(t, "walk", walk, "[0 1 0 2 3 4 2]")
	same(t, "length of the walk", Length(d, walk), 23)
	same(t, "tour", tour, "[0 1 2 3 4]")
	same(t, "length of the tour", Length(d, tour), 19)
	length, _ := Best(d)
	same(t, "best", length, 19)
	rng := rand.New(rand.NewPCG(5, 12))
	for range 20 {
		n := 3 + rng.IntN(5)
		d := make([][]int, n)
		for u := range d {
			for v := range n {
				d[u] = append(d[u], 1+rng.IntN(50))
				if u == v {
					d[u][v] = 0
				}
			}
		}
		for k := range d {
			for u := range d {
				for v := range d {
					d[u][v] = min(d[u][v], d[u][k]+d[k][v])
				}
			}
		}
		rounds, _, tour := Directed(d)
		length, _ := Best(d)
		if 1<<len(rounds) > n || CheckTour(n, tour) != nil || Length(d, tour) > len(rounds)*length {
			t.Errorf("%d towns, %d rounds: %d against %d", n, len(rounds), Length(d, tour), length)
		}
	}
}

// TestSmallInstances compares all methods with the complete search.
func TestSmallInstances(t *testing.T) {
	for seed := uint64(1); seed <= 12; seed++ {
		n := 5 + int(seed)%4
		d := points(n, seed)
		best, _ := Best(d)
		s, w := Christofides(d), rat(0, 1)
		r, err := Relax(d)
		if err != nil {
			t.Fatal(err)
		}
		w.Mul(r.Value, rat(int64(3*n-2), int64(2*n))) // the factor 3/2 − 1/n
		length := Length(d, s.Tour)
		if rat(int64(length), 1).Cmp(w) > 0 || length < best || r.Value.Cmp(rat(int64(best), 1)) > 0 {
			t.Errorf("seed %d: %d, best %d, relaxation %s", seed, length, best, r.Value.RatString())
		}
		_, bound := Ascent(d, 0, 60, Shrinking(16))
		if bound.Cmp(r.Value) > 0 {
			t.Errorf("seed %d: the ascent gives %s above %s", seed, bound.RatString(), r.Value.RatString())
		}
		if n == 5 { // each corner for five towns is a tour
			isRat(t, "five towns", r.Value, int64(best), 1)
		}
		run, err := BranchAndCut(d, s.Tour, 3)
		if err != nil {
			t.Fatal(err)
		}
		if _, err := CheckProof(d, run.Nodes, best); err != nil || Length(d, run.Tour) != best {
			t.Error(seed, err, Length(d, run.Tour), best)
		}
		for start := range n {
			ni, _ := NearestInsertion(d, start)
			if Length(d, ni) > 2*best {
				t.Errorf("nearest insertion: %d against %d", Length(d, ni), best)
			}
		}
	}
}

// TestShortTours is for the exercises: two short tours, the assignment with the same costs in both directions, and a
// tour whose longest road is as short as possible.
func TestShortTours(t *testing.T) {
	d := Matrix(matching.TwoTriangles())
	length, _ := Best(d)
	same(t, "two triangles", length, 24)
	same(t, "two short tours", Length(d, []int{0, 1, 2})+Length(d, []int{3, 4, 5}), 6)
	cover := CycleCover(EightTowns(), []int{0, 1, 2, 3, 4, 5, 6, 7})
	same(t, "cheapest cover by cycles", cover.Cost, 36)
	same(t, "its cycles", cover.Cycles, "[[0 1 4 7] [2 5] [3 6]]")
	e := EightTowns()
	for limit := 1; ; limit++ {
		c := part(e, []int{0, 1, 2, 3, 4, 5, 6, 7})
		for u := range c {
			for v := range c {
				if c[u][v] <= limit {
					c[u][v] = 0
				}
			}
		}
		if n, tours := Best(c); n == 0 {
			same(t, "shortest limit for one road", fmt.Sprint(limit, " ", len(tours)), "6 6")
			break
		}
	}
}

// TestFortyTowns has the numbers of the branch and cut of Section 12.9.
func TestFortyTowns(t *testing.T) {
	t.Parallel()
	d := points(40, 4)
	s := Christofides(d)
	same(t, "tree", Cost(d, s.Tree), 4259)
	same(t, "algorithm", Length(d, s.Tour), 5469)
	start := Improve(d, s.Tour)
	same(t, "improved", Length(d, start), 5339)
	_, bound := Ascent(d, 0, 150, Shrinking(16))
	isRat(t, "ascent", bound, 5075*64+9, 64)
	run, err := BranchAndCut(d, start, 6)
	if err != nil {
		t.Fatal(err)
	}
	same(t, "nodes, cuts, pairs, restarts", []int{len(run.Nodes), run.Cuts, len(run.Pairs), run.Restart}, "[9 73 154 1]")
	isRat(t, "root", run.Nodes[0].Value, 10151, 2)
	if err := CheckTour(40, run.Tour); err != nil {
		t.Error(err)
	}
	same(t, "best tour", Length(d, run.Tour), 5127)
	smallest, err := CheckProof(d, run.Nodes, 5127)
	if err != nil {
		t.Error(err)
	}
	isRat(t, "smallest bound", smallest, 10253, 2)
	if _, err := CheckProof(d, run.Nodes, 5128); err == nil {
		t.Error("the check accepts a wrong length")
	}
}

// TestSixtyTowns has the numbers of Exercise 12.17.
func TestSixtyTowns(t *testing.T) {
	t.Parallel()
	d := points(60, 1)
	s := Christofides(d)
	same(t, "tree", Cost(d, s.Tree), 5315)
	same(t, "algorithm", Length(d, s.Tour), 6683)
	same(t, "improved", Length(d, Improve(d, s.Tour)), 6317)
	_, bound := Ascent(d, 0, 150, Shrinking(16))
	isRat(t, "ascent", bound, 6167*64+59, 64)
	r, err := Relax(d)
	if err != nil {
		t.Fatal(err)
	}
	isRat(t, "relaxation", r.Value, 12337, 2)
}
