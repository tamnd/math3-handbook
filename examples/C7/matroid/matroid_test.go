package matroid

import (
	"fmt"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C7/bruteforce"
)

func same(t *testing.T, what string, got, want any) {
	t.Helper()
	if fmt.Sprint(got) != fmt.Sprint(want) {
		t.Errorf("%s: got %v, want %v", what, got, want)
	}
}

// word writes a set of elements with letters: 0 is a, 1 is b.
func word(S []int) string {
	s := ""
	for _, e := range S {
		s += string(rune('a' + e))
	}
	return s
}

func words(sets [][]int) (list []string) {
	for _, S := range sets {
		list = append(list, word(S))
	}
	return list
}

// largest finds the size of a largest set with the property by a complete search.
func largest(n int, good func(S []int) bool) (size int) {
	for S := range bruteforce.Subsets(n, good) {
		size = max(size, len(S))
	}
	return size
}

func both(m1, m2 Matroid) func(S []int) bool {
	return func(S []int) bool { return m1.Independent(S) && m2.Independent(S) }
}

func TestOpening(t *testing.T) {
	g, color := Opening()
	c := Colors(color)
	start := Greedy(g, c, All(9))
	same(t, "greedy", word(start), "abcd")
	I, S, rounds := IntersectFrom(g, c, start)
	same(t, "path", word(rounds[0].Path), "gdfaebh")
	same(t, "tree", word(I), "cefgh")
	same(t, "S", len(I), Rank(g, S)+Rank(c, Without(9, S)))
	var trees []string
	for S := range bruteforce.Subsets(9, both(g, c)) {
		if len(S) == 5 {
			trees = append(trees, word(S))
		}
	}
	same(t, "all trees", trees, "[cefgh cefhi]")
	first, second, starts, ends := ExchangeGraph(g, c, start)
	name := func(arcs []Arc) (s []string) {
		for _, a := range arcs {
			s = append(s, word([]int{a.From, a.To}))
		}
		return s
	}
	same(t, "arcs y -> x", name(first), "[ae af ag ai bg bh bi ce cf cg ch ci df dg di]")
	same(t, "arcs x -> y", name(second), "[fa ha eb hb hc gd hd id]")
	same(t, "starts and ends", word(starts)+" "+word(ends), "gi h")

	g, color = Repainted()
	c = Colors(color)
	I, S, rounds = Intersect(g, c)
	same(t, "size after repainting", len(I), 4)
	same(t, "S", word(S), "abceh")
	same(t, "ranks", []int{Rank(g, S), Rank(c, Without(9, S)), g.Components(S)}, "[3 1 3]")
	same(t, "largest", largest(9, both(g, c)), 4)
	var added []string
	for _, r := range rounds {
		added = append(added, word(r.Path))
	}
	same(t, "rounds", added, "[a b c d ]")
	same(t, "reached", word(rounds[4].Reached), "dfgi")
}

func TestShortcut(t *testing.T) {
	g, color := Shortcut()
	c := Colors(color)
	first, second, starts, ends := ExchangeGraph(g, c, []int{1, 3})
	same(t, "arcs y -> x", first, "[{1 0} {1 2} {1 4} {3 0} {3 2} {3 4}]")
	same(t, "arcs x -> y", second, "[{0 1} {4 1} {2 3} {4 3}]")
	same(t, "starts", starts, "[0]")
	same(t, "ends", ends, "[4]")
	same(t, "long path", both(g, c)([]int{0, 2, 4}), false)
	same(t, "short path", both(g, c)([]int{0, 3, 4}), true)
	for _, a := range []Arc{{0, 1}, {1, 2}, {2, 3}, {3, 4}} {
		same(t, "arc", slices.Contains(append(slices.Clone(first), second...), a), true)
	}
	same(t, "shortcut", slices.Contains(first, Arc{1, 4}), true)
}

