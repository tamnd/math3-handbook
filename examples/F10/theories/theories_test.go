package theories

import (
	"math/rand"
	"testing"
)

// nested is ∃y (R(x, y) ∧ (S(y) ∨ ∃z T(y, z))), the formula of the
// worked example in Section 10.3.
var nested = Ex("y", Conj(R("R", "x", "y"), Disj(R("S", "y"), Ex("z", R("T", "y", "z")))))

func TestNested(t *testing.T) {
	got := NormalForm(nested)
	want := []string{"∃y (R(x, y) ∧ S(y))", "∃y ∃z (R(x, y) ∧ T(y, z))"}
	if len(got) != len(want) {
		t.Fatalf("got %d disjuncts, want %d", len(got), len(want))
	}
	for i, r := range got {
		if r.String() != want[i] {
			t.Errorf("disjunct %d: got %s, want %s", i, r, want[i])
		}
	}
}

// TestNestedAll compares the nested formula with its normal form in
// every structure with at most two elements.
func TestNestedAll(t *testing.T) {
	nf := NormalForm(nested)
	for n := 0; n <= 2; n++ {
		bits := n + 2*n*n
		for code := 0; code < 1<<bits; code++ {
			s := Structure{Size: n, Rels: map[string]map[string]bool{"S": {}, "R": {}, "T": {}}}
			k := 0
			next := func() bool { k++; return code>>(k-1)&1 == 1 }
			for a := 0; a < n; a++ {
				s.Rels["S"][Key(a)] = next()
				for b := 0; b < n; b++ {
					s.Rels["R"][Key(a, b)] = next()
					s.Rels["T"][Key(a, b)] = next()
				}
			}
			for _, e := range envs([]string{"x"}, n) {
				if s.Eval(nested, e) != s.EvalNormal(nf, e) {
					t.Fatalf("size %d, structure %d, x = %d: the forms differ", n, code, e["x"])
				}
			}
		}
	}
}

func TestTopBottom(t *testing.T) {
	if n := len(NormalForm(T)); n != 1 {
		t.Errorf("⊤ has %d disjuncts, want 1", n)
	}
	if n := len(NormalForm(F)); n != 0 {
		t.Errorf("⊥ has %d disjuncts, want 0", n)
	}
	if n := len(NormalForm(Conj(R("S", "x"), F))); n != 0 {
		t.Errorf("S(x) ∧ ⊥ has %d disjuncts, want 0", n)
	}
}

// randFormula builds a random formula of depth at most d in the
// variables x, y, z.
func randFormula(r *rand.Rand, d int) Formula {
	vars := []string{"x", "y", "z"}
	v := func() string { return vars[r.Intn(3)] }
	k := r.Intn(7)
	if d == 0 {
		k = r.Intn(3)
	}
	switch k {
	case 0:
		return R("S", v())
	case 1:
		return R("R", v(), v())
	case 2:
		if r.Intn(4) == 0 {
			return []Formula{T, F}[r.Intn(2)]
		}
		return Eq(v(), v())
	case 3, 4:
		parts := make([]Formula, r.Intn(3))
		for i := range parts {
			parts[i] = randFormula(r, d-1)
		}
		if k == 3 {
			return Conj(parts...)
		}
		return Disj(parts...)
	}
	return Ex(v(), randFormula(r, d-1))
}

func randStructure(r *rand.Rand, n int) Structure {
	s := Structure{Size: n, Rels: map[string]map[string]bool{"S": {}, "R": {}}}
	for a := 0; a < n; a++ {
		s.Rels["S"][Key(a)] = r.Intn(2) == 0
		for b := 0; b < n; b++ {
			s.Rels["R"][Key(a, b)] = r.Intn(2) == 0
		}
	}
	return s
}

// envs lists all values of the variables in a structure of size n.
func envs(vars []string, n int) []map[string]int {
	out := []map[string]int{{}}
	for _, x := range vars {
		var next []map[string]int
		for _, e := range out {
			for a := 0; a < n; a++ {
				f := map[string]int{x: a}
				for k, w := range e {
					f[k] = w
				}
				next = append(next, f)
			}
		}
		out = next
	}
	return out
}

