package approx

import (
	"fmt"
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C7/bruteforce"
	"github.com/tamnd/math3-handbook/examples/C7/matching"
)

func text(v []*big.Rat) string {
	s := ""
	for i, a := range v {
		if i > 0 {
			s += " "
		}
		if a == nil {
			s += "-"
		} else {
			s += a.RatString()
		}
	}
	return s
}

func want(t *testing.T, name string, got, want any) {
	t.Helper()
	if g, w := fmt.Sprint(got), fmt.Sprint(want); g != w {
		t.Errorf("%s: got %s, want %s", name, g, w)
	}
}

func ones(n int) []int {
	w := make([]int, n)
	for i := range w {
		w[i] = 1
	}
	return w
}

// within reports whether cost ≤ ratio · value.
func within(cost int, ratio, value *big.Rat) bool {
	return rat(cost).Cmp(new(big.Rat).Mul(ratio, value)) <= 0
}

func bestCover(g Graph, w []int) int {
	_, v, _ := bruteforce.Best(bruteforce.Subsets(g.N, func(X []int) bool { return isCover(g, X) }), w)
	return v
}

func isCover(g Graph, X []int) bool {
	in := make([]bool, g.N)
	for _, v := range X {
		in[v] = true
	}
	for _, e := range g.Edges {
		if !in[e.U] && !in[e.V] {
			return false
		}
	}
	return true
}

func bestSets(s SetCover) int {
	_, v, _ := bruteforce.Best(bruteforce.Subsets(len(s.Sets), s.Covers), s.Cost)
	return v
}

func bestForest(g Graph, pairs [][2]int) (F []int, cost int) {
	F, cost, _ = bruteforce.Best(bruteforce.Subsets(len(g.Edges), func(F []int) bool { return Joins(g, F, pairs) }), costs(g))
	return F, cost
}

func costs(g Graph) []int {
	c := make([]int, len(g.Edges))
	for i, e := range g.Edges {
		c[i] = e.Cost
	}
	return c
}

func randomGraph(n int, p float64, most int, rng *rand.Rand) Graph {
	g := Graph{N: n}
	for u := range n {
		for v := range u {
			if rng.Float64() < p {
				g.Edges = append(g.Edges, Edge{U: v, V: u, Cost: rng.IntN(most + 1)})
			}
		}
	}
	return g
}

func TestTown(t *testing.T) {
	s := Town()
	x, y, value := s.Program()
	want(t, "x", text(x), "2/3 1/3 1/3 1/3 1/2 1/2 1/2")
	want(t, "y", text(y), "1/3 1/3 1/3 2/3 1/2 1/2 1/2")
	want(t, "value", value.RatString(), "19/6")
	want(t, "best", bestSets(s), 4)
	want(t, "f", s.Often(), 3)
	want(t, "rounded", s.Round(x), "[0 1 2 3 4 5 6]")
	chosen, price := s.Greedy()
	want(t, "greedy", fmt.Sprint(chosen, " ", text(price)), "[0 4 1 5] 1/3 1/3 1/3 1 1/2 1/2 1")
	s.Sets, s.Cost = s.Sets[1:], s.Cost[1:] // the first question of the section closes site 1
	_, _, value = s.Program()
	want(t, "without site 1", value.RatString(), "9/2")
}

