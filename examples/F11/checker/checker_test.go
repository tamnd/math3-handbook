package checker

import (
	"fmt"
	"slices"
	"strings"
	"testing"
)

func load(t testing.TB) *Checker {
	c := New()
	for _, p := range Proofs {
		if err := c.Define(p.Name, p.Type, p.Term); err != nil {
			t.Fatalf("%s: %v", p.Name, err)
		}
	}
	return c
}

func TestProofs(t *testing.T) {
	if len(Proofs) != 12 {
		t.Fatal(len(Proofs))
	}
	load(t)
}

var messages = map[string]string{
	"K":              "motive: refl a has no type Id A a z",
	"wrong-end":      "Id A x y is not Id A y x",
	"left-unit-refl": "refl p has no type Id (Id A x y) J(w r. Id A x w, refl x, p) p",
	"sigma-eta-refl": "refl z has no type Id (Σ(x : A). B x) split(w. Σ(x : A). B x, x y. (x, y), z) z",
	"funext-refl":    "refl f has no type Id (A → B) f g",
	"universe":       "U is a type and not an element of U",
}

func TestWrong(t *testing.T) {
	c := load(t)
	if len(Wrong) != 6 || len(messages) != 6 {
		t.Fatal(len(Wrong))
	}
	for _, w := range Wrong {
		if err := c.Define(w.Name, w.Type, w.Term); err == nil || err.Error() != messages[w.Name] {
			t.Errorf("%s: %v", w.Name, err)
		}
	}
}

// The computation rules: conc p refl is p, and transport along refl is
// the identity, by judgements.
func TestCompute(t *testing.T) {
	c := load(t)
	for _, x := range [][2]string{
		{"conc Nat zero zero zero (refl zero) (refl zero)", "refl zero"},
		{"transport Bool (λb. if(c. U, Nat, Bool, b)) true true (refl true) false", "false"},
		{"ind(k. Nat, succ zero, k r. succ (succ r), succ (succ zero))", "succ (succ (succ (succ (succ zero))))"},
	} {
		if got, err := c.Normal(x[0]); err != nil || got != x[1] {
			t.Errorf("%s: %s %v", x[0], got, err)
		}
	}
}

func TestSyntax(t *testing.T) {
	for _, s := range []string{"λ", "(zero", "J(z. Nat, zero, zero)", "nothing", "succ"} {
		if _, err := New().Normal(s); err == nil || !strings.HasPrefix(err.Error(), "syntax: ") {
			t.Errorf("%s: %v", s, err)
		}
	}
}

// What is shown can be read again, and is the same value.
func TestShowParse(t *testing.T) {
	c := load(t)
	for _, p := range append(append([]Item{}, Proofs...), Wrong...) {
		a, err := c.parse(p.Type)
		if err != nil {
			t.Fatal(err)
		}
		s := c.show(c.eval(a))
		b, err := c.parse(s)
		if err != nil || !c.same(c.eval(a), c.eval(b)) {
			t.Errorf("%s: %s %v", p.Name, s, err)
		}
	}
}

// A proof with one word changed to the next word of the proof is refused
// for at least one place, and no variant stops the program.
func TestVariants(t *testing.T) {
	c := load(t)
	for _, p := range Proofs {
		refused := 0
		toks := tokens(p.Term)
		for i := range len(toks) - 2 {
			u := slices.Clone(toks[:len(toks)-1])
			u[i] = u[i+1]
			if c.Define("variant", p.Type, strings.Join(u, " ")) != nil {
				refused++
			}
		}
		if refused == 0 {
			t.Error(p.Name)
		}
	}
}

func ExampleChecker_Define_symmetry() {
	c := New()
	err := c.Define(Proofs[0].Name, Proofs[0].Type, Proofs[0].Term)
	fmt.Println(strings.Join(c.Log, "\n"))
	fmt.Println(err)
	// Output:
	// path     p : Id A x y
	// motive   Id A z x for z : A and q : Id A x z
	// case     Id A x x
	// refl x : Id A x x
	// result   Id A y x
	// <nil>
}

func ExampleChecker_Define_wrong() {
	c := load(nil)
	for _, w := range Wrong {
		fmt.Printf("%s: %v\n", w.Name, c.Define(w.Name, w.Type, w.Term))
	}
	// Output:
	// K: motive: refl a has no type Id A a z
	// wrong-end: Id A x y is not Id A y x
	// left-unit-refl: refl p has no type Id (Id A x y) J(w r. Id A x w, refl x, p) p
	// sigma-eta-refl: refl z has no type Id (Σ(x : A). B x) split(w. Σ(x : A). B x, x y. (x, y), z) z
	// funext-refl: refl f has no type Id (A → B) f g
	// universe: U is a type and not an element of U
}
