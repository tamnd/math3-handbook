package minors

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/flats"
	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// The numbers of classes of matroids with n = 0, ..., 6 elements, and of those representable over the fields with
// 2, 3 and 5 elements (the table of sec:mdm-frontier).
func TestCounts(t *testing.T) {
	want := map[int][]int{
		0: {1, 2, 4, 8, 17, 38, 98},
		2: {1, 2, 4, 8, 16, 32, 68},
		3: {1, 2, 4, 8, 17, 36, 85},
		5: {1, 2, 4, 8, 17, 38, 98},
	}
	got := map[int][]int{}
	for n := range 7 {
		cl := flats.Classes(n)
		got[0] = append(got[0], len(cl))
		for _, p := range []int{2, 3, 5} {
			k := 0
			for _, m := range cl {
				if Represent(m, p) != nil {
					k++
				}
			}
			got[p] = append(got[p], k)
		}
	}
	for p, w := range want {
		if !slices.Equal(got[p], w) {
			t.Errorf("p = %d: got %v, want %v", p, got[p], w)
		}
	}
}

// prop:mdm-line: U_{2,k} is representable over F_p exactly when k <= p + 1.
func TestLine(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		for k := 2; k <= p+2; k++ {
			if (Represent(matroid.Uniform(2, k), p) != nil) != (k <= p+1) {
				t.Errorf("U_{2,%d} over F_%d", k, p)
			}
		}
	}
}

// prop:mdm-fano: F_7 over F_2 only, F_7^- over F_3, F_5 and F_7 but not F_2. The 3 by 3 determinants of 0-1
// matrices are -2, ..., 2, and the matrix of the columns 4, 5, 6 has the determinant -2.
func TestFano(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		if (Represent(fano(), p) != nil) != (p == 2) || (Represent(nonFano(), p) != nil) != (p != 2) {
			t.Errorf("Fano and non-Fano over F_%d", p)
		}
	}
	var dets []int
	for mask := range 1 << 9 {
		a := func(i, j int) int { return mask >> uint(3*i+j) & 1 }
		d := a(0, 0)*(a(1, 1)*a(2, 2)-a(1, 2)*a(2, 1)) - a(0, 1)*(a(1, 0)*a(2, 2)-a(1, 2)*a(2, 0)) +
			a(0, 2)*(a(1, 0)*a(2, 1)-a(1, 1)*a(2, 0))
		dets = append(dets, d)
	}
	slices.Sort(dets)
	if !slices.Equal(slices.Compact(dets), []int{-2, -1, 0, 1, 2}) {
		t.Errorf("determinants %v", slices.Compact(dets))
	}
	// det of the columns (1,1,0), (1,0,1), (0,1,1): 1(0 - 1) - 1(1 - 0) + 0 = -2.
	c4, c5, c6 := fanoCols[3], fanoCols[4], fanoCols[5]
	if d := c4[0]*(c5[1]*c6[2]-c5[2]*c6[1]) - c5[0]*(c4[1]*c6[2]-c4[2]*c6[1]) + c6[0]*(c4[1]*c5[2]-c4[2]*c5[1]); d != -2 {
		t.Errorf("det(4, 5, 6) = %d", d)
	}
}

// thm:mdm-vamos: of the 24 ways to put the pairs aa', bb', cc', dd' as A, B, C, D, Ingleton's inequality fails in
// exactly the four with {C, D} = {cc', dd'}, with 16 > 15. Among the 16^4 quadruples of unions of pairs these four
// are the only failures. The search also finds no matrix over F_2 or F_3.
func TestVamos(t *testing.T) {
	v := matroid.Vamos()
	pairs := []Set{3, 3 << 2, 3 << 4, 3 << 6}
	union := func(x int) Set {
		var s Set
		for q := range 4 {
			if x>>uint(q)&1 == 1 {
				s |= pairs[q]
			}
		}
		return s
	}
	var bad [][4]int
	for a := range 16 {
		for b := range 16 {
			for c := range 16 {
				for d := range 16 {
					l, r := Ingleton(v, union(a), union(b), union(c), union(d))
					if l > r {
						bad = append(bad, [4]int{a, b, c, d})
						if l != 16 || r != 15 {
							t.Errorf("sides %d and %d", l, r)
						}
					}
				}
			}
		}
	}
	if !slices.Equal(bad, [][4]int{{1, 2, 4, 8}, {1, 2, 8, 4}, {2, 1, 4, 8}, {2, 1, 8, 4}}) {
		t.Errorf("failures %v", bad)
	}
	if Represent(v, 2) != nil || Represent(v, 3) != nil {
		t.Error("a matrix for the Vámos matroid")
	}
}

