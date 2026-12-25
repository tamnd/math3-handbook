package boolean

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/F9/names"
)

// The algebra with four elements 0, a, b, 1.
var four = Algebra{2}

const (
	a   = uint64(1)
	b   = uint64(2)
	one = uint64(3)
)

var (
	empty Name
	unit  = Name{{empty, one}} // the name of 1 = {0}
	sigma = Name{{empty, a}}
	tau   = Name{{empty, one}, {unit, b}}
)

func want(t *testing.T, what string, got, want uint64) {
	t.Helper()
	if got != want {
		t.Errorf("%s has the value %d, want %d", what, got, want)
	}
}

// The worked example of Section 12.4.
func TestWorkedExample(t *testing.T) {
	want(t, "sigma = 0", four.Eq(sigma, empty), b)
	want(t, "sigma = 1", four.Eq(sigma, unit), a)
	want(t, "0 = 1", four.Eq(empty, unit), 0)
	want(t, "sigma in tau", four.In(sigma, tau), b)
	want(t, "sigma = sigma", four.Eq(sigma, sigma), one)
	want(t, "tau = 1", four.Eq(tau, unit), a)
	want(t, "0 in sigma", four.In(empty, sigma), a)
	want(t, "0 in tau", four.In(empty, tau), one)
	want(t, "1 in tau", four.In(unit, tau), b)
}

// The example of the axiom of comprehension in Section 12.5: the elements of tau that are not sigma.
func TestSeparate(t *testing.T) {
	differs := func(x Name) uint64 { return four.Not(four.Eq(x, sigma)) }
	rho := four.Separate(tau, differs)
	if len(rho) != 2 || rho[0].Val != a || rho[1].Val != b {
		t.Errorf("the name of the subset is %v", rho)
	}
	for _, x := range four.Trees(2) {
		want(t, "x in rho", four.In(x, rho), four.In(x, tau)&differs(x))
	}
	want(t, "sigma in rho", four.In(sigma, rho), 0)
}

// The eight names of Section 5.1: the entries (0, p) for p in a set of conditions 1, a, b.
func eight() []Name {
	var list []Name
	for s := 0; s < 8; s++ {
		var t Name
		for i, v := range []uint64{one, a, b} {
			if s>>i&1 == 1 {
				t = append(t, Entry{empty, v})
			}
		}
		list = append(list, t)
	}
	return list
}

func laws(t *testing.T, list []Name) {
	t.Helper()
	for _, x := range list {
		want(t, "x = x", four.Eq(x, x), one)
		for _, y := range list {
			want(t, "symmetry", four.Eq(x, y), four.Eq(y, x))
			for _, z := range list {
				if four.Eq(x, y)&four.Eq(y, z)&^four.Eq(x, z) != 0 {
					t.Fatal("transitivity fails")
				}
				if four.Eq(x, y)&four.In(x, z)&^four.In(y, z) != 0 || four.Eq(x, y)&four.In(z, x)&^four.In(z, y) != 0 {
					t.Fatal("a law of substitution fails")
				}
			}
		}
	}
}

func TestLaws(t *testing.T) {
	laws(t, eight())
	if list := four.Trees(1); len(list) != 4 {
		t.Errorf("%d names of depth at most 1", len(list))
	}
	var some []Name
	for i, x := range four.Trees(2) {
		if i%4 == 0 {
			some = append(some, x)
		}
	}
	laws(t, some)
}

// The exercise on the eight names: how many of the 64 pairs have each value.
func TestEight(t *testing.T) {
	count := map[uint64]int{}
	for _, x := range eight() {
		for _, y := range eight() {
			count[four.Eq(x, y)]++
		}
	}
	if count[0] != 12 || count[a] != 12 || count[b] != 12 || count[one] != 28 {
		t.Errorf("counts %v", count)
	}
}

// The table of the compute exercise.
func TestTable(t *testing.T) {
	list := four.Trees(2)
	if len(list) != 256 {
		t.Fatalf("%d names of depth at most 2", len(list))
	}
	count := map[uint64]int{}
	var classes []Name
	size := map[int]int{}
	for _, x := range list {
		for _, y := range list {
			count[four.Eq(x, y)]++
		}
		found := -1
		for i, y := range classes {
			if four.Eq(x, y) == one {
				found = i
			}
		}
		if found < 0 {
			found = len(classes)
			classes = append(classes, x)
		}
		size[found]++
	}
	t.Log(count, len(classes), size)
	if len(classes) != 16 {
		t.Errorf("%d classes", len(classes))
	}
	if count[0] != 24336 || count[a] != 15600 || count[b] != 15600 || count[one] != 10000 {
		t.Errorf("counts %v", count)
	}
}

// The union of a name.
func TestUnion(t *testing.T) {
	list := four.Trees(2)
	for _, y := range list {
		u := four.Union(y)
		for _, x := range four.Trees(1) {
			inside := four.Some(y, func(z Name) uint64 { return four.In(x, z) })
			want(t, "x in union", four.In(x, u), inside)
		}
	}
}

// For each generic filter, that is for each atom, the values agree with the evaluation of names in Section 5.9, and
// p forces f exactly if the element of p is below the value of f.
func TestAgreement(t *testing.T) {
	P := names.NewPoset([]string{"1", "a", "b", "a1", "a2"}, []int{0, 0, 0, 1, 1})
	filters := P.GenericFilters()
	B := Algebra{len(filters)}
	if B.Atoms != 3 {
		t.Fatalf("%d atoms", B.Atoms)
	}
	var none names.Name
	list := []names.Name{none, names.Check(1), names.Check(2), names.Check(3)}
	for p := range P.Below {
		list = append(list, names.Name{{Name: none, Cond: p}})
		for q := range P.Below {
			list = append(list, names.Name{{Name: none, Cond: p}, {Name: names.Name{{Name: none, Cond: q}}, Cond: 0}})
			list = append(list, names.Name{{Name: names.Name{{Name: none, Cond: p}}, Cond: q}})
		}
	}
	check := func(f names.Formula) {
		value := B.Of(P, f)
		// The minimal conditions are b, a1, a2 in this order, as the filters.
		for i, filter := range filters {
			if names.True(f, filter) != (value>>i&1 == 1) {
				t.Fatalf("different truth at the atom %d", i)
			}
		}
		join := uint64(0)
		for p := range P.Below {
			if P.Forces(p, f) != (Regular(P, p)&^value == 0) {
				t.Fatalf("different forcing at the condition %s", P.Labels[p])
			}
			if P.Forces(p, f) {
				join |= Regular(P, p)
			}
		}
		if join != value {
			t.Fatal("the value is not the join of the conditions that force")
		}
	}
	for _, x := range list {
		for _, y := range list {
			check(names.Eq{A: x, B: y})
			check(names.In{A: x, B: y})
			check(names.All{T: x, Body: func(z names.Name) names.Formula { return names.Not{F: names.In{A: z, B: y}} }})
			check(names.Some(x, func(z names.Name) names.Formula {
				return names.Or(names.Eq{A: z, B: y}, names.In{A: z, B: y})
			}))
		}
	}
}
