package tutte

import (
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/matroid"
	"github.com/tamnd/math3-handbook/examples/D13/minors"
)

// diamond is the graph G of Section 11.1: a = 12, b = 13, c = 23, d = 24, e = 34, with the vertices 1, ..., 4 as
// 0, ..., 3.
var diamond = [][2]int{{0, 1}, {0, 2}, {1, 2}, {1, 3}, {2, 3}}

func tOf(nv int, edges [][2]int) string { return BySubsets(matroid.Graphic(nv, edges)).String() }

// The numbers of Sections 11.1 to 11.3: the trees and colorings of G, the four leaves of the tree of small graphs, the
// table of rank and size for G, and the table for K_4.
func TestTextRecursion(t *testing.T) {
	tg := BySubsets(matroid.Graphic(4, diamond))
	if tg.String() != "x^3 + 2x^2 + x + 2xy + y + y^2" || tg.Eval(1, 1) != 8 {
		t.Fatal("T(G):", tg)
	}
	for k := 0; k <= 6; k++ {
		want := int64(k * (k - 1) * (k - 2) * (k - 2))
		if Colorings(4, diamond, k) != want {
			t.Fatalf("P(G, %d)", k)
		}
	}
	leaves := []struct {
		nv    int
		edges [][2]int
		tau   int64
		t     string
	}{
		{4, [][2]int{{0, 2}, {1, 3}, {2, 3}}, 1, "x^3"},
		{3, [][2]int{{0, 1}, {0, 2}, {1, 2}}, 3, "x^2 + x + y"},
		{3, [][2]int{{0, 1}, {1, 2}, {1, 2}}, 2, "x^2 + xy"},
		{2, [][2]int{{0, 0}, {0, 1}, {0, 1}}, 2, "xy + y^2"},
	}
	for _, l := range leaves {
		p := BySubsets(matroid.Graphic(l.nv, l.edges))
		if p.String() != l.t || p.Eval(1, 1) != l.tau {
			t.Fatal("leaf", l.edges, p)
		}
	}
	n := RankCounts(matroid.Graphic(4, diamond))
	want := map[[2]int]int64{{3, 0}: 1, {2, 0}: 5, {1, 0}: 10, {1, 1}: 2, {0, 0}: 8, {0, 1}: 5, {0, 2}: 1}
	for i := range n {
		for j := range n[i] {
			if n[i][j] != want[[2]int{i, j}] {
				t.Fatalf("rank count %d %d: %d", i, j, n[i][j])
			}
		}
	}
	rows := []struct {
		nv    int
		edges [][2]int
		t     string
	}{
		{3, [][2]int{{0, 1}, {0, 1}, {1, 2}, {0, 2}}, "x^2 + x + xy + y + y^2"},
		{3, [][2]int{{0, 1}, {0, 2}, {0, 1}, {0, 2}, {1, 2}}, "x^2 + x + 2xy + y + 2y^2 + y^3"},
		{4, diamond, "x^3 + 2x^2 + x + 2xy + y + y^2"},
		{4, minors.Complete(4), "x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3"},
	}
	for _, r := range rows {
		if got := tOf(r.nv, r.edges); got != r.t {
			t.Fatal("table row", r.edges, got)
		}
	}
}

// The reliability of K_4 in Section 11.5 and the flow polynomial of K_4 in Section 11.7.
func TestTextValues(t *testing.T) {
	k4 := minors.Complete(4)
	want := []int64{0, 0, 0, 16, -33, 24, -6}
	got := Reliability(4, k4)
	for i := range want {
		if got[i] != want[i] {
			t.Fatal("Rel(K_4):", got)
		}
	}
	// p^3 (6q^3 + 6q^2 + 3q + 1) with q = 1 - p, expanded.
	var alt [7]int64
	for i, c := range []int64{1, 3, 6, 6} { // c q^i
		for j := 0; j <= i; j++ {
			alt[3+j] += c * binom(i, j) * int64(1-2*(j%2))
		}
	}
	for i := range want {
		if alt[i] != want[i] {
			t.Fatal("Rel(K_4) in q:", alt)
		}
	}
	for k := 2; k <= 6; k++ {
		if Flows(4, k4, []int{k}) != int64((k-1)*(k-2)*(k-3)) {
			t.Fatalf("F(K_4, %d)", k)
		}
	}
}

// The Compute exercise: the 21 connected simple graphs with five vertices fall into classes with distinct T, except
// for three groups.
func TestTextCompute(t *testing.T) {
	all := minors.Complete(5)
	perms := permutations(5)
	seen := map[Set]bool{}
	groups := map[string]int{}
	classes := 0
	for s := Set(0); s <= Full(10); s++ {
		var edges [][2]int
		for i, e := range all {
			if s&(1<<uint(i)) != 0 {
				edges = append(edges, e)
			}
		}
		if Components(5, edges, Full(len(edges))) != 1 {
			continue
		}
		canon := s
		for _, p := range perms {
			var c Set
			for _, e := range edges {
				u, v := p[e[0]], p[e[1]]
				if u > v {
					u, v = v, u
				}
				for i, f := range all {
					if f == [2]int{u, v} {
						c |= 1 << uint(i)
					}
				}
			}
			canon = min(canon, c)
		}
		if seen[canon] {
			continue
		}
		seen[canon] = true
		classes++
		groups[tOf(5, edges)]++
	}
	if classes != 21 {
		t.Fatal("classes:", classes)
	}
	var shared []string
	for p, c := range groups {
		if c > 1 {
			shared = append(shared, p)
			t.Logf("%d graphs: %s", c, p)
		}
	}
	sort.Strings(shared)
	if len(shared) != 3 || groups["x^4"] != 3 || groups["x^4 + x^3 + x^2y"] != 3 ||
		groups["x^4 + 2x^3 + x^2 + 2x^2y + xy + xy^2"] != 2 {
		t.Fatal("groups:", shared)
	}
}

func permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range permutations(n - 1) {
		for i := 0; i <= len(p); i++ {
			q := append(append(append([]int{}, p[:i]...), n-1), p[i:]...)
			out = append(out, q)
		}
	}
	return out
}