func TestHalfIntegral(t *testing.T) {
	five := Graph{N: 5, Edges: []Edge{{U: 0, V: 1}, {U: 1, V: 2}, {U: 2, V: 3}, {U: 3, V: 4}, {U: 0, V: 4}}}
	x, value := CoverProgram(five, ones(5))
	want(t, "C5", text(x)+" = "+value.RatString(), "1/2 1/2 1/2 1/2 1/2 = 5/2")
	want(t, "cover of C5", bestCover(five, ones(5)), 3)
	x, value = CoverProgram(Halves(), ones(8))
	want(t, "Halves", text(x)+" = "+value.RatString(), "1/2 1/2 1/2 1/2 1/2 1 0 0 = 7/2")
	want(t, "cover of Halves", bestCover(Halves(), ones(8)), 4)

	rng := rand.New(rand.NewPCG(10, 2))
	half := big.NewRat(1, 2)
	for range 150 {
		g, w := randomGraph(8, 0.35, 0, rng), make([]int, 8)
		for v := range w {
			w[v] = rng.IntN(5) // zero is allowed
		}
		x, value := CoverProgram(g, w)
		var one, up []int
		zero := make([]bool, g.N)
		for v, a := range x {
			switch {
			case a.Sign() == 0:
				zero[v] = true
			case a.Cmp(half) == 0:
				up = append(up, v)
			case a.Cmp(rat(1)) == 0:
				one, up = append(one, v), append(up, v)
			default:
				t.Fatalf("the entry %s", a)
			}
		}
		if !isCover(g, up) || !within(Weight(w, up), rat(2), value) {
			t.Fatal("rounding up")
		}
		// A cheapest cover with all of V1 and nothing of V0 costs as much as a cheapest cover.
		_, v, _ := bruteforce.Best(bruteforce.Subsets(g.N, func(X []int) bool {
			in := make([]bool, g.N)
			for _, a := range X {
				if zero[a] {
					return false
				}
				in[a] = true
			}
			for _, a := range one {
				if !in[a] {
					return false
				}
			}
			return isCover(g, X)
		}), w)
		want(t, "Nemhauser and Trotter", v, bestCover(g, w))
	}
}

func TestCompleteGraphs(t *testing.T) {
	for n := 3; n <= 7; n++ {
		g := Graph{N: n}
		for u := range n {
			for v := range u {
				g.Edges = append(g.Edges, Edge{U: v, V: u})
			}
		}
		_, value := CoverProgram(g, ones(n))
		want(t, "program", value.RatString(), big.NewRat(int64(n), 2).RatString())
		want(t, "cover", bestCover(g, ones(n)), n-1)
	}
}

func TestSetCover(t *testing.T) {
	bad := Bad(5)
	want(t, "costs", bad.Cost, "[60 30 20 15 12 61]")
	chosen, price := bad.Greedy()
	want(t, "greedy", fmt.Sprint(chosen, Weight(bad.Cost, chosen), bestSets(bad)), "[4 3 2 1 0] 137 61")
	want(t, "prices", text(price), "60 30 20 15 12")
	bad.Cost[5] = 59
	chosen, _ = bad.Greedy()
	want(t, "a large set for 59", chosen, "[5]")
	bad.Cost[5] = 61
	want(t, "Harmonic(5)", Harmonic(5).RatString(), "137/60")
	_, _, value := bad.Program()
	want(t, "program", value.RatString(), "61")
	for k := 2; k <= 9; k++ { // greedy pays L·H(k), the optimum is L + 1
		s := Bad(k)
		chosen, _ := s.Greedy()
		want(t, "bad family", rat(Weight(s.Cost, chosen)).RatString(), new(big.Rat).Mul(rat(s.Cost[0]), Harmonic(k)).RatString())
		want(t, "optimum", bestSets(s), s.Cost[0]+1)
	}

	five := SetCover{6, [][]int{{0, 1, 2}, {3, 4, 5}, {0, 1, 3, 4}, {2, 5}, {5}}, []int{3, 3, 3, 3, 1}}
	chosen, price = five.Greedy()
	want(t, "five sets", fmt.Sprint(chosen, Weight(five.Cost, chosen), bestSets(five)), "[2 4 0] 7 6")
	want(t, "prices", text(price), "3/4 3/4 3 3/4 3/4 1")
	_, _, value = five.Program()
	want(t, "program", value.RatString(), "6")

	check := func(s SetCover) {
		x, _, value := s.Program()
		chosen, price := s.Greedy()
		k := 0
		for _, S := range s.Sets {
			k = max(k, len(S))
		}
		if !s.Covers(chosen) || !within(Weight(s.Cost, chosen), Harmonic(k), value) {
			t.Fatal("greedy")
		}
		for i, S := range s.Sets { // dual fitting: the prices in S are at most H(|S|)·c(S)
			sum := new(big.Rat)
			for _, e := range S {
				sum.Add(sum, price[e])
			}
			if sum.Cmp(new(big.Rat).Mul(Harmonic(len(S)), rat(s.Cost[i]))) > 0 {
				t.Fatal("prices")
			}
		}
		if r := s.Round(x); !s.Covers(r) || !within(Weight(s.Cost, r), rat(s.Often()), value) {
			t.Fatal("rounding")
		}
	}
	for a := range 8 { // all families of three subsets of {0, 1, 2} that cover it, with the costs 0 to 2
		for b := range 8 {
			for c := range 8 {
				if a|b|c != 7 {
					continue
				}
				for cost := range 27 {
					s := SetCover{N: 3, Cost: []int{cost % 3, cost / 3 % 3, cost / 9}}
					for _, mask := range []int{a, b, c} {
						var S []int
						for e := range 3 {
							if mask>>e&1 == 1 {
								S = append(S, e)
							}
						}
						s.Sets = append(s.Sets, S)
					}
					check(s)
				}
			}
		}
	}
	rng := rand.New(rand.NewPCG(10, 3))
	for range 60 {
		check(RandomSets(7, 6, rng))
	}
}

