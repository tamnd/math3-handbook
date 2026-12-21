package mackey

import (
	"slices"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A8/characters"
	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
	"github.com/tamnd/math3-handbook/examples/A8/induce"
)

func sizes(dcs [][]int) []int {
	var out []int
	for _, d := range dcs {
		out = append(out, len(d))
	}
	return out
}

func sign(g groups.Perm) characters.Cyc {
	seen := make([]bool, len(g))
	s := int64(1)
	for i := range g {
		for j, l := i, 0; !seen[j]; j, l = g[j], l+1 {
			seen[j] = true
			if l > 0 {
				s = -s
			}
		}
	}
	return characters.Int(2, s)
}

func TestDoubleCosetsS3(t *testing.T) {
	G := fingroup.Closure(groups.Cycles(3, []int{0, 1, 2}), groups.Cycles(3, []int{0, 1}))
	H := Members(G, fingroup.Closure(groups.Cycles(3, []int{0, 1})))
	if got := sizes(DoubleCosets(G, H, H)); !slices.Equal(got, []int{2, 4}) {
		t.Fatalf("double cosets of C2 in S3: %v", got)
	}
}

func TestDoubleCosetsS4(t *testing.T) {
	G := fingroup.Closure(groups.Cycles(4, []int{0, 1, 2, 3}), groups.Cycles(4, []int{0, 1}))
	Y := fingroup.Closure(groups.Cycles(4, []int{0, 1}), groups.Cycles(4, []int{2, 3}))
	H := Members(G, Y)
	dcs := DoubleCosets(G, H, H)
	if got := sizes(dcs); !slices.Equal(got, []int{4, 16, 4}) {
		t.Fatalf("double cosets of S2 x S2 in S4: %v", got)
	}
	// |HgH| = |H|^2 / |H and gHg^{-1}| for each double coset.
	for _, d := range dcs {
		g := G.Elems[d[0]]
		meet := 0
		for _, h := range Y.Elems {
			if Y.Index(groups.Mul(g, groups.Mul(h, groups.Inv(g)))) >= 0 {
				meet++
			}
		}
		if len(d) != 16/meet {
			t.Fatalf("size %d, meet %d", len(d), meet)
		}
	}
}

func TestMackeyS4(t *testing.T) {
	G := fingroup.Closure(groups.Cycles(4, []int{0, 1, 2, 3}), groups.Cycles(4, []int{0, 1}))
	Y22 := fingroup.Closure(groups.Cycles(4, []int{0, 1}), groups.Cycles(4, []int{2, 3}))
	Y31 := fingroup.Closure(groups.Cycles(4, []int{0, 1, 2}), groups.Cycles(4, []int{0, 1}))
	one := func(groups.Perm) characters.Cyc { return characters.Int(2, 1) }
	cl := characters.ClassesOf(G)
	for _, c := range []struct {
		H, K *fingroup.Group
		psi  func(groups.Perm) characters.Cyc
	}{{Y22, Y22, one}, {Y22, Y22, sign}, {Y22, Y31, sign}, {Y31, Y22, sign}, {Y31, Y31, one}} {
		clH, clK := characters.ClassesOf(c.H), characters.ClassesOf(c.K)
		ind := induce.Induce(cl, clH, induce.Embed(G, c.H), characters.FromPerm(clH, 2, c.psi))
		lhs := induce.Restrict(cl, clK, ind)
		rhs := MackeySum(G, c.H, c.K, 2, c.psi)
		if !slices.EqualFunc(lhs, rhs, characters.Equal) {
			t.Fatalf("Mackey formula fails for |H| = %d, |K| = %d", len(c.H.Elems), len(c.K.Elems))
		}
	}
	// Res Ind 1 from S2 x S2 to itself is 1 + reg + 1, of degree 6.
	rhs := MackeySum(G, Y22, Y22, 2, one)
	if d, _ := rhs[0].Rational(); d.Num().Int64() != 6 {
		t.Fatalf("degree %v", d)
	}
}

func TestGL2(t *testing.T) {
	for _, c := range []struct {
		p       int
		classes int
		degrees []int64
	}{
		{3, 8, []int64{1, 1, 2, 2, 2, 3, 3, 4}},
		{5, 24, []int64{1, 1, 1, 1, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6}},
		{7, 48, []int64{1, 1, 1, 1, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8}},
	} {
		tab, ok := Principal(c.p)
		if !ok {
			t.Fatalf("p = %d: the principal series or the count failed", c.p)
		}
		if len(tab.Classes.Rep) != c.classes {
			t.Fatalf("p = %d: %d classes", c.p, len(tab.Classes.Rep))
		}
		d := Degrees(tab)
		sort.Slice(d, func(i, j int) bool { return d[i] < d[j] })
		if !slices.Equal(d, c.degrees) {
			t.Fatalf("p = %d: degrees %v", c.p, d)
		}
	}
}

func TestEntries(t *testing.T) {
	m := [2][2]int{{2, 3}, {1, 4}}
	if got := Entries(5, groups.Matrix(5, m)); got != m {
		t.Fatalf("entries %v", got)
	}
}