func TestSmall(t *testing.T) {
	g := graph(3, [2]int{1, 2}, [2]int{1, 2}, [2]int{2, 3}, [2]int{1, 3})
	for S := range bruteforce.Subsets(4, func([]int) bool { return true }) {
		want := min(len(S), 2)
		if word(S) == "ab" {
			want = 1
		}
		same(t, "rank of "+word(S), Rank(g, S), want)
	}
	same(t, "circuits", words(Circuits(g)), "[ab acd bcd]")
	ring := graph(5, [2]int{1, 2}, [2]int{2, 3}, [2]int{3, 4}, [2]int{4, 5}, [2]int{5, 1})
	for _, C := range Circuits(Dual{ring}) {
		same(t, "circuit of the dual of a cycle", len(C), 2)
	}
	same(t, "their number", len(Circuits(Dual{ring})), 10)
	// The edge number e of K_4 has the opposite edge number 5-e: 12, 13, 23, 14, 24, 34.
	k4 := Complete(4)
	same(t, "bases", len(Bases(k4)), 16)
	for S := range bruteforce.Subsets(6, func([]int) bool { return true }) {
		var opposite []int
		for _, e := range S {
			opposite = append(opposite, 5-e)
		}
		same(t, "K4", Dual{k4}.Independent(S), k4.Independent(opposite))
	}
	// not a matroid: the sets of vertices of a path 1-2-3 without two adjacent vertices
	path := Family{3, func(S []int) bool { return !slices.Contains(S, 1) || len(S) < 2 }}
	same(t, "path", CheckAxioms(path), false)
	same(t, "graph", CheckAxioms(g), true)
}

func TestAxiomsAndRanks(t *testing.T) {
	rng := rand.New(rand.NewPCG(8, 1))
	for range 40 {
		g, color := Random(5, 7, rng)
		for _, m := range []Matroid{g, Colors(color), Dual{g}, Dual{Colors(color)}} {
			same(t, "axioms", CheckAxioms(m), true)
			d := Dual{m}
			for S := range bruteforce.Subsets(7, func([]int) bool { return true }) {
				rest := Without(7, S)
				same(t, "dual rank", Rank(d, S), len(S)+Rank(m, rest)-Rank(m, All(7)))
				T := All(1 + rng.IntN(7))
				var meet, join []int
				for e := range 7 {
					in, on := slices.Contains(S, e), slices.Contains(T, e)
					if in && on {
						meet = append(meet, e)
					}
					if in || on {
						join = append(join, e)
					}
				}
				if Rank(m, meet)+Rank(m, join) > Rank(m, S)+Rank(m, T) {
					t.Error("not submodular")
				}
			}
		}
	}
}

func TestIntersection(t *testing.T) {
	rng := rand.New(rand.NewPCG(8, 2))
	for range 300 {
		n := 4 + rng.IntN(3)
		m := min(n*(n-1)/2, 5+rng.IntN(6))
		g, color := Random(n, m, rng)
		h, _ := Random(n, m, rng)
		for _, pair := range [][2]Matroid{{g, Colors(color)}, {g, h}, {Dual{g}, h}} {
			I, S, _ := Intersect(pair[0], pair[1])
			same(t, "independent", both(pair[0], pair[1])(I), true)
			same(t, "certificate", Rank(pair[0], S)+Rank(pair[1], Without(m, S)), len(I))
			same(t, "complete search", largest(m, both(pair[0], pair[1])), len(I))
			order := rng.Perm(m)
			if 2*len(Greedy(pair[0], pair[1], order)) < len(I) {
				t.Error("greedy is below one half")
			}
		}
	}
}

func TestUnion(t *testing.T) {
	trees, _ := Trees(Complete(4), 2)
	same(t, "trees of K4", trees, "[[0 3 5] [1 2 4]]")
	same(t, "K4 has two trees", len(trees), 2)
	none, classes := Trees(Complete(4), 3)
	same(t, "K4 has no three trees", len(none), 0)
	same(t, "classes", classes, "[[0] [1] [2] [3]]")
	p := Petersen()
	none, classes = Trees(p, 2)
	same(t, "Petersen has no two trees", len(none), 0)
	same(t, "Petersen, edges and classes", []int{Between(p, classes), len(classes)}, "[15 10]")
	forests := Forests(p)
	same(t, "Petersen has two forests", len(forests), 2)
	same(t, "forests of Petersen", []int{len(forests[0]), len(forests[1])}, "[9 6]")
	same(t, "K7", len(Forests(Complete(7))), 4)
	for n := 2; n < 8; n++ {
		same(t, "complete graph", len(Forests(Complete(n))), (n+1)/2)
	}
	rng := rand.New(rand.NewPCG(8, 3))
	for range 60 {
		n := 4 + rng.IntN(3)
		g, _ := Random(n, min(n*(n-1)/2, 5+rng.IntN(6)), rng)
		best, _ := Densest(g)
		same(t, "arboricity", len(Forests(g)), best)
		for k := 1; k < 4; k++ {
			trees, classes := Trees(g, k)
			if trees == nil && Between(g, classes) >= k*(len(classes)-1) {
				t.Error("the partition proves nothing")
			}
		}
		h, color := Random(n, len(g.Edges), rng)
		m := []Matroid{h, Colors(color)}
		union := Family{len(g.Edges), func(S []int) bool { // S is a union of two independent sets
			for A := range bruteforce.Subsets(len(S), func([]int) bool { return true }) {
				var P, Q []int
				for i, e := range S {
					if slices.Contains(A, i) {
						P = append(P, e)
					} else {
						Q = append(Q, e)
					}
				}
				if m[0].Independent(P) && m[1].Independent(Q) {
					return true
				}
			}
			return false
		}}
		if len(g.Edges) <= 6 {
			same(t, "the union is a matroid", CheckAxioms(union), true)
		}
		I, T := Union(m)
		size := len(I[0]) + len(I[1])
		same(t, "rank of the union", len(g.Edges)-len(T)+Rank(m[0], T)+Rank(m[1], T), size)
		same(t, "largest union", largest(len(g.Edges), union.Independent), size)
	}
}

