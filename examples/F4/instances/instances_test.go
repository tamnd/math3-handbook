package instances

import (
	"fmt"
	"os"
	"testing"
)

var (
	real = C("ℝ")
	rat  = C("ℚ")
	ints = C("ℤ")
	nat  = C("ℕ")
	fin3 = C("Fin", C("3"))
	r, m = V("R"), V("M")
)

// region table
var table = []Rule{
	{"Real.instField", C("Field", real), nil},
	{"Rat.instField", C("Field", rat), nil},
	{"Int.instCommRing", C("CommRing", ints), nil},
	{"Field.toCommRing", C("CommRing", r), []*Term{C("Field", r)}},
	{"CommRing.toRing", C("Ring", r), []*Term{C("CommRing", r)}},
	{"Nat.instCommSemiring", C("CommSemiring", nat), nil},
	{"Ring.toSemiring", C("Semiring", r), []*Term{C("Ring", r)}},
	{"CommSemiring.toSemiring", C("Semiring", r), []*Term{C("CommSemiring", r)}},
	{"Ring.toAddCommGroup", C("AddCommGroup", r), []*Term{C("Ring", r)}},
	{"AddCommGroup.toAddCommMonoid", C("AddCommMonoid", m), []*Term{C("AddCommGroup", m)}},
	{"Semiring.toAddCommMonoid", C("AddCommMonoid", r), []*Term{C("Semiring", r)}},
	{"Semiring.toModule", C("Module", r, r), []*Term{C("Semiring", r)}},
	{"Pi.module", C("Module", r, Arrow(V("I"), m)),
		[]*Term{C("Semiring", r), C("AddCommMonoid", m), C("Module", r, m)}},
}

// endregion

func Example() {
	// region run
	s := &Searcher{Rules: table}
	node, ok := s.Search(C("Module", real, Arrow(fin3, real)))
	if ok {
		node.Print(os.Stdout)
	}
	// endregion

	// Output:
	// Module ℝ (Fin 3 → ℝ)  by Pi.module
	//   Semiring ℝ  by Ring.toSemiring
	//     Ring ℝ  by CommRing.toRing
	//       CommRing ℝ  by Field.toCommRing
	//         Field ℝ  by Real.instField
	//   AddCommMonoid ℝ  by AddCommGroup.toAddCommMonoid
	//     AddCommGroup ℝ  by Ring.toAddCommGroup
	//       Ring ℝ  (found before)
	//   Module ℝ ℝ  by Semiring.toModule
	//     Semiring ℝ  (found before)
}

func TestNone(t *testing.T) {
	for _, g := range []*Term{C("Field", ints), C("Module", real, nat), C("Ring", nat)} {
		s := &Searcher{Rules: table}
		if _, ok := s.Search(g); ok {
			t.Errorf("found an instance of %s", g)
		}
	}
}

func ExampleSearcher_Search() {
	// region backtrack
	s := &Searcher{Rules: table}
	node, _ := s.Search(C("AddCommMonoid", nat))
	node.Print(os.Stdout)
	fmt.Println("rules tried:", s.Tried)
	// endregion

	// Output:
	// AddCommMonoid ℕ  by Semiring.toAddCommMonoid
	//   Semiring ℕ  by CommSemiring.toSemiring
	//     CommSemiring ℕ  by Nat.instCommSemiring
	// rules tried: 10
}

func TestString(t *testing.T) {
	got := C("Module", real, Arrow(fin3, Arrow(real, real))).String()
	if want := "Module ℝ (Fin 3 → ℝ → ℝ)"; got != want {
		t.Errorf("got %q, want %q", got, want)
	}
}