// The worked examples of sec:mdm-dual, sec:mdm-minors and sec:mdm-representations.
func TestExamples(t *testing.T) {
	g := matroid.Graphic(4, [][2]int{{0, 1}, {0, 2}, {1, 2}, {1, 3}, {2, 3}})
	if len(g.Bases()) != 8 || flats.Of(g).N != 13 || len(g.Circuits()) != 3 || len(Dual(g).Circuits()) != 6 {
		t.Error("the graph with five edges")
	}
	k4 := matroid.Graphic(4, Complete(4))
	del, con := Delete(k4, 1), Contract(k4, 1)
	if len(Dual(k4).Circuits()) != 7 || Iso(k4, Dual(k4)) == nil {
		t.Error("K_4")
	}
	if del.Rank() != 3 || len(del.Circuits()) != 3 || len(del.Bases()) != 8 {
		t.Error("K_4 minus an edge")
	}
	if con.Rank() != 2 || len(con.Circuits()) != 6 || len(con.Bases()) != 8 || flats.Of(con).N != 5 {
		t.Error("K_4 with an edge contracted")
	}
	if !Equal(Dual(matroid.Uniform(2, 5)), matroid.Uniform(3, 5)) {
		t.Error("dual of U_{2,5}")
	}
	for k := 0; k <= 5; k++ {
		if !Equal(Dual(matroid.Uniform(k, 5)), matroid.Uniform(5-k, 5)) {
			t.Error("dual of a uniform matroid")
		}
	}
	// (I | D) over F_3 and its dual matrix (-D^T | I).
	a := [][]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 0}, {1, 2, 1}}
	as := [][]int{{2, 2}, {2, 1}, {0, 2}, {1, 0}, {0, 1}}
	ma := flats.Vectors(3, a)
	if !Equal(Dual(ma), flats.Vectors(3, as)) || len(ma.Bases()) != 9 || ma.Indep[0b01011] {
		t.Error("the matrix over F_3")
	}
	// The 2-row matrix over F_2 of the exercise and its dual matrix.
	b := [][]int{{1, 0}, {0, 1}, {1, 1}, {1, 0}}
	bs := [][]int{{1, 1}, {1, 0}, {1, 0}, {0, 1}}
	if !Equal(Dual(flats.Vectors(2, b)), flats.Vectors(2, bs)) {
		t.Error("the matrix over F_2")
	}
	// U_{2,4} over F_3: the matrices [[1, 0, 1, 1], [0, 1, x, y]] with x, y nonzero that work.
	var xy [][2]int
	for x := 1; x <= 2; x++ {
		for y := 1; y <= 2; y++ {
			if Equal(flats.Vectors(3, [][]int{{1, 0}, {0, 1}, {1, x}, {1, y}}), matroid.Uniform(2, 4)) {
				xy = append(xy, [2]int{x, y})
			}
		}
	}
	if !slices.Equal(xy, [][2]int{{1, 2}, {2, 1}}) {
		t.Errorf("U_{2,4} over F_3: %v", xy)
	}
	// Ingleton's inequality is an equality for the four edges of the cycle C_4: 10 = 10.
	c4 := matroid.Graphic(4, [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}})
	if l, r := Ingleton(c4, 1, 2, 4, 8); l != 10 || r != 10 {
		t.Error("C_4")
	}
}

// Used with prop:mdm-line: a matroid of rank 2 is representable over F_3 exactly when it has at most four flats of rank 1.
func TestRankTwo(t *testing.T) {
	for _, m := range classes(6) {
		if m.Rank() != 2 {
			continue
		}
		points := 0
		for _, f := range flats.Of(m).Sets {
			if m.Rk[f] == 1 {
				points++
			}
		}
		if (Represent(m, 3) != nil) != (points <= 4) {
			t.Errorf("rank 2 with %d points", points)
		}
	}
}

// sec:mdm-frontier: U_{2,4}, F_7 and F_7^* are not representable over some field with at most seven elements, while
// each single-element deletion and contraction of them is representable over the fields with 2, 3, 5 and 7
// elements. With n <= 6 elements, each class that is representable over F_2 is also representable over F_3.
func TestRegular(t *testing.T) {
	both := func(m *matroid.Matroid) bool {
		for _, p := range []int{2, 3, 5, 7} {
			if Represent(m, p) == nil {
				return false
			}
		}
		return true
	}
	for _, m := range []*matroid.Matroid{matroid.Uniform(2, 4), fano(), Dual(fano())} {
		if both(m) {
			t.Error("an excluded minor is representable over all four fields")
		}
		for e := range m.N {
			x := Set(1) << uint(e)
			if !both(Delete(m, x)) || !both(Contract(m, x)) {
				t.Error("a minor is not representable")
			}
		}
	}
	var got []int
	for n := range 7 {
		k := 0
		for _, m := range flats.Classes(n) {
			if Represent(m, 2) != nil && Represent(m, 3) != nil {
				k++
			}
		}
		got = append(got, k)
	}
	if !slices.Equal(got, []int{1, 2, 4, 8, 16, 32, 68}) {
		t.Errorf("classes over F_2 and F_3: %v", got)
	}
}

// The table of sec:mdm-frontier: on at most 6 elements, a matroid is representable over F3 exactly when it has no
// minor isomorphic to U_{2,5} or U_{3,5}; U_{2,5}, U_{3,5}, F7 and F7* are not ternary, but each of their single-element
// deletions and contractions is.
func TestTernary(t *testing.T) {
	u25, u35 := matroid.Uniform(2, 5), matroid.Uniform(3, 5)
	for n := range 7 {
		for _, m := range flats.Classes(n) {
			_, _, a := FindMinor(m, u25)
			_, _, b := FindMinor(m, u35)
			if (Represent(m, 3) != nil) == (a || b) {
				t.Fatalf("ternary test fails for %v", m.Indep)
			}
		}
	}
	for _, m := range []*matroid.Matroid{u25, u35, fano(), Dual(fano())} {
		if Represent(m, 3) != nil {
			t.Error("an excluded minor is ternary")
		}
		for e := range m.N {
			x := Set(1) << uint(e)
			if Represent(Delete(m, x), 3) == nil || Represent(Contract(m, x), 3) == nil {
				t.Error("a minor is not ternary")
			}
		}
	}
}
