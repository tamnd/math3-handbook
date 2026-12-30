package finitetopos

import (
	"reflect"
	"testing"
)

func TestPowerOfGraphs(t *testing.T) {
	C := Graphs()
	loop := Graph(1, []int{0}, []int{0})
	if got := C.PowerSizes(loop); !reflect.DeepEqual(got, []int{2, 5}) {
		t.Fatalf("P1 = %v, want Ω with 2 vertices and 5 edges", got)
	}
	edge := Graph(2, []int{0}, []int{1})
	if got := C.PowerSizes(edge); !reflect.DeepEqual(got, []int{4, 20}) {
		t.Fatalf("P of an edge = %v", got)
	}
	// The global elements of PX are the subgraphs of X.
	if n := len(C.Subpresheaves(edge)); n != 5 {
		t.Fatalf("an edge has %d subgraphs, want 5", n)
	}
	// PX(V) is the set of sets of vertices.
	two := Graph(2, []int{0, 1}, []int{1, 1})
	if got := C.PowerSizes(two); got[0] != 4 {
		t.Fatalf("PX(V) = %d, want 4", got[0])
	}
}

func TestHeytingOnEdges(t *testing.T) {
	C := Graphs()
	sieves := C.Sieves(1)
	if len(sieves) != 5 {
		t.Fatalf("%d sieves on E, want 5", len(sieves))
	}
	// S ⇒ T is the largest sieve R with R ∧ S ≤ T.
	for _, S := range sieves {
		for _, T := range sieves {
			I := C.Implies(1, S, T)
			for _, R := range sieves {
				if Leq(R, I) != Leq(Meet(R, S), T) {
					t.Fatalf("adjunction fails at %b, %b, %b", R, S, T)
				}
			}
		}
	}
	all, st := uint64(1<<1|1<<2|1<<3), uint64(1<<2|1<<3)
	if C.Implies(1, st, 0) != 0 {
		t.Fatal("the negation of {s, t} is not empty")
	}
	if Join(st, C.Implies(1, st, 0)) == all {
		t.Fatal("excluded middle holds at {s, t}")
	}
}

func TestSets(t *testing.T) {
	all, fun := FunctionalRelations(3, 2)
	if all != 64 || fun != 8 {
		t.Fatalf("got %d relations and %d functions", all, fun)
	}
	f, g := []int{0, 1}, []int{1, 2}
	eq, atoms := EqualizerOfInverseImages(5, f, g)
	if len(eq) != 8 {
		t.Fatalf("equalizer has %d sets, want 8", len(eq))
	}
	if !reflect.DeepEqual(atoms, Classes(5, f, g)) {
		t.Fatalf("atoms %v differ from classes %v", atoms, Classes(5, f, g))
	}
}

func TestSlice(t *testing.T) {
	p, q := []int{0, 1, 1, 2, 2}, []int{0, 0, 1, 2, 2, 2}
	if got := SlicePower(3, p); !reflect.DeepEqual(got, []int{2, 4, 4}) {
		t.Fatalf("power %v", got)
	}
	if got := SliceExp(3, p, q); !reflect.DeepEqual(got, []int{2, 1, 9}) {
		t.Fatalf("exponential %v", got)
	}
	sum, prod := SumAndProduct(3, p)
	if sum != 5 || prod != 4 {
		t.Fatalf("sum %d, product %d", sum, prod)
	}
	for ns := 0; ns <= 3; ns++ {
		if MapsOver(Constant(3, ns), p) != pow(prod, ns) {
			t.Fatalf("pullback ⊣ product fails for |S| = %d", ns)
		}
		if MapsOver(p, Constant(3, ns)) != pow(ns, sum) {
			t.Fatalf("sum ⊣ pullback fails for |S| = %d", ns)
		}
	}
}

func TestPermutations(t *testing.T) {
	if got := Cycles(PowerPerm(Cycle(3))); !reflect.DeepEqual(got, []int{1, 1, 3, 3}) {
		t.Fatalf("cycles of P(3-cycle) = %v", got)
	}
	if got := Cycles(ExpPerm(Cycle(2), Cycle(3))); !reflect.DeepEqual(got, []int{3, 6}) {
		t.Fatalf("cycles of the exponential = %v", got)
	}
	// Each map from an n-cycle to the two-point set with the identity is
	// constant, so a sum of the cycles of all lengths would have infinitely
	// many maps to it.
	id2 := []int{0, 1}
	for n := 1; n <= 6; n++ {
		if EquivariantMaps(Cycle(n), id2) != 2 {
			t.Fatalf("maps from the %d-cycle", n)
		}
	}
	if EquivariantMaps(Cycle(2), Cycle(3)) != 0 {
		t.Fatal("a map from the 2-cycle to the 3-cycle")
	}
}

func TestNumbers(t *testing.T) {
	opens := []int{0, 1, 4, 5, 3, 12, 7, 13, 15}
	if got := Components(4, opens, 15); !reflect.DeepEqual(got, []int{3, 12}) {
		t.Fatalf("components %v", got)
	}
	if got := Components(4, opens, 5); len(got) != 2 {
		t.Fatalf("components of {0, 2}: %v", got)
	}
	if got := Components(4, opens, 0); len(got) != 0 {
		t.Fatalf("components of the empty set: %v", got)
	}
	m, n := []int{4, 4, 2, 2}, []int{3, 3, 5, 5}
	for _, s := range [][]int{m, n, Add(m, n)} {
		if !IsSection(4, opens, 15, s) {
			t.Fatalf("%v is not a section", s)
		}
	}
	if !reflect.DeepEqual(Add(m, n), []int{7, 7, 7, 7}) {
		t.Fatalf("sum %v", Add(m, n))
	}
	if IsSection(4, opens, 15, []int{1, 2, 3, 3}) {
		t.Fatal("a function that is not locally constant passes")
	}
}
