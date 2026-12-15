package fol

import (
	"slices"
	"testing"
)

// The structures of F2, Chapter 5.

// Arith is the language {0, 1, +, ·, <} of the integers modulo 5 (Section sec:fol-structures).
var Arith = &Language{Funcs: map[string]int{"0": 0, "1": 0, "S": 1, "+": 2, "·": 2}, Rels: map[string]int{"<": 2}}

// Z5 is the structure of the integers modulo 5, with S as adding 1 and < as the order of 0 < 1 < 2 < 3 < 4.
var Z5 = &Structure{N: 5,
	Funcs: map[string]func([]int) int{
		"0": func([]int) int { return 0 },
		"1": func([]int) int { return 1 },
		"S": func(a []int) int { return (a[0] + 1) % 5 },
		"+": func(a []int) int { return (a[0] + a[1]) % 5 },
		"·": func(a []int) int { return a[0] * a[1] % 5 },
	},
	Rels: map[string]func([]int) bool{"<": func(a []int) bool { return a[0] < a[1] }},
}

// Tables is the language {c, f, R} of the structure given by tables, and Four is that structure (Figure
// fig:fol-structure-tables).
var Tables = &Language{Funcs: map[string]int{"c": 0, "f": 1}, Rels: map[string]int{"R": 2}}

var fourF = []int{1, 2, 3, 1}
var fourR = [][2]int{{0, 1}, {0, 3}, {1, 2}, {2, 2}, {2, 3}, {3, 1}}

var Four = &Structure{N: 4, Names: []string{"0", "1", "2", "3"},
	Funcs: map[string]func([]int) int{
		"c": func([]int) int { return 0 },
		"f": func(a []int) int { return fourF[a[0]] },
	},
	Rels: map[string]func([]int) bool{"R": func(a []int) bool { return slices.Contains(fourR, [2]int{a[0], a[1]}) }},
}

// Graph is the language {E}, and Digraph is the structure of Figure fig:fol-digraph-structure: the arrows a → b → c →
// a and d → a.
var Graph = &Language{Rels: map[string]int{"E": 2}}

var digraphE = [][2]int{{0, 1}, {1, 2}, {2, 0}, {3, 0}}

var Digraph = &Structure{N: 4, Names: []string{"a", "b", "c", "d"},
	Rels: map[string]func([]int) bool{"E": func(a []int) bool { return slices.Contains(digraphE, [2]int{a[0], a[1]}) }},
}

// Order is the language {<}, and Chain4 is the order 0 < 1 < 2 < 3.
var Order = &Language{Rels: map[string]int{"<": 2}}

var Chain4 = &Structure{N: 4, Rels: map[string]func([]int) bool{"<": func(a []int) bool { return a[0] < a[1] }}}

func TestRoundTrip(t *testing.T) {
	cases := []struct {
		lang *Language
		in   string
		out  string
	}{
		{Arith, "∀x ∃y (x < y)", "∀x ∃y (x < y)"},
		{Arith, "(x + S(0)) · y = y", "(x + S(0)) · y = y"},
		{Arith, "x + y · z = (x + y) · z", "x + (y · z) = (x + y) · z"},
		{Arith, "∀x (¬(x = 0) → ∃y x · y = 1)", "∀x (¬(x = 0) → ∃y (x · y = 1))"},
		{Tables, "∀x R(x, f(x))", "∀x R(x, f(x))"},
		{Tables, "(∀x R(x, y) → ∃y R(x, y))", "(∀x R(x, y) → ∃y R(x, y))"},
		{Graph, "∀x ∀y (E(x, y) → ¬E(y, x))", "∀x ∀y (E(x, y) → ¬E(y, x))"},
		{Order, "x < y ∧ y < z", "(x < y ∧ y < z)"},
	}
	for _, c := range cases {
		f, err := c.lang.Parse(c.in)
		if err != nil {
			t.Fatalf("%s: %v", c.in, err)
		}
		if f.String() != c.out {
			t.Errorf("%s printed as %s, want %s", c.in, f, c.out)
		}
		g := c.lang.MustParse(f.String())
		if !Equal(f, g) {
			t.Errorf("%s does not read back as itself", f)
		}
	}
	for _, bad := range []string{"∀x", "x <", "R(x)", "∀c R(c, c)", "(x < y ∧)", "P(x)", "x + y"} {
		if _, err := Tables.Parse(bad); err == nil {
			t.Errorf("%q was read as a formula", bad)
		}
	}
}

