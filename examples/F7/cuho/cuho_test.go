package cuho

import (
	"fmt"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F2/nd"
)

// The derivation of (p → q) → (¬q → ¬p) from F2, Chapter 3, turned into a term and back.
func ExampleExtract() {
	d, _ := nd.Parse(`(impI 3 {(p → q) → (¬q → ¬p)} (impI 2 {¬q → ¬p} (impI 1 {¬p}
		(impE {⊥} (hyp 2 {¬q}) (impE {q} (hyp 3 {p → q}) (hyp 1 {p}))))))`)
	m, g, _ := Extract(d)
	a, _ := TypeOf(g, m)
	fmt.Println(m, ":", a)
	back, _ := Derive(g, m)
	fmt.Print(Show(back))
	// Output:
	// λx3:p → q.λx2:¬q.λx1:p.x2 (x3 x1) : (p → q) → ¬q → ¬p
	// →I 1  (p → q) → ¬q → ¬p
	//   →I 2  ¬q → ¬p
	//     →I 3  ¬p
	//       →E  ⊥
	//         [2]  ¬q
	//         →E  q
	//           [1]  p → q
	//           [3]  p
}

// A derivation with RAA has no proof term.
func ExampleExtract_classical() {
	d, _ := nd.Parse("(impI 1 {¬¬p → p} (raa 2 {p} (impE {⊥} (hyp 1 {¬¬p}) (hyp 2 {¬p}))))")
	_, _, err := Extract(d)
	fmt.Println(err)
	// Output:
	// the rule raa has no proof term: the derivation is not intuitionistic
}

func ExampleTrace() {
	for _, s := range []string{
		"λz:p ∧ (p → q).(λx:p.snd z x) (fst ⟨fst z, snd z⟩)",
		"λz:p ∨ p.λw:q.(case z of inl x ⇒ λv:q.⟨x, v⟩ | inr y ⇒ λv:q.⟨y, w⟩) w",
	} {
		ts, ks, _ := Normalize(nil, MustParse(s), 20)
		fmt.Print(Trace(ts, ks))
	}
	// Output:
	// 0  → detour   λz:p ∧ (p → q).(λx:p.snd z x) (fst ⟨fst z, snd z⟩)
	// 1  ∧ detour   λz:p ∧ (p → q).snd z (fst ⟨fst z, snd z⟩)
	// 2  normal     λz:p ∧ (p → q).snd z (fst z)
	// 0  ∨c detour  λz:p ∨ p.λw:q.(case z of inl x ⇒ λv:q.⟨x, v⟩ | inr y ⇒ λv:q.⟨y, w⟩) w
	// 1  → detour   λz:p ∨ p.λw:q.case z of inl x ⇒ (λv:q.⟨x, v⟩) w | inr y ⇒ (λv:q.⟨y, w⟩) w
	// 2  → detour   λz:p ∨ p.λw:q.case z of inl x ⇒ ⟨x, w⟩ | inr y ⇒ (λv:q.⟨y, w⟩) w
	// 3  normal     λz:p ∨ p.λw:q.case z of inl x ⇒ ⟨x, w⟩ | inr y ⇒ ⟨y, w⟩
}

func ExampleInhabit() {
	for _, s := range []string{"(p → q) → (q → r) → p → r", "((p → q) → p) → p"} {
		m, tree, _ := Inhabit(MustProp(s))
		fmt.Print(tree)
		fmt.Println("term:", m)
	}
	// Output:
	// ⊢ (p → q) → (q → r) → p → r   λx1
	//   p → q ⊢ (q → r) → p → r   λx2
	//     p → q, q → r ⊢ p → r   λx3
	//       p, p → q, q → r ⊢ r   try x2: x2 (x1 x3)
	//         p, p → q, q → r ⊢ q   try x1: x1 x3
	//           p, p → q, q → r ⊢ p   try x3: x3
	// term: λx1:p → q.λx2:q → r.λx3:p.x2 (x1 x3)
	// ⊢ ((p → q) → p) → p   λx1: fail
	//   (p → q) → p ⊢ p   try x1: fail
	//     (p → q) → p ⊢ p → q   λx2: fail
	//       (p → q) → p, p ⊢ q   no hypothesis ends in q: fail
	// term: <nil>
}

func ExampleCountermodel() {
	for _, s := range []string{"((p → q) → p) → p", "¬p ∨ ¬¬p", "(p → q ∨ r) → (p → q) ∨ (p → r)"} {
		fmt.Println(Countermodel(MustProp(s), 5))
	}
	// Output:
	// w0 {}; w1 > w0 {p}
	// w0 {}; w1 > w0 {p}; w2 > w0 {}
	// w0 {}; w1 > w0 {p q}; w2 > w0 {p r}
}

func ExampleNegative() {
	a := Negative(MustProp("((p → q) → p) → p"))
	m, _, _ := Inhabit(a)
	t, _ := TypeOf(nil, m)
	fmt.Println(a)
	fmt.Println(Equal(t, a))
	// Output:
	// ((¬¬p → ¬¬q) → ¬¬p) → ¬¬p
	// true
}

