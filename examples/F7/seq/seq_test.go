package seq

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

func random(r *rand.Rand, depth int) *P {
	if depth == 0 || r.Intn(4) == 0 {
		if r.Intn(8) == 0 {
			return cuho.Falsum()
		}
		return cuho.V(string(rune('p' + r.Intn(3))))
	}
	a, b := random(r, depth-1), random(r, depth-1)
	switch r.Intn(4) {
	case 0:
		return cuho.Cj(a, b)
	case 1:
		return cuho.Dj(a, b)
	}
	return cuho.Im(a, b)
}

func closed(t *testing.T, a *P) {
	t.Helper()
	d, f, _ := Prove(nil, a)
	if d == nil {
		t.Fatalf("%s: no derivation\n%s", a, Branch(f))
	}
	if err := CheckG4(d); err != nil {
		t.Fatalf("%s: %v", a, err)
	}
}

// Every proof term of Chapter 3 goes to LJ with cuts and back; Eliminate leaves no cut, and the term of the cut-free
// derivation has the same type and no detour.
func TestTranslation(t *testing.T) {
	for _, src := range []string{
		"λx:p → q.λy:q → r.λz:p.y (x z)",
		"λx:p ∧ q.fst ⟨snd x, fst x⟩",
		"λx:p ∨ q.case x of inl y ⇒ inr[q] y | inr z ⇒ inl[p] z",
		"λx:⊥.abort[p ∧ q] x",
		"λx:(p → q) ∧ (p → r).λy:p.⟨fst x y, snd x y⟩",
		"(λx:p → p.x) (λy:p.y)",
	} {
		m := cuho.MustParse(src)
		a, err := cuho.TypeOf(nil, m)
		if err != nil {
			t.Fatal(err)
		}
		d, err := FromTerm(nil, m)
		if err != nil {
			t.Fatal(err)
		}
		if err := Check(d); err != nil {
			t.Fatalf("%s: %v\n%s", src, err, Show(d))
		}
		e, log := Eliminate(d)
		if err := Check(e); err != nil || e.Cuts() > 0 || len(log) != d.Cuts() {
			t.Fatalf("%s: %v, %d cuts\n%s", src, err, e.Cuts(), Show(e))
		}
		n, err := ToTerm(e, nil)
		if err != nil {
			t.Fatal(err)
		}
		b, err := cuho.TypeOf(nil, n)
		if err != nil || !cuho.Equal(a, b) {
			t.Fatalf("%s: %s has type %v, %v", src, n, b, err)
		}
		if _, kinds, _ := cuho.Normalize(nil, n, 10); len(kinds) > 0 {
			t.Fatalf("%s: %s has a detour", src, n)
		}
		back, err := ToTerm(d, nil)
		if err != nil {
			t.Fatal(err)
		}
		if b, err := cuho.TypeOf(nil, back); err != nil || !cuho.Equal(a, b) {
			t.Fatalf("%s: %s has type %v, %v", src, back, b, err)
		}
	}
}

// G4ip agrees with the search of Chapter 3 on formulas without ∨, and with the Kripke models on all formulas. Each
// derivation it finds passes CheckG4, goes to LJ by ToLJ, and comes out of Eliminate cut-free.
func TestG4ip(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	proved, refuted := 0, 0
	for i := 0; i < 3000; i++ {
		a := random(r, 4)
		d, f, _ := Prove(nil, a)
		if d == nil {
			refuted++
			if k := cuho.Countermodel(a, 5); k == nil {
				t.Fatalf("%s: no derivation and no countermodel with 5 worlds; failed branch\n%s", a, Branch(f))
			}
			continue
		}
		proved++
		if err := CheckG4(d); err != nil {
			t.Fatalf("%s: %v", a, err)
		}
		if k := cuho.Countermodel(a, 3); k != nil {
			t.Fatalf("%s: derived, and refuted by\n%v", a, k)
		}
		lj := ToLJ(d)
		if err := Check(lj); err != nil {
			t.Fatalf("%s: %v\n%s", a, err, Show(lj))
		}
		e, _ := Eliminate(lj)
		if err := Check(e); err != nil || e.Cuts() > 0 {
			t.Fatalf("%s: %v", a, err)
		}
		if m, err := ToTerm(e, nil); err != nil {
			t.Fatal(err)
		} else if b, err := cuho.TypeOf(nil, m); err != nil || !cuho.Equal(a, b) {
			t.Fatalf("%s: %s, %v", a, m, err)
		}
	}
	t.Logf("%d derived, %d not", proved, refuted)
	for _, src := range cuho.Twenty {
		a := cuho.MustProp(src)
		d, _, _ := Prove(nil, a)
		m, _, _ := cuho.Inhabit(a)
		if (d == nil) != (m == nil) {
			t.Fatalf("%s: G4ip %v, inhabitation %v", a, d != nil, m)
		}
	}
}