func TestSat(t *testing.T) {
	x, value := SatProgram(2, FourClauses())
	want(t, "four clauses", text(x)+" = "+value.RatString(), "1/2 1/2 = 4")
	want(t, "most", MostSatisfied(2, FourClauses()), 3)
	v, w := Decide(FourClauses(), Fair(2))
	want(t, "decide", fmt.Sprint(v, " ", w.RatString()), "[true true] 3")
	three := []Clause{{[]int{1}, 2}, {[]int{-1}, 1}, {[]int{1, 2}, 1}}
	_, value = SatProgram(2, three)
	want(t, "three clauses", fmt.Sprint(MostSatisfied(2, three), " ", Expected(three, Fair(2)).RatString(), " ", value.RatString()), "3 9/4 3")
	table := ""
	for k := 1; k <= 5; k++ {
		a, b := Coins(k)
		m := new(big.Rat).Add(a, b)
		table += fmt.Sprintln(k, a.FloatString(4), b.FloatString(4), m.Quo(m, rat(2)).FloatString(4))
	}
	want(t, "coins", table, "1 0.5000 1.0000 0.7500\n2 0.7500 0.7500 0.7500\n3 0.8750 0.7037 0.7894\n4 0.9375 0.6836 0.8105\n5 0.9688 0.6723 0.8205\n")

	rng := rand.New(rand.NewPCG(10, 4))
	for range 80 {
		const n = 5
		var clauses []Clause
		for range 9 {
			var c Clause
			for _, v := range rng.Perm(n)[:1+rng.IntN(3)] {
				c.Lits = append(c.Lits, (v+1)*(1-2*rng.IntN(2)))
			}
			c.Weight = rng.IntN(4)
			clauses = append(clauses, c)
		}
		x, value := SatProgram(n, clauses)
		_, a := Decide(clauses, Fair(n))
		_, b := Decide(clauses, x)
		best := a
		if b.Cmp(a) > 0 {
			best = b
		}
		if a.Cmp(Expected(clauses, Fair(n))) < 0 || b.Cmp(Expected(clauses, x)) < 0 ||
			best.Cmp(new(big.Rat).Mul(big.NewRat(3, 4), value)) < 0 || best.Cmp(rat(MostSatisfied(n, clauses))) > 0 {
			t.Fatal("ratio 3/4")
		}
	}
}