// random gives a formula of the given depth over p and q, with →, ∧, ⊥ and, when or is set, ∨.
func random(r *rand.Rand, depth int, or bool) *Prop {
	if depth == 0 || r.Intn(4) == 0 {
		return []*Prop{V("p"), V("q"), V("p"), V("q"), Falsum()}[r.Intn(5)]
	}
	a, b := random(r, depth-1, or), random(r, depth-1, or)
	k := r.Intn(5)
	switch {
	case k <= 2:
		return Im(a, b)
	case k == 3 || !or:
		return Cj(a, b)
	}
	return Dj(a, b)
}

// Each formula without ∨ has a term or a countermodel, never both, and the term has the formula as its type and a
// derivation that F2's checker accepts with no open assumptions.
func TestInhabitOrCountermodel(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	found, refuted := 0, 0
	for i := 0; i < 3000; i++ {
		a := random(r, 4, false)
		m, _, err := Inhabit(a)
		if err != nil {
			t.Fatal(err)
		}
		k := Countermodel(a, 4)
		if (m == nil) == (k == nil) {
			t.Fatalf("%s: term %v, countermodel %v", a, m, k)
		}
		if m == nil {
			refuted++
			continue
		}
		found++
		b, err := TypeOf(nil, m)
		if err != nil || !Equal(a, b) {
			t.Fatalf("%s: the term %s has the type %v, %v", a, m, b, err)
		}
		d, err := Derive(nil, m)
		if err != nil {
			t.Fatal(err)
		}
		if open, err := Open(d); err != nil || len(open) > 0 {
			t.Fatalf("%s: %v %v", a, open, err)
		}
		if !Tautology(a) {
			t.Fatalf("%s has a term but is not a tautology", a)
		}
	}
	t.Logf("%d with a term, %d with a countermodel", found, refuted)
}

// A formula is a tautology exactly when its translation has a term.
func TestNegative(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for i := 0; i < 300; i++ {
		a := random(r, 3, true)
		m, _, err := Inhabit(Negative(a))
		if err != nil {
			t.Fatal(err)
		}
		if (m != nil) != Tautology(a) {
			t.Fatalf("%s: term %v, tautology %v", a, m, Tautology(a))
		}
	}
}

// Each step of Normalize keeps the type, the printed term reads back as itself, and the normal form has no detour.
func TestNormalize(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	n := 0
	for i := 0; i < 400; i++ {
		a := random(r, 3, false)
		m, _, _ := Inhabit(a)
		if m == nil {
			continue
		}
		// a detour: (λy:a.y) m, and fst ⟨m, m⟩
		w := &Term{Kind: Fst, M: &Term{Kind: Pair, M: Ap(La("y", a, Va("y")), m), N: m}}
		ts, _, ok := Normalize(nil, w, 100)
		if !ok {
			t.Fatalf("%s: no normal form", w)
		}
		for _, s := range ts {
			b, err := TypeOf(nil, s)
			if err != nil || !Equal(a, b) {
				t.Fatalf("%s: type %v, %v", s, b, err)
			}
			back, err := Parse(s.String())
			if err != nil || back.String() != s.String() {
				t.Fatalf("%s reads back as %v, %v", s, back, err)
			}
		}
		n++
	}
	if n == 0 {
		t.Fatal("no terms")
	}
}

// Extract and Derive are inverse up to the names of variables.
func TestExtractDerive(t *testing.T) {
	r := rand.New(rand.NewSource(11))
	for i := 0; i < 300; i++ {
		a := random(r, 3, false)
		m, _, _ := Inhabit(a)
		if m == nil {
			continue
		}
		d, err := Derive(nil, m)
		if err != nil {
			t.Fatal(err)
		}
		m2, g, err := Extract(d)
		if err != nil || len(g) > 0 {
			t.Fatalf("%s: %v %v", m, g, err)
		}
		d2, _ := Derive(nil, m2)
		if d.String() != d2.String() {
			t.Fatalf("%s and %s", d, d2)
		}
	}
}

func ExampleCanonical() {
	k, ws := Canonical(MustProp("¬¬p → p"))
	for i, w := range ws {
		fmt.Printf("w%d = {%s}  %v\n", i, Join(w), k.Forces(i, MustProp("¬¬p → p")))
	}
	fmt.Println(k)
	// Output:
	// w0 = {}  false
	// w1 = {¬¬p → p}  true
	// w2 = {¬¬p}  false
	// w3 = {¬¬p → p, ¬p}  true
	// w4 = {¬¬p → p, ¬¬p, p}  true
	// w0 {}; w1 > w0 {}; w2 > w0 {}; w3 > w1 {}; w4 > w1, w2 {p}
}

// The truth lemma: in the canonical model a world forces a subformula exactly when it contains it, and some world
// does not force a formula that has no term.
func TestCanonical(t *testing.T) {
	r := rand.New(rand.NewSource(13))
	for i := 0; i < 60; i++ {
		a := random(r, 3, false)
		if len(Subformulas(a)) > 7 {
			continue
		}
		k, ws := Canonical(a)
		for w := range ws {
			for _, b := range Subformulas(a) {
				in := false
				for _, c := range ws[w] {
					in = in || Equal(b, c)
				}
				if in != k.Forces(w, b) {
					t.Fatalf("%s: world %v and %s", a, ws[w], b)
				}
			}
		}
		m, _, _ := Inhabit(a)
		refuted := false
		for w := 0; w < k.N; w++ {
			refuted = refuted || !k.Forces(w, a)
		}
		if refuted != (m == nil) {
			t.Fatalf("%s: term %v, refuted %v", a, m, refuted)
		}
	}
}