func TestTermTree(t *testing.T) {
	term := Arith.MustParseTerm("(x + S(0)) · y")
	if term.Fun != "·" || term.Args[0].Fun != "+" || term.Args[0].Args[1].Fun != "S" {
		t.Errorf("wrong tree for %s", term)
	}
	// with x = 2 and y = 3: (2 + 1) · 3 = 9, which is 4 modulo 5
	if v := Z5.Value(term, Assignment{"x": 2, "y": 3}); v != 4 {
		t.Errorf("value %d, want 4", v)
	}
	if got := term.Vars(); !slices.Equal(got, []string{"x", "y"}) {
		t.Errorf("variables %v", got)
	}
}

func TestFreeVars(t *testing.T) {
	cases := map[string][]string{
		"(∀x R(x, y) → ∃y R(x, y))":           {"y", "x"},
		"∀x ∃y R(x, y)":                       {},
		"(R(x, c) ∧ ∃x R(f(x), x))":           {"x"},
		"∀y (R(x, y) ∨ ∃x (R(x, z) ∧ x = y))": {"x", "z"},
	}
	for in, want := range cases {
		f := Tables.MustParse(in)
		if got := f.FreeVars(); !slices.Equal(got, want) && !(len(got) == 0 && len(want) == 0) {
			t.Errorf("FV(%s) = %v, want %v", in, got, want)
		}
	}
}

func check(t *testing.T, m *Structure, lang *Language, want map[string]bool) {
	t.Helper()
	for in, w := range want {
		if got := m.True(lang.MustParse(in)); got != w {
			t.Errorf("%s: got %v, want %v", in, got, w)
		}
	}
}

func TestZ5(t *testing.T) {
	check(t, Z5, Arith, map[string]bool{
		"∀x ∃y (x + y = 0)":                   true,
		"∀x (¬(x = 0) → ∃y (x · y = 1))":      true,
		"∀x ∃y (y · y = x)":                   false,
		"∃x (x · x = 1 + 1 + 1 + 1)":          true,
		"∀x (x + x + x + x + x = 0)":          true,
		"∀x ∃y (x < y)":                       false,
		"∀x ∀y (x · y = 0 → (x = 0 ∨ y = 0))": true,
	})
}

func TestFour(t *testing.T) {
	check(t, Four, Tables, map[string]bool{
		"∀x ¬(f(x) = c)":             true,
		"∀x ∃y (f(y) = x)":           false,
		"∀x R(x, f(x))":              true,
		"∃x R(x, x)":                 true,
		"∃x ∀y ¬R(y, x)":             true,
		"∀x (¬(x = c) → ∃y R(y, x))": true,
		"f(c) = f(f(f(f(c))))":       true,
		"∀x ∀y (R(x, y) → R(y, x))":  false,
		"∀x ∃y (R(x, y) ∧ ¬(y = x))": true,
	})
	if v := Four.Value(Tables.MustParseTerm("f(f(c))"), Assignment{}); v != 2 {
		t.Errorf("f(f(c)) = %d, want 2", v)
	}
}

func TestDigraph(t *testing.T) {
	check(t, Digraph, Graph, map[string]bool{
		"∀x ∃y E(x, y)":                            true,
		"∀y ∃x E(x, y)":                            false,
		"∀x ¬E(x, x)":                              true,
		"∀x ∀y (E(x, y) → ¬E(y, x))":               true,
		"∃x ∀y ¬E(y, x)":                           true,
		"∀x ∀y ∀z ((E(x, y) ∧ E(y, z)) → E(z, x))": false,
	})
	// the sentence ∀x ∀y ∀z ((E(x, y) ∧ E(y, z)) → E(z, x)) fails at x = d, y = a, z = b
	f := Graph.MustParse("((E(x, y) ∧ E(y, z)) → E(z, x))")
	if Digraph.Sat(f, Assignment{"x": 3, "y": 0, "z": 1}) {
		t.Errorf("the triangle condition holds at d, a, b")
	}
}

