package faces

import (
	"fmt"
	"testing"
)

func same(t *testing.T, name string, got, want interface{}) {
	t.Helper()
	g, w := fmt.Sprint(got), fmt.Sprint(want)
	if g != w {
		t.Errorf("%s: got %s, want %s", name, g, w)
	}
	t.Logf("%-40s %s", name, g)
}

// cube returns the facets of [0, 1]^3, with the vertex x as the number
// x1 + 2 x2 + 4 x3, in the order x+, x-, y+, y-, z+, z-.
func cube() []Set {
	var fs []Set
	for k := 0; k < 3; k++ {
		for _, b := range []int{1, 0} {
			var F Set
			for v := 0; v < 8; v++ {
				if v>>k&1 == b {
					F = append(F, v)
				}
			}
			fs = append(fs, F)
		}
	}
	return fs
}

// octahedron returns the vertices s_k e_k as 2k for s_k = + and 2k + 1
// for s_k = -, and the facet of the sign vector s as a function of s.
func octahedron() func(s string) Set {
	return func(s string) Set {
		var F Set
		for k := 0; k < 3; k++ {
			v := 2 * k
			if s[k] == '-' {
				v++
			}
			F = append(F, v)
		}
		return F
	}
}

func allOcta() []Set {
	o := octahedron()
	var fs []Set
	for _, s := range []string{"+++", "++-", "+-+", "+--", "-++", "-+-", "--+", "---"} {
		fs = append(fs, o(s))
	}
	return fs
}

func TestLattices(t *testing.T) {
	L := NewLattice(8, cube())
	same(t, "cube f", L.F(), []int{8, 12, 6})
	same(t, "cube lattice size", len(L.Faces), 28)
	n2 := 0
	for i, F := range L.Faces {
		for j, G := range L.Faces {
			if L.Dim[j]-L.Dim[i] == 2 && subset(F, G) {
				n2++
				if len(L.Interval(F, G)) != 4 {
					t.Errorf("interval %v %v", F, G)
				}
			}
		}
	}
	same(t, "cube intervals of length 2", n2, 12+24+12)
	pyr := []Set{{0, 1, 2, 3}, {0, 1, 4}, {1, 2, 4}, {2, 3, 4}, {0, 3, 4}}
	P := NewLattice(5, pyr)
	same(t, "square pyramid f", P.F(), []int{5, 8, 5})
	same(t, "square pyramid lattice size", len(P.Faces), 20)
	same(t, "octahedron f", NewLattice(6, allOcta()).F(), []int{6, 12, 8})
}

func TestHVectors(t *testing.T) {
	tet := []Set{{0, 1, 2}, {0, 1, 3}, {0, 2, 3}, {1, 2, 3}}
	same(t, "h of the tetrahedron", HSimplicial(NewLattice(4, tet).F()), []int64{1, 1, 1, 1})
	same(t, "h of the octahedron", HSimplicial(NewLattice(6, allOcta()).F()), []int64{1, 3, 3, 1})
	var bip []Set
	for i := 0; i < 6; i++ {
		bip = append(bip, Set{i, (i + 1) % 6, 6}, Set{i, (i + 1) % 6, 7})
	}
	for i := range bip {
		if bip[i][0] > bip[i][1] {
			bip[i][0], bip[i][1] = bip[i][1], bip[i][0]
		}
	}
	B := NewLattice(8, bip)
	same(t, "hexagonal bipyramid f", B.F(), []int{8, 18, 12})
	same(t, "hexagonal bipyramid h", HSimplicial(B.F()), []int64{1, 5, 5, 1})
	same(t, "h of C(7, 4)", HSimplicial(NewLattice(7, shift(GaleFacets(7, 4))).F()), []int64{1, 3, 6, 3, 1})
}

// shift renames the vertices 1, ..., n as 0, ..., n-1.
func shift(fs []Set) []Set {
	out := make([]Set, len(fs))
	for i, F := range fs {
		for _, v := range F {
			out[i] = append(out[i], v-1)
		}
	}
	return out
}

