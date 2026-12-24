package names

import "testing"

// three is the poset 1, a, b of Section 5.1; five is the poset 1, a, b, a1, a2 of Section 5.9.
func three() *Poset { return NewPoset([]string{"1", "a", "b"}, []int{0, 0, 0}) }
func five() *Poset {
	return NewPoset([]string{"1", "a", "b", "a1", "a2"}, []int{0, 0, 0, 1, 1})
}

var empty = Name{}

// Every finite set of conditions that is a filter and meets all dense sets is in the list, and nothing else is.
func TestGenericFilters(t *testing.T) {
	for _, P := range []*Poset{three(), five()} {
		n := len(P.Below)
		var dense []uint64
		for d := uint64(0); d < 1<<n; d++ {
			ok := true
			for p := range n {
				ok = ok && d&P.Below[p] != 0
			}
			if ok {
				dense = append(dense, d)
			}
		}
		want := map[uint64]bool{}
		for g := uint64(0); g < 1<<n; g++ {
			ok := g&1 == 1
			for p := range n {
				for q := range n {
					if g>>p&1 == 1 && P.Le(p, q) && g>>q&1 == 0 {
						ok = false
					}
					if g>>p&1 == 1 && g>>q&1 == 1 && g&P.Below[p]&P.Below[q] == 0 {
						ok = false
					}
				}
			}
			for _, d := range dense {
				ok = ok && g&d != 0
			}
			if ok {
				want[g] = true
			}
		}
		got := P.GenericFilters()
		if len(got) != len(want) {
			t.Fatalf("%d filters, want %d", len(got), len(want))
		}
		for _, g := range got {
			if !want[g] {
				t.Errorf("%b is not generic", g)
			}
		}
	}
	if g := three().GenericFilters(); len(g) != 2 || g[0] != 0b011 || g[1] != 0b101 {
		t.Errorf("filters of three conditions: %b", g)
	}
	if g := five().GenericFilters(); len(g) != 3 {
		t.Errorf("%d filters of five conditions, want 3", len(g))
	}
}

// The table of Section 5.1: the eight names over the empty name.
func TestEightNames(t *testing.T) {
	want := map[uint64][2]uint64{0b000: {0, 0}, 0b010: {1, 0}, 0b100: {0, 1}}
	ga, gb := three().GenericFilters()[0], three().GenericFilters()[1]
	count := map[[2]uint64]int{}
	for s := uint64(0); s < 8; s++ {
		var n Name
		for p := range 3 {
			if s>>p&1 == 1 {
				n = append(n, Entry{empty, p})
			}
		}
		w, ok := want[s]
		if !ok {
			w = [2]uint64{1, 1}
		}
		got := [2]uint64{n.Value(ga), n.Value(gb)}
		count[got]++
		if got != w || n.Level() > 1 {
			t.Errorf("name %03b: values %v, want %v", s, got, w)
		}
	}
	if count[[2]uint64{0, 0}] != 1 || count[[2]uint64{1, 0}] != 1 || count[[2]uint64{0, 1}] != 1 || count[[2]uint64{1, 1}] != 5 {
		t.Errorf("counts %v", count)
	}
}

// The name rho of the example in Section 5.2 has the value 2 (code 3) for both filters.
func TestLevelTwo(t *testing.T) {
	rho := Name{{Name{{empty, 1}}, 0}, {empty, 1}, {Name{{empty, 0}}, 2}}
	for _, g := range three().GenericFilters() {
		if rho.Value(g) != 3 || Check(3).Value(g) != 3 || rho.Level() != 2 {
			t.Errorf("filter %b: value %d", g, rho.Value(g))
		}
	}
	if !three().Forces(0, Eq{rho, Check(3)}) {
		t.Error("1 does not force rho = 2")
	}
	for x := range uint64(1 << 16) {
		if x%97 == 0 && Check(x).Value(1) != x {
			t.Fatalf("the canonical name of the code %d has another value", x)
		}
	}
}