func TestChain(t *testing.T) {
	check(t, Chain4, Order, map[string]bool{
		"∀x ∃y (x < y)":                      false,
		"∃x ∀y ¬(y < x)":                     true,
		"∀x ∀y (x < y → ∃z (x < z ∧ z < y))": false,
	})
}

func TestAtLeast(t *testing.T) {
	for n := 0; n <= 5; n++ {
		for size := 1; size <= 5; size++ {
			m := &Structure{N: size}
			if got := m.True(AtLeast(n)); got != (size >= n) {
				t.Errorf("AtLeast(%d) in %d elements: %v", n, size, got)
			}
			if got := m.True(Exactly(n)); got != (size == n) {
				t.Errorf("Exactly(%d) in %d elements: %v", n, size, got)
			}
		}
	}
	if s := AtLeast(3).String(); s != "∃x1 ∃x2 ∃x3 ((¬(x1 = x2) ∧ ¬(x1 = x3)) ∧ ¬(x2 = x3))" {
		t.Errorf("AtLeast(3) = %s", s)
	}
}

// The axioms of a strict total order, a partial order and an equivalence relation, each as one sentence.
var (
	strictTotal = Order.MustParse("((∀x ¬(x < x) ∧ ∀x ∀y ((x < y ∨ x = y) ∨ y < x)) ∧ ∀x ∀y ∀z ((x < y ∧ y < z) → x < z))")
	partial     = Order.MustParse("((∀x x < x ∧ ∀x ∀y ((x < y ∧ y < x) → x = y)) ∧ ∀x ∀y ∀z ((x < y ∧ y < z) → x < z))")
	equivalence = Order.MustParse("((∀x x < x ∧ ∀x ∀y (x < y → y < x)) ∧ ∀x ∀y ∀z ((x < y ∧ y < z) → x < z))")
)

func TestCountModels(t *testing.T) {
	cases := []struct {
		name string
		f    *Formula
		want []int // for n = 1, 2, 3, 4
	}{
		{"strict total order", strictTotal, []int{1, 2, 6, 24}},
		{"partial order", partial, []int{1, 3, 19, 219}},
		{"equivalence relation", equivalence, []int{1, 2, 5, 15}},
	}
	for _, c := range cases {
		for n := 1; n <= 4; n++ {
			if got := CountModels(c.f, "<", n); got != c.want[n-1] {
				t.Errorf("%s on %d elements: %d models, want %d", c.name, n, got, c.want[n-1])
			}
		}
	}
	// On 5 elements a strict total order has no pair (a, a), so it is enough to try the 2^20 relations with an empty
	// diagonal: their masks have the bit a·5 + a equal to 0 for each a.
	var mask uint64
	m := &Structure{N: 5, Rels: map[string]func([]int) bool{
		"<": func(a []int) bool { return mask>>(a[0]*5+a[1])&1 == 1 },
	}}
	count := 0
	for off := uint64(0); off < 1<<20; off++ {
		mask = 0
		for bit, k := 0, 0; bit < 25; bit++ {
			if bit%6 != 0 { // bit a·5 + b with a ≠ b
				mask |= (off >> k & 1) << bit
				k++
			}
		}
		if m.Sat(strictTotal, Assignment{}) {
			count++
		}
	}
	if count != 120 {
		t.Errorf("strict total orders on 5 elements: %d, want 120", count)
	}
}

// canonical is the least mask of a relation isomorphic to the relation of mask on n elements.
func canonical(mask uint64, n int) uint64 {
	perm := make([]int, n)
	for i := range perm {
		perm[i] = i
	}
	best := mask
	var try func(k int)
	try = func(k int) {
		if k == n {
			var m uint64
			for a := 0; a < n; a++ {
				for b := 0; b < n; b++ {
					if mask>>(a*n+b)&1 == 1 {
						m |= 1 << (perm[a]*n + perm[b])
					}
				}
			}
			best = min(best, m)
			return
		}
		for i := k; i < n; i++ {
			perm[k], perm[i] = perm[i], perm[k]
			try(k + 1)
			perm[k], perm[i] = perm[i], perm[k]
		}
	}
	try(0)
	return best
}

