package primdec

import (
	"reflect"
	"slices"
	"testing"
)

// The ideals of A7, Chapter 4, in k[x, y, z] with x = x_0, y = x_1 and z = x_2.

// mono builds the monomial x^a y^b z^c from its exponents.
func mono(e ...int) Mono { return Mono(e) }

// equalIdeals reports whether two monomial ideals are equal.
func equalIdeals(I, J []Mono) bool { return Contains(I, J) && Contains(J, I) }

// checkDecomposition checks that comps is a minimal primary decomposition of I: the components meet in I, each has
// the radical it claims, the radicals are distinct, and no component can be left out.
func checkDecomposition(t *testing.T, name string, I []Mono, comps []Component) {
	t.Helper()
	all := comps[0].Gens
	for _, c := range comps[1:] {
		all = Intersect(all, c.Gens)
	}
	if !equalIdeals(all, I) {
		t.Errorf("%s: the components meet in %v, not in I", name, all)
	}
	for j, c := range comps {
		S, ok := PrimeOf(Radical(c.Gens))
		if !ok || !slices.Equal(S, c.Prime) {
			t.Errorf("%s: the component %v has radical %v, not the prime %v", name, c.Gens, Radical(c.Gens), c.Prime)
		}
		for k, d := range comps {
			if k != j && slices.Equal(c.Prime, d.Prime) {
				t.Errorf("%s: two components have the radical %v", name, c.Prime)
			}
		}
		var rest []Mono
		for k, d := range comps {
			if k == j {
				continue
			}
			if rest == nil {
				rest = d.Gens
			} else {
				rest = Intersect(rest, d.Gens)
			}
		}
		if rest != nil && Contains(c.Gens, rest) {
			t.Errorf("%s: the component %v can be left out", name, c.Gens)
		}
	}
}

// colonPrimes returns the primes among the ideals rad(I : m), for the monomials m whose exponents are at most those
// of the least common multiple of the generators. This is the list of the first uniqueness theorem, Section 4.3.
func colonPrimes(I []Mono) [][]int {
	top := make(Mono, len(I[0]))
	for _, g := range I {
		for i, e := range g {
			top[i] = max(top[i], e)
		}
	}
	var found [][]int
	m := make(Mono, len(top))
	for {
		if S, ok := PrimeOf(Radical(Colon(I, m))); ok && !slices.ContainsFunc(found, func(T []int) bool { return slices.Equal(S, T) }) {
			found = append(found, S)
		}
		i := 0
		for i < len(m) && m[i] == top[i] {
			m[i] = 0
			i++
		}
		if i == len(m) {
			break
		}
		m[i]++
	}
	slices.SortFunc(found, func(a, b []int) int {
		if len(a) != len(b) {
			return len(a) - len(b)
		}
		return slices.Compare(a, b)
	})
	return found
}