func TestPriceCover(t *testing.T) {
	g, w := Four()
	cover, y := PriceCover(g, w)
	want(t, "four", fmt.Sprint(cover, y, Weight(w, cover), Prune(g, cover), bestCover(g, w)), "[0 1 2] [3 1 1 0] 9 [0 2] 5")
	other := Graph{N: 4, Edges: []Edge{g.Edges[2], g.Edges[3], g.Edges[0], g.Edges[1]}}
	cover, y = PriceCover(other, w)
	want(t, "another order", fmt.Sprint(cover, y, Weight(w, cover), Prune(other, cover)), "[2 0 3] [2 3 0 0] 10 [2 0]")
	star := Graph{N: 4, Edges: []Edge{{U: 0, V: 1}, {U: 0, V: 2}, {U: 0, V: 3}}}
	cover, y = PriceCover(star, []int{5, 1, 1, 2})
	want(t, "star", fmt.Sprint(cover, y), "[1 2 3] [1 1 2]")
	check := func(g Graph, w []int) {
		cover, y := PriceCover(g, w)
		paid := make([]int, g.N)
		for i, e := range g.Edges {
			paid[e.U] += y[i]
			paid[e.V] += y[i]
		}
		for v := range paid {
			if paid[v] > w[v] {
				t.Fatal("the dual solution")
			}
		}
		pruned := Prune(g, cover)
		if !isCover(g, cover) || !isCover(g, pruned) || Weight(w, cover) > 2*total(y) {
			t.Fatal("the cover")
		}
	}
	for mask := range 64 { // all graphs on four vertices with weights 0 to 3
		g := Graph{N: 4}
		i := 0
		for u := range 4 {
			for v := range u {
				if mask>>i&1 == 1 {
					g.Edges = append(g.Edges, Edge{U: v, V: u})
				}
				i++
			}
		}
		for c := range 256 {
			check(g, []int{c & 3, c >> 2 & 3, c >> 4 & 3, c >> 6})
		}
	}
}

func describe(g Graph, r Growth) string {
	s := ""
	for _, e := range r.Events {
		a := g.Edges[e.Edge]
		s += e.Time.RatString() + ":" + string([]byte{matching.Names[a.U], matching.Names[a.V]}) + " "
	}
	s += "kept"
	for _, i := range r.Kept {
		a := g.Edges[i]
		s += " " + string([]byte{matching.Names[a.U], matching.Names[a.V]})
	}
	return s + " cost " + fmt.Sprint(CostOf(g, r.Kept)) + " dual " + r.Dual.RatString()
}

func moats(r Growth) string {
	s := ""
	for _, m := range r.Moats {
		if m.Time.Sign() > 0 {
			for _, v := range m.Set {
				s += string(matching.Names[v])
			}
			s += ":" + m.Time.RatString() + " "
		}
	}
	return s
}

func TestForestOnTheMap(t *testing.T) {
	g := matching.Roads()
	r, _ := SteinerForest(g, Pairs())
	want(t, "AG, CF", describe(g, r), "5/2:CF 7/2:AC 7/2:FG kept CF AC FG cost 17 dual 12")
	want(t, "moats", moats(r), "A:7/2 C:5/2 F:5/2 G:7/2 ")
	F, cost := bestForest(g, Pairs())
	want(t, "best", fmt.Sprint(F, cost), "[9 10 11] 17")
	r, _ = SteinerForest(g, [][2]int{{0, 6}})
	want(t, "AG", describe(g, r), "4:DG 5:AB 5:AH 6:AC 6:FG 15/2:CD kept DG AC CD cost 15 dual 15")
	want(t, "moats", moats(r), "A:5 G:4 DG:2 ABH:1 ABCH:3/2 DFG:3/2 ")
	want(t, "bought", CostOf(g, r.Bought), 31)
	r, _ = SteinerForest(g, [][2]int{{0, 1}, {6, 3}})
	want(t, "AB, GD", describe(g, r), "2:DG 5/2:AB kept DG AB cost 9 dual 9")
	r, _ = ShortestPath(g, 0, 6)
	want(t, "path", describe(g, r), "5:AB 5:AH 6:AC 9:BE 11:CD 11:CF 15:DG kept AC CD DG cost 15 dual 15")
	want(t, "moats", moats(r), "A:5 ABH:1 ABCH:3 ABCEH:2 ABCDEFH:4 ")
}