// The compute exercise: the pairs of values of the 2^24 names of level at most 2 over {1, a, b}. The names are the
// sets of 8 * 3 entries, and the values are found entry by entry.
func TestBehavioursLevelTwo(t *testing.T) {
	ga, gb := three().GenericFilters()[0], three().GenericFilters()[1]
	count := map[[2]uint64]int{{0, 0}: 1}
	for s := uint64(0); s < 8; s++ {
		var n Name
		for p := range 3 {
			if s>>p&1 == 1 {
				n = append(n, Entry{empty, p})
			}
		}
		for p := range 3 {
			one := Name{{n, p}}
			next := map[[2]uint64]int{}
			for v, c := range count {
				next[v] += c
				next[[2]uint64{v[0] | one.Value(ga), v[1] | one.Value(gb)}] += c
			}
			count = next
		}
	}
	sum := 0
	for _, c := range count {
		sum += c
	}
	if len(count) != 16 || sum != 1<<24 || count[[2]uint64{0, 0}] != 1 {
		t.Errorf("%d pairs of values, %d names, %d with two empty values", len(count), sum, count[[2]uint64{0, 0}])
	}
	if c := count[[2]uint64{3, 3}]; c != wantTwoTwo {
		t.Errorf("%d names have the value 2 for both filters, want %d", c, wantTwoTwo)
	}
}

const wantTwoTwo = 14804377

// The table of Section 5.9.
func TestTable(t *testing.T) {
	P := five()
	tau := Name{{empty, 3}, {Check(1), 2}}
	isEmpty, has := Eq{tau, empty}, In{empty, tau}
	for i, c := range []struct {
		f    Formula
		want uint64
	}{
		{isEmpty, 1 << 4},
		{has, 1 << 3},
		{In{Check(1), tau}, 1 << 2},
		{Not{isEmpty}, 1<<2 | 1<<3},
		{Or(isEmpty, has), 1<<1 | 1<<3 | 1<<4},
		{Some(tau, func(x Name) Formula { return Eq{x, empty} }), 1 << 3},
		{All{tau, func(x Name) Formula { return Eq{x, empty} }}, 1<<1 | 1<<3 | 1<<4},
	} {
		if got := P.ForcedBy(c.f); got != c.want {
			t.Errorf("row %d: %05b, want %05b", i+1, got, c.want)
		}
	}
}

// statements gives the list of bounded statements for the test of the forcing theorem.
func statements() []Formula {
	one := Check(1)
	a, a1 := Name{{empty, 1}}, Name{{empty, 3}}
	names := []Name{empty, one, a, a1, {{empty, 3}, {one, 2}}, {{a, 0}, {empty, 1}, {one, 2}}, {{a1, 1}, {empty, 2}}, Check(3)}
	var atoms, list []Formula
	for _, x := range names {
		for _, y := range names {
			atoms = append(atoms, Eq{x, y}, In{x, y})
		}
	}
	list = append(list, atoms...)
	for i, f := range atoms {
		list = append(list, Not{f})
		if i%3 == 0 {
			for _, g := range atoms[:i] {
				list = append(list, Or(f, g))
			}
		}
	}
	for _, x := range names {
		transitive := All{x, func(y Name) Formula { return All{y, func(z Name) Formula { return In{z, x} }} }}
		list = append(list, transitive, Not{transitive})
		for _, y := range names {
			list = append(list,
				All{x, func(z Name) Formula { return In{z, y} }},
				Some(x, func(z Name) Formula { return And{In{z, y}, Not{Eq{z, y}}} }),
				Some(x, func(z Name) Formula { return In{y, z} }),
				All{x, func(z Name) Formula { return Some(y, func(w Name) Formula { return Or(In{z, w}, Eq{z, w}) }) }})
		}
	}
	return list
}

// The forcing theorem for five conditions: p forces f by recursion if and only if f is true for the values of the
// names, for every generic filter that contains p.
func TestForcingTheorem(t *testing.T) {
	P := five()
	filters := P.GenericFilters()
	list := statements()
	if len(list) != wantStatements {
		t.Errorf("%d statements, want %d", len(list), wantStatements)
	}
	forced := 0
	for i, f := range list {
		for p := range P.Below {
			always := true
			for _, g := range filters {
				if g>>p&1 == 1 && !True(f, g) {
					always = false
				}
			}
			if P.Forces(p, f) != always {
				t.Fatalf("statement %d and the condition %s: the two relations differ", i, P.Labels[p])
			}
			if always {
				forced++
			}
		}
	}
	if forced == 0 || forced == len(list)*len(P.Below) {
		t.Error("the list decides nothing")
	}
}

const wantStatements = 3237