// TestRandom compares 3000 random formulas with their normal forms in
// random structures with 0 to 3 elements. A formula with a free variable
// has no values in the empty structure, so there only sentences count.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(10))
	for i := 0; i < 3000; i++ {
		f := randFormula(r, 4)
		nf := NormalForm(f)
		free := Free(f)
		for _, rg := range nf {
			for _, a := range rg.Atoms {
				if a.Kind != Atom {
					t.Fatalf("%s: a disjunct holds %s", f, a)
				}
			}
		}
		for n := 0; n <= 3; n++ {
			s := randStructure(r, n)
			for _, e := range envs(free, n) {
				if s.Eval(f, e) != s.EvalNormal(nf, e) {
					t.Fatalf("%s and its normal form differ in size %d at %v", f, n, e)
				}
			}
		}
	}
}

func TestShadow(t *testing.T) {
	f := Conj(Ex("y", Conj(Ex("y", R("R", "y", "y")), R("S", "y"))), R("S", "y"))
	got := NormalForm(f)
	if len(got) != 1 || got[0].String() != "∃y1 ∃y2 (R(y2, y2) ∧ S(y1) ∧ S(y))" {
		t.Errorf("got %v", got)
	}
}

func injective(u []int, n int) bool {
	seen := map[int]bool{}
	for _, x := range u {
		if x < 0 || x >= n || seen[x] {
			return false
		}
		seen[x] = true
	}
	return true
}

func equal(u, v []int) bool {
	if len(u) != len(v) {
		return false
	}
	for i := range u {
		if u[i] != v[i] {
			return false
		}
	}
	return true
}

func TestJoin(t *testing.T) {
	for c := 0; c <= 2; c++ {
		for d := c; d <= 3; d++ {
			for e := c; e <= 3; e++ {
				for _, i := range Injections(c, d) {
					for _, j := range Injections(c, e) {
						b, i2, j2 := Join(i, j, d, e)
						if b != d+e-c || !injective(i2, b) || !injective(j2, b) ||
							!equal(Compose(i2, i), Compose(j2, j)) {
							t.Fatalf("Join(%v, %v) = %d, %v, %v", i, j, b, i2, j2)
						}
					}
				}
			}
		}
	}
}

// TestPatterns checks that the orbits on pairs of injective tuples are
// the partial injections, when there are at least m + n points.
func TestPatterns(t *testing.T) {
	for m := 0; m <= 2; m++ {
		for n := 0; n <= 2; n++ {
			for N := m + n; N <= 5; N++ {
				if got, want := Orbits(m, n, N), Matchings(m, n); got != want {
					t.Errorf("Orbits(%d, %d, %d) = %d, want %d", m, n, N, got, want)
				}
			}
		}
	}
	if got := Orbits(2, 2, 3); got != 6 {
		t.Errorf("Orbits(2, 2, 3) = %d, want 6", got)
	}
	if Matchings(2, 2) != 7 || Matchings(3, 3) != 34 {
		t.Errorf("Matchings(2, 2) = %d, Matchings(3, 3) = %d", Matchings(2, 2), Matchings(3, 3))
	}
}

func increasing(u []int, n int) bool {
	for k := range u {
		if u[k] < 0 || u[k] >= n || (k > 0 && u[k-1] >= u[k]) {
			return false
		}
	}
	return true
}

func TestJoinOrder(t *testing.T) {
	for c := 0; c <= 3; c++ {
		for d := c; d <= 4; d++ {
			for e := c; e <= 4; e++ {
				for _, i := range Increasing(c, d) {
					for _, j := range Increasing(c, e) {
						b, i2, j2 := JoinOrder(i, j, d, e)
						if b != d+e-c || !increasing(i2, b) || !increasing(j2, b) ||
							!equal(Compose(i2, i), Compose(j2, j)) {
							t.Fatalf("JoinOrder(%v, %v) = %d, %v, %v", i, j, b, i2, j2)
						}
					}
				}
			}
		}
	}
}