// checkSplit tests a split by a complete search.
func checkSplit(t *testing.T, m1, m2 Matroid, w []int, s Split) {
	t.Helper()
	for e := range w {
		same(t, "sum of the weights", s.W1[e]+s.W2[e], w[e])
	}
	for i, m := range []Matroid{m1, m2} {
		v := [][]int{s.W1, s.W2}[i]
		for S := range bruteforce.Subsets(len(w), m.Independent) {
			if len(S) == len(s.I) && Weight(v, S) > Weight(v, s.I) {
				t.Errorf("%v is heavier than %v for %v", S, s.I, v)
				return
			}
		}
	}
}

func TestWeights(t *testing.T) {
	g, color, w := Five()
	c := Colors(color)
	w1, w2 := []int{1, 1, 1, 0, 0}, []int{0, 5, 1, 1, 2}
	checkSplit(t, g, c, w, Split{[]int{0, 1, 3}, w1, w2})
	heavy := func(good func(S []int) bool) (best int, sets []string) {
		for S := range bruteforce.Subsets(5, good) {
			if v := Weight(w, S); len(S) == 3 && v > best {
				best, sets = v, []string{word(S)}
			} else if len(S) == 3 && v == best {
				sets = append(sets, word(S))
			}
		}
		return best, sets
	}
	for _, x := range []struct {
		good func(S []int) bool
		want string
	}{{g.Independent, "10 [bce]"}, {c.Independent, "9 [abc]"}, {both(g, c), "8 [abd]"}} {
		best, sets := heavy(x.good)
		same(t, "heaviest base", fmt.Sprint(best, " ", sets), x.want)
	}
	var sizes []string
	for _, s := range Heaviest(g, c, w) {
		sizes = append(sizes, fmt.Sprint(word(s.I), Weight(w, s.I)))
	}
	same(t, "heaviest sets by size", fmt.Sprintf("%q", sizes), `["0" "b6" "bc8" "abd8"]`)
	rng := rand.New(rand.NewPCG(8, 4))
	for range 150 {
		n := 4 + rng.IntN(3)
		m := min(n*(n-1)/2, 5+rng.IntN(5))
		g, color := Random(n, m, rng)
		h, _ := Random(n, m, rng)
		w := make([]int, m)
		for e := range w {
			w[e] = rng.IntN(15) - 5
		}
		for _, m2 := range []Matroid{Colors(color), h} {
			all := Heaviest(g, m2, w)
			same(t, "sizes", len(all)-1, largest(m, both(g, m2)))
			for k, s := range all {
				same(t, "size", len(s.I), k)
				same(t, "common", both(g, m2)(s.I), true)
				checkSplit(t, g, m2, w, s)
			}
		}
	}
}

func TestTables(t *testing.T) {
	for _, want := range []Cost{
		{10, 20, 20, 165, 185, 5, 6145, 68680},
		{20, 40, 20, 344, 364, 9, 33022, 531840},
		{40, 80, 20, 699, 719, 7, 195091, 4142240},
		{20, 80, 20, 373, 393, 5, 55625, 1236640},
		{20, 160, 20, 380, 400, 3, 90610, 2560000},
	} {
		same(t, "cost", Measure(want.N, want.M, want.Graphs, 5), want)
	}
	for _, want := range []Trial{{15, 104, 92, 18}, {20, 359, 343, 74}, {25, 554, 552, 178}, {30, 766, 766, 250}, {40, 918, 918, 447}} {
		same(t, "random graphs", Try(10, want.M, 1000, 6), want)
	}
}