func TestDecompose(t *testing.T) {
	cases := []struct {
		name  string
		I     []Mono
		comps []Component
		ass   []Prime
	}{
		{ // Section 4.1: (x^2, xy) = (x) ∩ (x^2, y), with the embedded prime (x, y)
			"(x^2, xy)",
			[]Mono{mono(2, 0), mono(1, 1)},
			[]Component{{[]int{0}, []Mono{mono(1, 0)}}, {[]int{0, 1}, []Mono{mono(2, 0), mono(0, 1)}}},
			[]Prime{{[]int{0}, false}, {[]int{0, 1}, true}},
		},
		{ // Section 4.7: the three coordinate axes
			"(xy, xz, yz)",
			[]Mono{mono(1, 1, 0), mono(1, 0, 1), mono(0, 1, 1)},
			[]Component{
				{[]int{0, 1}, []Mono{mono(1, 0, 0), mono(0, 1, 0)}},
				{[]int{0, 2}, []Mono{mono(1, 0, 0), mono(0, 0, 1)}},
				{[]int{1, 2}, []Mono{mono(0, 1, 0), mono(0, 0, 1)}},
			},
			[]Prime{{[]int{0, 1}, false}, {[]int{0, 2}, false}, {[]int{1, 2}, false}},
		},
		{ // exr:pdec-staircase: the ideal is primary, with one component
			"(x^2, xy, y^3)",
			[]Mono{mono(2, 0), mono(1, 1), mono(0, 3)},
			[]Component{{[]int{0, 1}, []Mono{mono(2, 0), mono(1, 1), mono(0, 3)}}},
			[]Prime{{[]int{0, 1}, false}},
		},
		{ // exr:pdec-compute: (x, z)^2 ∩ (x^3, x^2 y, y^2, z^2)
			"(x^3, x^2y, xy^2z, z^2)",
			[]Mono{mono(3, 0, 0), mono(2, 1, 0), mono(1, 2, 1), mono(0, 0, 2)},
			[]Component{
				{[]int{0, 2}, []Mono{mono(2, 0, 0), mono(1, 0, 1), mono(0, 0, 2)}},
				{[]int{0, 1, 2}, []Mono{mono(3, 0, 0), mono(2, 1, 0), mono(0, 2, 0), mono(0, 0, 2)}},
			},
			[]Prime{{[]int{0, 2}, false}, {[]int{0, 1, 2}, true}},
		},
	}
	for _, c := range cases {
		comps := Decompose(c.I)
		checkDecomposition(t, c.name, c.I, comps)
		if len(comps) != len(c.comps) {
			t.Errorf("%s: got %v, want %v", c.name, comps, c.comps)
			continue
		}
		for j := range comps {
			if !slices.Equal(comps[j].Prime, c.comps[j].Prime) || !equalIdeals(comps[j].Gens, c.comps[j].Gens) {
				t.Errorf("%s: component %d is %v, want %v", c.name, j, comps[j], c.comps[j])
			}
		}
		if got := Associated(c.I); !reflect.DeepEqual(got, c.ass) {
			t.Errorf("%s: Ass = %v, want %v", c.name, got, c.ass)
		}
		var vars [][]int
		for _, p := range c.ass {
			vars = append(vars, p.Vars)
		}
		if got := colonPrimes(c.I); !reflect.DeepEqual(got, vars) {
			t.Errorf("%s: the primes among rad(I : m) are %v, want %v", c.name, got, vars)
		}
	}
}

func TestIrreducible(t *testing.T) {
	// exr:pdec-staircase: (x^2, xy, y^3) = (x, y^3) ∩ (x^2, y), two pieces with the same radical
	got := Irreducible([]Mono{mono(2, 0), mono(1, 1), mono(0, 3)})
	want := [][]Mono{{mono(2, 0), mono(0, 1)}, {mono(1, 0), mono(0, 3)}}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("the pieces of (x^2, xy, y^3) are %v, want %v", got, want)
	}
	// Section 4.7: the tree of (xy, xz, yz) has four leaves, and (x, y) appears twice
	if got := Irreducible([]Mono{mono(1, 1, 0), mono(1, 0, 1), mono(0, 1, 1)}); len(got) != 3 {
		t.Errorf("(xy, xz, yz) has the pieces %v, want three", got)
	}
}

func TestColon(t *testing.T) {
	I := []Mono{mono(2, 0), mono(1, 1)} // Section 4.3: the quotients of (x^2, xy)
	cases := []struct {
		m    Mono
		want []Mono
	}{
		{mono(0, 0), I}, // (I : 1) = I
		{mono(1, 0), []Mono{mono(1, 0), mono(0, 1)}}, // (I : x) = (x, y)
		{mono(0, 1), []Mono{mono(1, 0)}},             // (I : y) = (x)
		{mono(0, 3), []Mono{mono(1, 0)}},             // (I : y^3) = (x)
		{mono(1, 1), []Mono{mono(0, 0)}},             // xy lies in I, so (I : xy) = (1)
		{mono(2, 0), []Mono{mono(0, 0)}},
	}
	for _, c := range cases {
		if got := Colon(I, c.m); !equalIdeals(got, c.want) {
			t.Errorf("(I : %v) = %v, want %v", c.m, got, c.want)
		}
	}
}
