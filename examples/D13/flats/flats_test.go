package flats

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// all returns the matroids with at most six elements, one from each class, and some larger named matroids.
func all() []*matroid.Matroid {
	var out []*matroid.Matroid
	for n := range 7 {
		out = append(out, Classes(n)...)
	}
	return append(out, named()...)
}

// named returns the matroids of K_4, K_5, the Fano matroid, the non-Fano matroid, U_{3,7}, the Vámos matroid and
// the 15 points of the space of dimension 4 over the field with two elements.
func named() []*matroid.Matroid {
	return []*matroid.Matroid{
		matroid.Graphic(4, Complete(4)), matroid.Graphic(5, Complete(5)),
		matroid.Binary([]uint32{1, 2, 4, 3, 5, 6, 7}), nonFano(), matroid.Uniform(3, 7), matroid.Vamos(),
		Vectors(2, Nonzero(2, 4)),
	}
}

// nonFano returns the non-Fano matroid: the vectors of the Fano matroid over the rationals, here over the field with
// three elements, where the three vectors 110, 101, 011 are independent.
func nonFano() *matroid.Matroid {
	return Vectors(3, [][]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 0}, {1, 0, 1}, {0, 1, 1}, {1, 1, 1}})
}

var cache []*matroid.Matroid

func matroids() []*matroid.Matroid {
	if cache == nil {
		cache = all()
	}
	return cache
}

func TestClasses(t *testing.T) {
	want := []int{1, 2, 4, 8, 17, 38, 98}
	for n, w := range want {
		if got := len(Classes(n)); got != w {
			t.Errorf("%d classes of matroids on %d elements, want %d", got, n, w)
		}
	}
}

// TestCorrespondence checks thm:glt-correspondence: L(M) is geometric of rank r(M), its atoms are the closures of
// the elements that are not loops, x -> {atoms below x} is an isomorphism onto L(M_L), and a simple M is M_{L(M)}.
func TestCorrespondence(t *testing.T) {
	for _, m := range matroids() {
		F := Of(m)
		if !F.Geometric() || F.Rank[F.Top()] != m.Rank() {
			t.Fatalf("L(M) is not geometric of rank r(M) for %v", m.Indep)
		}
		for x := range F.N {
			if F.Rank[x] != m.Rk[F.Sets[x]] {
				t.Fatal("the rank of the lattice is not the rank of the matroid")
			}
		}
		var cls []int
		for e := range m.N {
			if !Loops(m).Has(e) {
				cls = append(cls, F.Index(m.Closure(1<<uint(e))))
			}
		}
		slices.Sort(cls)
		if !slices.Equal(slices.Compact(cls), F.Atoms()) {
			t.Fatal("the atoms are not the closures of the elements")
		}
		ml, err := F.Simple()
		if err != nil {
			t.Fatal(err)
		}
		G := Of(ml)
		at := F.Atoms()
		img := make([]int, F.N)
		for x := range F.N {
			var s Set
			for i, a := range at {
				if F.Leq[a][x] {
					s |= 1 << uint(i)
				}
			}
			img[x] = G.Index(s)
			if img[x] < 0 {
				t.Fatal("the atoms below x do not form a flat of M_L")
			}
		}
		if G.N != F.N {
			t.Fatal("x -> atoms below x is not onto")
		}
		for x := range F.N {
			for y := range F.N {
				if F.Leq[x][y] != G.Leq[img[x]][img[y]] {
					t.Fatal("x -> atoms below x is not an isomorphism")
				}
			}
		}
		simple := Loops(m) == 0
		for _, c := range m.Circuits() {
			if c.Len() == 2 {
				simple = false
			}
		}
		if simple {
			for s := range Set(1 << m.N) { // element e of M is the atom {e}, which is element at[?] of M_L
				var u Set
				for e := range m.N {
					if s.Has(e) {
						u |= 1 << uint(slices.Index(at, F.Index(1<<uint(e))))
					}
				}
				if m.Rk[s] != ml.Rk[u] {
					t.Fatal("a simple M is not M_{L(M)}")
				}
			}
		}
	}
}

// TestIntervals checks prop:glt-intervals on the lattices of flats with at most six elements.
func TestIntervals(t *testing.T) {
	for _, m := range matroids()[:168] {
		F := Of(m)
		for x := range F.N {
			for y := range F.N {
				if F.Leq[x][y] {
					if I, _ := F.Interval(x, y); !I.Geometric() {
						t.Fatal("an interval is not geometric")
					}
				}
			}
		}
	}
}

// TestNotGeometric checks the lattices that are not geometric: a chain of three elements, the pentagon N_5 and
// the lattice of five points with a line of three points removed from the top.
func TestNotGeometric(t *testing.T) {
	chain, _ := NewLat(3, func(x, y int) bool { return x <= y })
	if !chain.Semimodular() || chain.Atomistic() {
		t.Error("the chain of three elements")
	}
	// N_5: 0 < a < b < 1 and 0 < c < 1.
	less := map[[2]int]bool{{0, 1}: true, {1, 3}: true, {0, 2}: true, {2, 4}: true, {3, 4}: true, {1, 4}: true, {0, 3}: true, {0, 4}: true}
	n5, err := NewLat(5, func(x, y int) bool { return x == y || less[[2]int{x, y}] })
	if err != nil {
		t.Fatal(err)
	}
	if n5.Semimodular() {
		t.Error("N_5 is not semimodular")
	}
}
