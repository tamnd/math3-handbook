package terms

import "testing"

// region counts
// finFamily reads an element x of Fin(4) by its name and returns Fin(name).
func finFamily(x Term) Type { return Fin(Name(4, x)) }

func TestCountsOfTheExercise(t *testing.T) {
	pi := Pi{Fin(3), func(Term) Type { return Fin(2) }}
	sigma := Sigma{Fin(4), finFamily}
	if n := len(NormalForms(pi)); n != 8 || Count(pi) != 8 {
		t.Fatalf("Π(x : Fin 3) Fin 2: %d forms, count %d, want 8", n, Count(pi))
	}
	if n := len(NormalForms(sigma)); n != 6 || Count(sigma) != 6 {
		t.Fatalf("Σ(x : Fin 4) Fin x: %d forms, count %d, want 6", n, Count(sigma))
	}
}

// endregion

func TestFinNames(t *testing.T) {
	for n := 0; n <= 6; n++ {
		forms := NormalForms(Fin(n))
		if len(forms) != n {
			t.Fatalf("Fin(%d) has %d forms", n, len(forms))
		}
		seen := map[int]bool{}
		for _, f := range forms {
			k := Name(n, f)
			if k < 0 || k >= n || seen[k] || Element(n, k).String() != f.String() {
				t.Fatalf("Fin(%d): bad name %d for %v", n, k, f)
			}
			seen[k] = true
		}
	}
	if got := Element(4, 1).String(); got != "inl(inl(inr(⋆)))" {
		t.Fatalf("element 1 of Fin(4) is %s", got)
	}
}

func TestCountAgreesWithList(t *testing.T) {
	types := []Type{
		Sum{Fin(2), Fin(3)},
		Pi{Fin(2), func(Term) Type { return Fin(3) }},
		Pi{Fin(3), func(x Term) Type { return Sum{Fin(Name(3, x)), One{}} }},
		Sigma{Fin(3), func(x Term) Type { return Pi{Fin(Name(3, x)), func(Term) Type { return Fin(2) }} }},
		Pi{Fin(2), func(Term) Type { return Zero{} }},
		Pi{Zero{}, func(Term) Type { return Zero{} }},
	}
	want := []int{5, 9, 6, 7, 0, 1}
	for i, ty := range types {
		if n := len(NormalForms(ty)); n != want[i] || Count(ty) != want[i] {
			t.Fatalf("type %d: %d forms, count %d, want %d", i, n, Count(ty), want[i])
		}
	}
}

func TestApplyTable(t *testing.T) {
	dom := Fin(3)
	pi := Pi{dom, func(Term) Type { return Fin(2) }}
	tables := NormalForms(pi)
	values := map[string]bool{}
	for _, f := range tables {
		key := ""
		for k := 0; k < 3; k++ {
			key += Apply(dom, f.(Table), Element(3, k)).String() + ";"
		}
		values[key] = true
	}
	if len(values) != 8 {
		t.Fatalf("the 8 tables give %d different functions", len(values))
	}
}

func TestTwoPlusTwo(t *testing.T) {
	if r, k := Add(2, 2); r != 4 || k != 2 {
		t.Fatalf("2 + 2 = %d with %d steps of the second line", r, k)
	}
	if r, _ := Add(1, 3); r != 4 {
		t.Fatalf("1 + 3 = %d", r)
	}
}

func TestSuccPredInverse(t *testing.T) {
	for v := -100; v <= 100; v++ {
		z := FromInt(v)
		if z.Value() != v {
			t.Fatalf("FromInt(%d) reads as %d", v, z.Value())
		}
		if Succ(Pred(z)) != z || Pred(Succ(z)) != z {
			t.Fatalf("succ and pred are not inverse at %v", z)
		}
		if Succ(z).Value() != v+1 || Pred(z).Value() != v-1 {
			t.Fatalf("succ or pred is wrong at %v", z)
		}
	}
	if got := Pred(Pred(Int{KPos, 0})); got != (Int{KNeg, 0}) {
		t.Fatalf("pred(pred(pos(0))) = %v", got)
	}
}