func TestCyclic(t *testing.T) {
	for _, c := range []struct {
		n int
		f []int
	}{{6, []int{6, 15, 18, 9}}, {7, []int{7, 21, 28, 14}}, {8, []int{8, 28, 40, 20}}} {
		same(t, fmt.Sprintf("f(C(%d, 4))", c.n), NewLattice(c.n, shift(GaleFacets(c.n, 4))).F(), c.f)
	}
	same(t, "facets of C(6, 3)", GaleFacets(6, 3), "[[1 2 3] [1 2 6] [1 3 4] [1 4 5] [1 5 6] [2 3 6] [3 4 6] [4 5 6]]")
	cases := 0
	for d := 2; d <= 5; d++ {
		for n := d + 1; n <= 9; n++ {
			if fmt.Sprint(CyclicFacets(n, d)) != fmt.Sprint(GaleFacets(n, d)) {
				t.Errorf("C(%d, %d): coordinates and Gale differ", n, d)
			}
			cases++
		}
	}
	same(t, "Gale = coordinates, cases", cases, 22)
}

// TestGaleCounts is the program of the compute exercise: the number of
// Gale sets equals f_{d-1}(C(n, d)) of the upper bound theorem.
func TestGaleCounts(t *testing.T) {
	cases := 0
	for d := 2; d <= 8; d++ {
		for n := d + 1; n <= 14; n++ {
			f := UpperBoundF(n, d)
			if int64(len(GaleFacets(n, d))) != f[d-1] {
				t.Errorf("C(%d, %d): %d Gale sets, formula %d", n, d, len(GaleFacets(n, d)), f[d-1])
			}
			cases++
		}
	}
	same(t, "cases", cases, 63)
	same(t, "facets of C(12, 6)", len(GaleFacets(12, 6)), 112)
	same(t, "facets of C(11, 5)", len(GaleFacets(11, 5)), 56)
	same(t, "f(C(9, 6)) by the formula", UpperBoundF(9, 6), []int64{9, 36, 84, 117, 90, 30})
}

func TestShellings(t *testing.T) {
	c := cube()
	L := NewLattice(8, c)
	all := L.Faces[len(L.Faces)-1]
	xp, xm, yp, ym, zp, zm := c[0], c[1], c[2], c[3], c[4], c[5]
	same(t, "cube z+ x+ y+ x- y- z-", L.IsShelling(all, []Set{zp, xp, yp, xm, ym, zm}), true)
	same(t, "cube x+ x- y+ y- z+ z-", L.IsShelling(all, []Set{xp, xm, yp, ym, zp, zm}), false)
	square := L.FacetsOf(xp)
	same(t, "square edges", len(square), 4)
	o := octahedron()
	O := NewLattice(6, allOcta())
	top := O.Faces[len(O.Faces)-1]
	var first, second, bad []Set
	for _, s := range []string{"+++", "++-", "+-+", "+--", "-++", "-+-", "--+", "---"} {
		first = append(first, o(s))
	}
	for _, s := range []string{"+++", "-++", "+-+", "--+", "++-", "-+-", "+--", "---"} {
		second = append(second, o(s))
	}
	for _, s := range []string{"+++", "---", "++-", "+-+", "-++", "+--", "-+-", "--+"} {
		bad = append(bad, o(s))
	}
	same(t, "octahedron, c = (4, 2, 1)", O.IsShelling(top, first), true)
	same(t, "octahedron, c = (1, 2, 4)", O.IsShelling(top, second), true)
	same(t, "octahedron, +++ then ---", O.IsShelling(top, bad), false)
}

// TestCubeOrientations runs through the 2^12 orientations of the graph of
// the cube, as in Section 4.9.
func TestCubeOrientations(t *testing.T) {
	L := NewLattice(8, cube())
	e := L.Edges()
	same(t, "edges", len(e), 12)
	best, count := 1<<20, 0
	for mask := 0; mask < 1<<12; mask++ {
		s, ok := FO(8, e, mask)
		if !ok {
			continue
		}
		if s < best {
			best, count = s, 0
		}
		if s == best {
			count++
		}
	}
	same(t, "least f^O of an acyclic orientation", best, 27)
	same(t, "orientations with f^O = 27", count, 728)
}