func TestForests(t *testing.T) {
	check := func(g Graph, pairs [][2]int) {
		r, err := SteinerForest(g, pairs)
		all := make([]int, len(g.Edges))
		for i := range all {
			all[i] = i
		}
		if (err == nil) != Joins(g, all, pairs) {
			t.Fatal("error")
		}
		if err != nil {
			return
		}
		ends := map[int]bool{}
		for _, p := range pairs {
			if p[0] != p[1] {
				ends[p[0]], ends[p[1]] = true, true
			}
		}
		load := make([]*big.Rat, len(g.Edges))
		for i, e := range g.Edges {
			load[i] = new(big.Rat)
			for _, m := range r.Moats {
				in := 0
				for _, v := range m.Set {
					if v == e.U || v == e.V {
						in++
					}
				}
				if in == 1 {
					load[i].Add(load[i], m.Time)
				}
			}
			if load[i].Cmp(rat(e.Cost)) > 0 {
				t.Fatal("the dual solution")
			}
		}
		k := int64(len(ends))
		if !Joins(g, r.Kept, pairs) || k > 0 && !within(CostOf(g, r.Kept), big.NewRat(2*k-2, k), r.Dual) {
			t.Fatal("the ratio")
		}
	}
	for code := range 1024 { // all graphs on four vertices with the costs 0 to 2, where 3 means no edge
		g := Graph{N: 4}
		i := 0
		for u := range 4 {
			for v := range u {
				if c := code >> (2 * i) & 3; i < 5 && c < 3 {
					g.Edges = append(g.Edges, Edge{U: v, V: u, Cost: c})
				}
				i++
			}
		}
		for _, pairs := range [][][2]int{{{0, 1}}, {{2, 3}}, {{0, 1}, {2, 3}}, {{0, 2}, {1, 3}}, {{0, 1}, {0, 2}, {0, 3}}, {{1, 1}}, nil} {
			check(g, pairs)
		}
	}
	rng := rand.New(rand.NewPCG(10, 6))
	for range 200 {
		g := randomGraph(12, 0.3, 9, rng)
		p := rng.Perm(12)
		check(g, [][2]int{{p[0], p[1]}, {p[2], p[3]}, {p[4], p[0]}})
		d, _ := matching.Distances(g)
		r, err := ShortestPath(g, 0, 1)
		if (err == nil) != (d[0][1] < matching.None) {
			t.Fatal("error")
		}
		if err == nil && (CostOf(g, r.Kept) != d[0][1] || r.Dual.Cmp(rat(d[0][1])) != 0) {
			t.Fatal("a shortest path")
		}
	}
	for k := 3; k <= 8; k++ { // the wheel is tight
		g, pairs := Wheel(k, 100)
		r, _ := SteinerForest(g, pairs)
		want(t, "wheel", fmt.Sprintln(CostOf(g, r.Kept), r.Dual.RatString()), fmt.Sprintln(200*(k-1), 100*k))
		if k <= 5 {
			_, cost := bestForest(g, pairs)
			want(t, "best", cost, min(101*k, 200*(k-1)))
		}
	}
	star := Graph{N: 7, Edges: []Edge{{U: 0, V: 1, Cost: 3}}}
	for v := 2; v < 7; v++ {
		star.Edges = append(star.Edges, Edge{U: 0, V: v, Cost: 1})
	}
	r, _ := SteinerForest(star, [][2]int{{0, 1}})
	want(t, "the last step", fmt.Sprint(CostOf(star, r.Bought), " ", CostOf(star, r.Kept), " ", r.Dual.RatString()), "8 3 3")
}

