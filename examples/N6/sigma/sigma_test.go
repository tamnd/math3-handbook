package sigma

import (
	"math/rand"
	"testing"
)

// The example of Section 2.2: two subsets of {1, ..., 6}, written here as
// points 0 to 5.
func TestTwoSetsOfSix(t *testing.T) {
	a := Of(0, 1, 2, 3) // {1, 2, 3, 4}
	b := Of(2, 3, 4)    // {3, 4, 5}
	atoms := Atoms(6, []Set{a, b})
	want := []Set{Of(0, 1), Of(2, 3), Of(4), Of(5)}
	if len(atoms) != len(want) {
		t.Fatalf("atoms %v, want %v", atoms, want)
	}
	for i := range want {
		if atoms[i] != want[i] {
			t.Fatalf("atom %d is %b, want %b", i, atoms[i], want[i])
		}
	}
	s := Generate(6, []Set{a, b})
	if len(s) != 16 || !Closed(6, s) {
		t.Fatalf("got %d sets, closed %v", len(s), Closed(6, s))
	}
}

// The opening example: eight points in three cells.
func TestCells(t *testing.T) {
	cells := []Set{Of(0, 1, 2), Of(3, 4), Of(5, 6, 7)}
	s := Generate(8, cells)
	if len(s) != 8 || !Closed(8, s) {
		t.Fatalf("got %d sets", len(s))
	}
}

// The Dynkin system of Section 2.5 on {1, 2, 3, 4}: it is not a pi-system.
func TestDynkinNotPi(t *testing.T) {
	d := []Set{0, Full(4), Of(0, 1), Of(2, 3), Of(1, 2), Of(0, 3)}
	k := Classify(4, d)
	if !k.Dynkin || k.PiSystem || k.Algebra {
		t.Fatalf("got %+v", k)
	}
	// Adding {2} = {1, 2} ∩ {2, 3} and closing gives the power set.
	s := Generate(4, []Set{Of(0, 1), Of(1, 2)})
	if len(s) != 16 {
		t.Fatalf("sigma-algebra has %d sets, want 16", len(s))
	}
}

func TestClassifyExamples(t *testing.T) {
	n := 5
	if k := Classify(n, Generate(n, []Set{Of(0), Of(1, 2)})); !k.SigmaAlgebra || !k.PiSystem || !k.Dynkin {
		t.Fatalf("a sigma-algebra: %+v", k)
	}
	if k := Classify(n, []Set{Of(0, 1), Of(1, 2), Of(1)}); !k.PiSystem || k.Dynkin {
		t.Fatalf("a pi-system: %+v", k)
	}
}

// Random families on ten points: the generated family is closed, has 2^k
// members for k atoms, and contains the family.
func TestRandomFamilies(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	n := 10
	for trial := 0; trial < 200; trial++ {
		fam := make([]Set, 1+r.Intn(4))
		for i := range fam {
			fam[i] = Set(r.Int63()) & Full(n)
		}
		atoms := Atoms(n, fam)
		var cover Set
		for i, a := range atoms {
			if a == 0 || cover&a != 0 {
				t.Fatalf("atom %d empty or overlapping", i)
			}
			cover |= a
		}
		if cover != Full(n) {
			t.Fatal("atoms do not cover")
		}
		s := Generate(n, fam)
		if len(s) != 1<<uint(len(atoms)) || !Closed(n, s) {
			t.Fatalf("trial %d: %d sets for %d atoms", trial, len(s), len(atoms))
		}
		in := map[Set]bool{}
		for _, x := range s {
			in[x] = true
		}
		for _, a := range fam {
			if !in[a] {
				t.Fatal("a generator is missing")
			}
		}
	}
}
