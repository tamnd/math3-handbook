package ends

import (
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G17/cayley"
)

func check(t *testing.T, name string, got, want []int) {
	t.Helper()
	if !slices.Equal(got, want) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

// TestComponents has the table of Section 5.8, the numbers of fig:gend-components and the 4 * 3^n parts of F_2.
func TestComponents(t *testing.T) {
	count := map[string]func(small, last int) []int{
		"Z":       func(n, r int) []int { return Counts(0, []cayley.Int{1, -1}, cayley.AddInt, n, r) },
		"Z^2":     func(n, r int) []int { return Counts(cayley.Plane{}, cayley.PlaneGens, cayley.AddPlane, n, r) },
		"H":       func(n, r int) []int { return Counts(cayley.Heis{}, cayley.HeisGens, cayley.MulHeis, n, r) },
		"L":       func(n, r int) []int { return Counts(cayley.Lamp{}, cayley.LampGens, MulLamp, n, r) },
		"BS":      func(n, r int) []int { return Counts(cayley.BS{}, cayley.BSGens, cayley.MulBS, n, r) },
		"Z/2*Z/3": func(n, r int) []int { return Counts("", Gens23, MulFree23, n, r) },
		"F":       func(n, r int) []int { return Counts("", cayley.FreeGens, cayley.MulFree, n, r) },
	}
	check(t, "Z", count["Z"](3, 8), []int{2, 2, 2, 2, 2})
	check(t, "Z^2", count["Z^2"](3, 8), []int{16, 1, 1, 1, 1})
	check(t, "H", count["H"](3, 8), []int{82, 24, 1, 1, 1})
	check(t, "BS", count["BS"](3, 8), []int{36, 1, 1, 1, 1})
	check(t, "L", count["L"](3, 8), []int{22, 20, 13, 3, 1})
	check(t, "Z/2*Z/3", count["Z/2*Z/3"](3, 8), []int{6, 6, 6, 6, 6})
	check(t, "F", count["F"](3, 6), []int{108, 108, 108})
	parts := 4
	for n := range 4 {
		if n > 0 {
			parts *= 3
		}
		check(t, "F_2", count["F"](n, n+2), []int{parts, parts})
		t.Log("n =", n, "Z/2*Z/3:", count["Z/2*Z/3"](n, n+1), "L_2:", count["L"](n, n+5))
	}
}

func atoms[E comparable](one E, gens []E, mul func(g, s E) E, n int) (Graph, map[E]int, map[E]int) {
	length := cayley.Ball(one, gens, mul, n)
	var list []E
	for g := range length {
		list = append(list, g)
	}
	g, place := Induced(list, gens, mul)
	return g, place, length
}

// TestNarrow has ex:gend-narrow: the least numbers of edges, by flows.
func TestNarrow(t *testing.T) {
	twoSteps, side := Least(0, []cayley.Int{1, -1, 2, -2}, cayley.AddInt, 2, 5)
	ladder, _ := Least(Ladder{}, LadderGens, AddLadder, 2, 5)
	free23, _ := Least("", Gens23, MulFree23, 1, 5)
	extra, _ := Least("", Gens23Extra, MulFree23, 1, 4)
	free, _ := Least("", cayley.FreeGens, cayley.MulFree, 0, 4)
	check(t, "narrow", []int{twoSteps, ladder, free23, extra, free}, []int{3, 2, 1, 3, 1})
	t.Log("one side for Z with 1 and 2:", side)
	// ex:gend-narrow: all narrow cuts through an edge. The list has one cut of each pair A, A*.
	g, place, _ := atoms(0, []cayley.Int{1, -1, 2, -2}, cayley.AddInt, 10)
	check(t, "through 0-1 and 0-2", []int{
		len(g.Cuts(Edge{place[0], place[1]}, 3)), len(g.Cuts(Edge{place[0], place[2]}, 3)),
	}, []int{1, 2})
	h, at, _ := atoms(Ladder{}, LadderGens, AddLadder, 10)
	check(t, "ladder", []int{
		len(h.Cuts(Edge{at[Ladder{0, 0}], at[Ladder{1, 0}]}, 2)), len(h.Cuts(Edge{at[Ladder{0, 0}], at[Ladder{0, 1}]}, 2)),
	}, []int{1, 0})
}

// TestExtra has exr:gend-extra-generator.
func TestExtra(t *testing.T) {
	g, place, length := atoms("", Gens23Extra, MulFree23, 9)
	one := place[""]
	want := map[string][5]int{"c": {0, 0, 0, 1, 0}, "u": {0, 0, 0, 0, 2}, "U": {0, 0, 0, 0, 2}, "cu": {0, 0, 0, 1, 2}, "Uc": {0, 0, 0, 1, 2}}
	for s, row := range want {
		for k := 1; k <= 4; k++ {
			cuts := g.Cuts(Edge{one, place[s]}, k)
			if len(cuts) != row[k] {
				t.Errorf("edge %s, k = %d: %d cuts", s, k, len(cuts))
			}
			for _, a := range cuts {
				var edges [][2]string
				far := [2]int{}
				for h, i := range place {
					for _, x := range Gens23Extra {
						if j, ok := place[MulFree23(h, x)]; ok && a[i] && !a[j] {
							edges = append(edges, [2]string{h, MulFree23(h, x)})
						}
					}
					if length[h] == 9 && a[i] {
						far[0]++
					} else if length[h] == 9 {
						far[1]++
					}
				}
				if far[0] == 0 || far[1] == 0 {
					t.Error("one side does not reach the sphere")
				}
				t.Log("edge", s, "k =", k, edges)
			}
		}
	}
	// All cuts with 3 edges through the 5 edges at 1 are nested.
	var all [][]bool
	for s := range want {
		all = append(all, g.Cuts(Edge{one, place[s]}, 3)...)
	}
	for _, a := range all {
		for _, b := range all {
			if Cross(a, b) {
				t.Error("two narrow cuts cross")
			}
		}
	}
}

// TestCrossing has ex:gend-crossing: the line with a square in place of each edge.
func TestCrossing(t *testing.T) {
	const n = 9
	var edges []Edge // v_i = 3i, a_i = 3i+1, b_i = 3i+2
	for i := range n {
		edges = append(edges, Edge{3 * i, 3*i + 1}, Edge{3 * i, 3*i + 2}, Edge{3*i + 1, 3*i + 3}, Edge{3*i + 2, 3*i + 3})
	}
	g := NewGraph(3*n+1, edges)
	var narrow [][]bool
	for _, e := range edges {
		for _, a := range g.Cuts(e, 2) {
			if a[0] == a[3*n] { // a single vertex a_i or b_i
				continue
			}
			for v := range a {
				a[v] = a[v] != a[3*n] // the side of the first vertex
			}
			if !contains(narrow, a) {
				narrow = append(narrow, a)
			}
		}
	}
	crossings := map[int]int{}
	for _, a := range narrow {
		m := 0
		for _, b := range narrow {
			if Cross(a, b) {
				m += 2 // b and its complement
			}
		}
		crossings[m]++
	}
	if len(narrow) != 4*n || crossings[0] != 2*n || crossings[2] != 2*n {
		t.Error("squares:", len(narrow), crossings)
	}
}

func side(n int, r *rand.Rand) []bool {
	a := make([]bool, n)
	for v := range a {
		a[v] = r.IntN(2) == 1
	}
	return a
}

// TestCorners checks lem:gend-corners on 500 random pairs of sets, and the exact difference.
func TestCorners(t *testing.T) {
	r := rand.New(rand.NewPCG(17, 5))
	strict := 0
	for range 500 {
		n := 2 + r.IntN(20)
		var edges []Edge
		for range 3 * n {
			edges = append(edges, Edge{r.IntN(n), r.IntN(n)})
		}
		g := NewGraph(n, edges)
		a, b := side(n, r), side(n, r)
		meet, join := make([]bool, n), make([]bool, n)
		diagonal := 0
		for v := range a {
			meet[v], join[v] = a[v] && b[v], a[v] || b[v]
			for _, w := range g.Adj[v] {
				if a[v] && !b[v] && !a[w] && b[w] {
					diagonal++
				}
			}
		}
		left := len(g.Boundary(meet)) + len(g.Boundary(join))
		right := len(g.Boundary(a)) + len(g.Boundary(b))
		if left+2*diagonal != right {
			t.Fatalf("corners: %d + 2 * %d != %d", left, diagonal, right)
		}
		if diagonal > 0 {
			strict++
		}
	}
	t.Log("strict in", strict, "of 500 cases")
}