func TestIsomorphismTypes(t *testing.T) {
	for n, want := range map[int]int{1: 2, 2: 10, 3: 104} {
		seen := map[uint64]bool{}
		for mask := uint64(0); mask < 1<<(n*n); mask++ {
			seen[canonical(mask, n)] = true
		}
		if len(seen) != want {
			t.Errorf("binary relations on %d elements up to isomorphism: %d, want %d", n, len(seen), want)
		}
	}
}

// image is the structure that the bijection h carries Four to: h(c), h∘f∘h⁻¹ and the image of R.
func image(h []int) *Structure {
	inv := make([]int, len(h))
	for a, b := range h {
		inv[b] = a
	}
	return &Structure{N: 4,
		Funcs: map[string]func([]int) int{
			"c": func([]int) int { return h[0] },
			"f": func(a []int) int { return h[fourF[inv[a[0]]]] },
		},
		Rels: map[string]func([]int) bool{"R": func(a []int) bool {
			return slices.Contains(fourR, [2]int{inv[a[0]], inv[a[1]]})
		}},
	}
}

func TestIsomorphismInvariance(t *testing.T) {
	h := []int{2, 0, 3, 1}
	b := image(h)
	formulas := []string{"∀x ∃y (f(y) = x)", "∃x R(x, x)", "R(x, f(y))", "∃y (R(x, y) ∧ R(y, x))", "f(x) = c", "∀z (R(z, x) → R(x, f(z)))"}
	for _, in := range formulas {
		f := Tables.MustParse(in)
		for x := 0; x < 4; x++ {
			for y := 0; y < 4; y++ {
				s := Assignment{"x": x, "y": y}
				hs := Assignment{"x": h[x], "y": h[y]}
				if Four.Sat(f, s) != b.Sat(f, hs) {
					t.Errorf("%s at x = %d, y = %d: the two structures disagree", in, x, y)
				}
			}
		}
	}
}

func TestCapture(t *testing.T) {
	f := Arith.MustParse("∃y (x < y)")
	y := V("y")
	if Substitutable(f, "x", y) {
		t.Errorf("y is substitutable for x in %s", f)
	}
	if got := SubstNaive(f, "x", y).String(); got != "∃y (y < y)" {
		t.Errorf("naive substitution gives %s", got)
	}
	if got := Subst(f, "x", y).String(); got != "∃z (y < z)" {
		t.Errorf("substitution with renaming gives %s", got)
	}
	if !Substitutable(f, "x", Arith.MustParseTerm("z + 1")) {
		t.Errorf("z + 1 is not substitutable for x in %s", f)
	}
}

// TestSubstitutionLemma checks Theorem thm:fol-substitution in Z5 for all assignments to x, y and z: f[t/x] holds
// under s exactly when f holds under s(x | value of t).
func TestSubstitutionLemma(t *testing.T) {
	formulas := []string{
		"∃y (x < y)",
		"∀y (x + y = y → x = 0)",
		"(∃y (y · y = x) ∧ ∀x (x = x))",
		"∀z ∃y (x · y = z + 1)",
		"(x < S(y) ∨ ∃x (x = y))",
		"∀y (y < x → ∃z (y < z ∧ z < x))",
	}
	terms := []string{"y", "y + 1", "x · y", "z", "S(S(z))", "x + z"}
	for _, in := range formulas {
		f := Arith.MustParse(in)
		for _, tin := range terms {
			term := Arith.MustParseTerm(tin)
			g := Subst(f, "x", term)
			if Substitutable(f, "x", term) && !Equal(g, SubstNaive(f, "x", term)) {
				t.Errorf("%s[%s/x]: renaming changed a substitutable case", f, term)
			}
			for x := 0; x < 5; x++ {
				for y := 0; y < 5; y++ {
					for z := 0; z < 5; z++ {
						s := Assignment{"x": x, "y": y, "z": z}
						s2 := Assignment{"x": Z5.Value(term, s), "y": y, "z": z}
						if Z5.Sat(g, s) != Z5.Sat(f, s2) {
							t.Errorf("%s with x, y, z = %d, %d, %d: the lemma fails", g, x, y, z)
						}
					}
				}
			}
		}
	}
}

func TestQuantifierDepth(t *testing.T) {
	if d := Arith.MustParse("(∀x ∃y (x < y) ∧ ∃z (z = z))").QuantifierDepth(); d != 2 {
		t.Errorf("depth %d, want 2", d)
	}
}
