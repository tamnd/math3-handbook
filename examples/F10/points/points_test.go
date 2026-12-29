package points

import (
	"fmt"
	"testing"
)

// chain returns the chain 0, ..., n-1 with an arrow m -> k when m >= k, as
// in Section 7.6.
func chain(n int) *Cat { return Poset(n, func(a, b int) bool { return a >= b }) }

// z2 is the group Z/2 as a category with one object.
func z2() *Cat { return Monoid([][]int{{0, 1}, {1, 0}}, 0) }

// idem is the monoid {1, e} with ee = e.
func idem() *Cat { return Monoid([][]int{{0, 1}, {1, 1}}, 0) }

// vee is the poset with a bottom 0 below two elements 1 and 2.
func vee() *Cat {
	return Poset(3, func(a, b int) bool { return a == b || a == 0 })
}

type named struct {
	name string
	C    *Cat
}

func examples() []named {
	return []named{
		{"graphs", Graphs()},
		{"chain of 3", chain(3)},
		{"Z/2", z2()},
		{"idempotent", idem()},
		{"vee", vee()},
	}
}

func TestCategories(t *testing.T) {
	for _, ex := range examples() {
		if err := ex.C.Check(); err != nil {
			t.Fatalf("%s: %v", ex.name, err)
		}
	}
}

// TestRepresentablesFilter checks that each C(c, -) is a functor whose
// category of elements is cofiltered, with the initial element (c, 1_c).
func TestRepresentablesFilter(t *testing.T) {
	for _, ex := range examples() {
		for c := 0; c < ex.C.Objects; c++ {
			A := ex.C.Representable(c)
			if err := ex.C.CheckFunctor(A); err != nil {
				t.Fatalf("%s, C(%d,-): %v", ex.name, c, err)
			}
			if err := ex.C.Filtering(A); err != nil {
				t.Fatalf("%s, C(%d,-): %v", ex.name, c, err)
			}
		}
	}
}

// TestRetracts checks the exercise on retracts on the examples: a functor to finite sets
// with values of size at most 2 filters exactly when it is a retract of a
// representable functor.
func TestRetracts(t *testing.T) {
	for _, ex := range examples() {
		count := 0
		ex.C.Functors(2, func(A Functor) {
			if err := ex.C.CheckFunctor(A); err != nil {
				t.Fatalf("%s: enumerated a non-functor: %v", ex.name, err)
			}
			filt := ex.C.Filtering(A) == nil
			retract := ex.C.RetractOf(A) != None
			if filt != retract {
				t.Fatalf("%s: %v filters %v, retract %v", ex.name, A, filt, retract)
			}
			if filt {
				count++
			}
		})
		if count == 0 {
			t.Fatalf("%s: no filtering functor", ex.name)
		}
	}
}

// TestGraphPoints checks Section 7.6: up to isomorphism the filtering
// functors on G are C(V, -) and C(E, -).
func TestGraphPoints(t *testing.T) {
	G := Graphs()
	var found []Functor
	G.Functors(3, func(A Functor) {
		if G.Filtering(A) == nil {
			found = append(found, A)
		}
	})
	// C(V,-) has sizes (1, 2) and two labelings of A(E); C(E,-) has (0, 1).
	if len(found) != 3 {
		t.Fatalf("found %d filtering functors, want 3", len(found))
	}
	for _, A := range found {
		ok := (A.Size[0] == 1 && A.Size[1] == 2 && A.Map[2][0] != A.Map[3][0]) ||
			(A.Size[0] == 0 && A.Size[1] == 1)
		if !ok {
			t.Fatalf("unexpected filtering functor %v", A)
		}
	}
	one := Functor{Size: []int{1, 1}, Map: [][]int{{0}, {0}, {0}, {0}}}
	if G.Filtering(one) == nil {
		t.Fatal("the constant functor 1 filters")
	}
}

// TestChainPoints checks that the filtering functors on a finite chain are
// the down-sets {0, ..., n}: one value of size 1 below n and 0 above.
func TestChainPoints(t *testing.T) {
	C := chain(4)
	tops := map[int]int{}
	C.Functors(2, func(A Functor) {
		if C.Filtering(A) != nil {
			return
		}
		top := -1
		for c, s := range A.Size {
			if s > 1 || (s == 1 && top != c-1) {
				t.Fatalf("filtering functor %v is not a down-set", A.Size)
			}
			if s == 1 {
				top = c
			}
		}
		tops[top]++
	})
	if len(tops) != 4 {
		t.Fatalf("found %v, want one point for each object", tops)
	}
}

// TestTensor checks P ⊗ C(c, -) = P(c), and that the constant functor 1 on
// G, which does not filter, does not keep the product of y(E) with itself.
func TestTensor(t *testing.T) {
	G := Graphs()
	X := GraphPresheaf(Graph{V: 3, Src: []int{0, 1, 2}, Tgt: []int{1, 2, 2}})
	for c := 0; c < 2; c++ {
		if got := G.Tensor(X, G.Representable(c)); got != X.Size[c] {
			t.Fatalf("X ⊗ C(%d,-) has %d elements, want %d", c, got, X.Size[c])
		}
	}
	one := Functor{Size: []int{1, 1}, Map: [][]int{{0}, {0}, {0}, {0}}}
	edge := GraphPresheaf(Graph{V: 2, Src: []int{0}, Tgt: []int{1}})
	square := GraphPresheaf(Graph{V: 4, Src: []int{0}, Tgt: []int{3}})
	if a, b := G.Tensor(edge, one), G.Tensor(square, one); a != 1 || b != 3 {
		t.Fatalf("components %d and %d, want 1 and 3", a, b)
	}
}

func TestRealize(t *testing.T) {
	r := Realize(Graph{V: 4, Src: []int{0, 1, 2, 0}, Tgt: []int{1, 2, 0, 0}})
	if r.Components != 2 || r.Loops != 2 {
		t.Fatalf("got %+v", r)
	}
}

func ExampleRealize() {
	// A triangle 0 -> 1 -> 2 -> 0, a loop at 0, and a lone vertex 3.
	r := Realize(Graph{V: 4, Src: []int{0, 1, 2, 0}, Tgt: []int{1, 2, 0, 0}})
	fmt.Println(r.Components, "components,", r.Loops, "independent loops")
	// Output: 2 components, 2 independent loops
}

func ExampleCat_Filtering() {
	G := Graphs()
	one := Functor{Size: []int{1, 1}, Map: [][]int{{0}, {0}, {0}, {0}}}
	fmt.Println(G.Filtering(G.Representable(0)))
	fmt.Println(G.Filtering(one))
	// Output:
	// <nil>
	// points: (F3) fails at arrows 2, 3 and element 0
}