func TestStores(t *testing.T) {
	s := SixShops()
	want(t, "distances", s.Dist, "[[3 1 5 4 9 6] [5 7 5 2 11 4] [1 3 5 6 5 6]]")
	p := s.Locate()
	want(t, "alpha", text(p.Alpha), "4 4 5 4 5 4")
	want(t, "paid", text(p.Paid), "4 4 4")
	want(t, "plan", fmt.Sprint(p.Order, p.Witness, p.Open, p.At, p.Cost), "[0 1 2] [0 0 0 0 2 1] [0 1] [0 0 0 1 0 1] 30")
	open, cost := s.Best()
	want(t, "best", fmt.Sprint(open, cost), "[1 2] 26")
	at, cost := s.Nearest([]int{2, 1})
	want(t, "the other order", fmt.Sprint(at, cost), "[2 2 2 1 2 1] 26")
	check := func(s Stores) {
		if !s.Metric() {
			return
		}
		p := s.Locate()
		sum := new(big.Rat)
		for _, a := range p.Alpha {
			sum.Add(sum, a)
		}
		for i := range s.Open {
			paid := new(big.Rat)
			for j := range p.Alpha {
				paid.Add(paid, s.Beta(p.Alpha, i, j))
			}
			if paid.Cmp(rat(s.Open[i])) > 0 {
				t.Fatal("the dual solution")
			}
		}
		if !within(p.Cost, rat(3), sum) {
			t.Fatal("the ratio")
		}
	}
	for code := range 4096 { // two places, two clients, distances 0 to 3 and costs 0 to 3
		c := func(i int) int { return code >> (2 * i) & 3 }
		check(Stores{Open: []int{c(0), c(1)}, Dist: [][]int{{c(2), c(3)}, {c(4), c(5)}}})
	}
	rng := rand.New(rand.NewPCG(10, 7))
	for range 1000 {
		var places, clients [][2]int
		var open []int
		for range 5 {
			places, open = append(places, [2]int{rng.IntN(10), rng.IntN(10)}), append(open, rng.IntN(12))
		}
		for range 9 {
			clients = append(clients, [2]int{rng.IntN(10), rng.IntN(10)})
		}
		check(Streets(open, places, clients))
	}
}

func TestJobs(t *testing.T) {
	p := FourJobs()
	T, x := p.Limit()
	machine := p.Assign(x)
	want(t, "four jobs", fmt.Sprint(T, " ", text(x[0]), " ", text(x[1]), " ", machine, p.Makespan(machine), p.Best()), "9 1 1/4 1 1/4 0 3/4 0 3/4 [0 1 0 0] 12 12")
	want(t, "the other matching", p.Makespan([]int{0, 0, 0, 1}), 12)
	check := func(p Jobs) {
		T, x := p.Limit()
		positive := 0
		for i := range x {
			for j := range x[i] {
				if x[i][j].Sign() > 0 {
					positive++
				}
			}
		}
		if best := p.Best(); T > best || p.Makespan(p.Assign(x)) > 2*T || positive > len(p)+len(p[0]) {
			t.Fatal("jobs")
		}
	}
	for code := range 729 { // two machines, three jobs, times 0 to 2
		p := Jobs{make([]int, 3), make([]int, 3)}
		for i := range 6 {
			p[i/3][i%3] = code % 3
			code /= 3
		}
		check(p)
	}
	rng := rand.New(rand.NewPCG(10, 8))
	for range 60 {
		p := make(Jobs, 3)
		for i := range p {
			for range 6 {
				p[i] = append(p[i], rng.IntN(10))
			}
		}
		check(p)
	}
}

func TestTables(t *testing.T) {
	table := ""
	for _, n := range []int{8, 16, 32, 64} {
		r := MeasureForests(n, 20, 10)
		table += fmt.Sprintf("%d %d %.3f %.3f %.3f %.3f\n", r.N, r.K, 2-2/float64(r.K), r.All, r.Mean, r.Max)
	}
	want(t, "forests", table, "8 4 1.500 1.672 1.268 1.449\n16 8 1.750 2.167 1.566 1.680\n32 16 1.875 2.454 1.755 1.819\n64 32 1.938 2.814 1.858 1.895\n")
	table = ""
	for _, n := range []int{5, 10, 20} {
		table += fmt.Sprintf("%d %.3f\n", n, MeasureSets(n, 30, 10))
	}
	want(t, "sets", table, "5 [1.065 1.000 1.010 1.000]\n10 [1.100 1.029 1.048 1.008]\n20 [1.160 1.682 1.093 1.057]\n")
}