// Interpolants of random derivable sequents Γ1, Γ2 ⇒ C satisfy the three conditions.
func TestInterpolate(t *testing.T) {
	r := rand.New(rand.NewSource(11))
	done := 0
	for i := 0; i < 4000 && done < 400; i++ {
		g1, g2, c := []*P{random(r, 2)}, []*P{random(r, 2)}, random(r, 2)
		g := append(append([]*P{}, g1...), g2...)
		d, _, _ := Prove(g, c)
		if d == nil {
			continue
		}
		e, _ := Eliminate(ToLJ(d))
		in, err := Interpolate(e, g1)
		if err != nil {
			t.Fatal(err)
		}
		done++
		if d, _, _ := Prove(g1, in); d == nil {
			t.Fatalf("%v | %v ⇒ %s: Γ1 does not give %s", g1, g2, c, in)
		}
		if d, _, _ := Prove(with(g2, in), c); d == nil {
			t.Fatalf("%v | %v ⇒ %s: %s and Γ2 do not give C", g1, g2, c, in)
		}
		left := map[string]bool{}
		for _, a := range g1 {
			for _, x := range cuho.Atoms(a) {
				left[x] = true
			}
		}
		right := map[string]bool{}
		for _, a := range with(g2, c) {
			for _, x := range cuho.Atoms(a) {
				right[x] = true
			}
		}
		for _, x := range cuho.Atoms(in) {
			if !left[x] || !right[x] {
				t.Fatalf("%v | %v ⇒ %s: %s has the atom %s", g1, g2, c, in, x)
			}
		}
	}
	t.Logf("%d interpolants", done)
}

// LK derives a formula exactly when it is a tautology.
func TestLK(t *testing.T) {
	r := rand.New(rand.NewSource(13))
	for i := 0; i < 2000; i++ {
		a := random(r, 4)
		d, v := ProveLK(nil, []*P{a})
		if (d != nil) != cuho.Tautology(a) {
			t.Fatalf("%s: LK %v, %v", a, d != nil, v)
		}
	}
	closed(t, cuho.MustProp("((p → q) → p) → (p → q) → q"))
}

// The size of Eliminate's output on the family about doubles with each n.
func TestGrowth(t *testing.T) {
	for n := 0; n <= 10; n++ {
		d := Family(n)
		if err := Check(d); err != nil {
			t.Fatal(err)
		}
		e, _ := Eliminate(d)
		if err := Check(e); err != nil || e.Cuts() > 0 {
			t.Fatal(err)
		}
		p, _, calls := Prove(d.Seq.Gamma, d.Seq.C)
		t.Logf("n=%d cuts %d size %d, after %d; G4ip %d rules, %d sequents", n, d.Cuts(), d.Size(), e.Size(), p.Size(), calls)
	}
}

// InvImpR inverts R→ through left rules, also when the left premise of L→ has an implication on the right.
func TestInvImpR(t *testing.T) {
	p, q, r := cuho.V("p"), cuho.V("q"), cuho.V("r")
	pq := cuho.Im(p, q)
	m := cuho.Im(pq, r)
	g := []*P{q, m}
	left := mk(g, pq, RImp, nil, mk(with(g, p), q, Ax, q))
	right := mk([]*P{q, r}, pq, RImp, nil, mk([]*P{q, r, p}, q, Ax, q))
	d := mk(g, pq, LImp, m, left, right) // q, (p → q) → r ⇒ p → q
	if err := Check(d); err != nil {
		t.Fatal(err)
	}
	e := InvImpR(d)
	if err := Check(e); err != nil {
		t.Fatalf("%v\n%s", err, Show(e))
	}
	if !cuho.Equal(e.Seq.C, q) || len(e.Seq.Gamma) != 3 {
		t.Fatalf("InvImpR gave %s", e.Seq)
	}
}
