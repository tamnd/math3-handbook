package hall

import (
	"fmt"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A15/pgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func group(n int, gens ...string) Group {
	p := make([][]int, len(gens))
	for i, g := range gens {
		p[i] = perm.MustParse(g, n)
	}
	return pgroup.FromPerms(p...)
}

// The groups of the chapter, with their orders.
var groups = []struct {
	name     string
	order    int
	solvable bool
	t        Group
}{
	{"Z/15", 15, true, group(8, "(1 2 3)(4 5 6 7 8)")},
	{"D_5", 10, true, group(5, "(1 2 3 4 5)", "(2 5)(3 4)")},
	{"D_15", 30, true, group(15, "(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)", "(2 15)(3 14)(4 13)(5 12)(6 11)(7 10)(8 9)")},
	{"order 21", 21, true, group(7, "(1 2 3 4 5 6 7)", "(2 3 5)(4 7 6)")},
	{"Q_8", 8, true, group(8, "(1 2 3 4)(5 6 7 8)", "(1 5 3 7)(2 8 4 6)")},
	{"SL_2(3)", 24, true, group(8, "(1 2 3 4)(5 6 7 8)", "(1 5 3 7)(2 8 4 6)", "(2 5 8)(4 7 6)")},
	{"A_4", 12, true, group(4, "(1 2 3)", "(2 3 4)")},
	{"S_4", 24, true, group(4, "(1 2)", "(1 2 3 4)")},
	{"S_3 x D_5", 60, true, group(8, "(1 2 3)", "(1 2)", "(4 5 6 7 8)", "(5 8)(6 7)")},
	{"A_4 x Z/5", 60, true, group(9, "(1 2 3)", "(2 3 4)", "(5 6 7 8 9)")},
	{"order 56", 56, true, group(8, "(2 3 5 4 7 8 6)", "(1 2)(3 4)(5 6)(7 8)", "(1 3)(2 4)(5 7)(6 8)", "(1 5)(2 6)(3 7)(4 8)")},
	{"A_5", 60, false, group(5, "(1 2 3)", "(3 4 5)")},
	{"S_5", 120, false, group(5, "(1 2)", "(1 2 3 4 5)")},
	{"GL_3(2)", 168, false, group(7, "(1 2 3 4 5 6 7)", "(2 3)(4 7)")},
}

func named(name string) Group {
	for _, g := range groups {
		if g.name == name {
			return g.t
		}
	}
	panic(name)
}

var known = map[string][][]int{}

// subgroups keeps the result of the complete search for each group.
func subgroups(name string) [][]int {
	if known[name] == nil {
		known[name] = Subgroups(named(name))
	}
	return known[name]
}

func subsets(ps []int) [][]int {
	out := [][]int{nil}
	for _, p := range ps {
		for _, s := range slices.Clone(out) {
			out = append(out, append(slices.Clone(s), p))
		}
	}
	return out
}

func ofOrder(list [][]int, n int) [][]int {
	var out [][]int
	for _, h := range list {
		if len(h) == n {
			out = append(out, h)
		}
	}
	return out
}

func normal(t Group, h []int) bool {
	for g := range t {
		if !slices.Equal(Conjugate(t, g, h), h) {
			return false
		}
	}
	return true
}

func meet(h, k []int) int {
	n := 0
	for _, x := range h {
		if slices.Contains(k, x) {
			n++
		}
	}
	return n
}

func TestOrders(t *testing.T) {
	for _, g := range groups {
		if len(g.t) != g.order {
			t.Errorf("%s has order %d, want %d", g.name, len(g.t), g.order)
		}
	}
}

// All complements of all elementary abelian normal subgroups, by equations and
// by a complete search.
func TestComplement(t *testing.T) {
	want := map[string]int{"A_4 4": 4, "S_4 4": 4, "SL_2(3) 2": 0, "Q_8 2": 0, "order 21 7": 7, "order 56 8": 8, "D_15 3": 3}
	for _, g := range groups {
		subs := subgroups(g.name)
		for _, n := range subs {
			ps := Primes(len(n))
			if len(ps) != 1 || !normal(g.t, n) || !elementary(g.t, n, ps[0]) {
				continue
			}
			count := 0
			for _, h := range ofOrder(subs, len(g.t)/len(n)) {
				if meet(h, n) == 1 {
					count++
				}
			}
			h, c := Complement(g.t, All(g.t), n, []int{0}, ps[0])
			if c != count {
				t.Errorf("%s, normal subgroup of order %d: %d complements by equations, %d by search", g.name, len(n), c, count)
			}
			if c > 0 && (len(h)*len(n) != len(g.t) || meet(h, n) != 1) {
				t.Errorf("%s: %v is not a complement of %v", g.name, h, n)
			}
			k := fmt.Sprintf("%s %d", g.name, len(n))
			if w, ok := want[k]; ok && w != c {
				t.Errorf("%s: %d complements, want %d", k, c, w)
			}
		}
	}
}

func elementary(t Group, n []int, p int) bool {
	for _, x := range n {
		if t.Pow(x, p) != 0 {
			return false
		}
		for _, y := range n {
			if t[x][y] != t[y][x] {
				return false
			}
		}
	}
	return true
}

func TestHall(t *testing.T) {
	for _, g := range groups {
		subs := subgroups(g.name)
		for _, pi := range subsets(Primes(len(g.t))) {
			m := Part(len(g.t), pi)
			h := Hall(g.t, pi...)
			if !g.solvable {
				if h != nil {
					t.Errorf("%s: a Hall subgroup from a group that is not solvable", g.name)
				}
				continue
			}
			if len(h) != m || !slices.Equal(g.t.Generate(h), h) {
				t.Errorf("%s, %v: no subgroup of order %d", g.name, pi, m)
			}
			all := ofOrder(subs, m)
			if c := Classes(g.t, all); len(c) != 1 {
				t.Errorf("%s, %v: %d classes", g.name, pi, len(c))
			}
			for _, u := range subs {
				if Part(len(u), pi) != len(u) {
					continue
				}
				if !slices.ContainsFunc(all, func(h []int) bool { return Contains(h, u) }) {
					t.Errorf("%s, %v: %v lies in no Hall subgroup", g.name, pi, u)
				}
			}
			// exr:schz-hall-number
			if !product(len(all), pi) {
				t.Errorf("%s, %v: %d Hall subgroups", g.name, pi, len(all))
			}
		}
	}
}

// product reports whether n is a product of prime powers that are 1 modulo a
// prime of pi.
func product(n int, pi []int) bool {
	if n == 1 {
		return true
	}
	p := Primes(n)[0]
	for q := p; n%q == 0; q *= p {
		for _, r := range pi {
			if q%r == 1 && product(n/q, pi) {
				return true
			}
		}
	}
	return false
}

// The orders of Hall subgroups and the sizes of their classes.
func TestSearch(t *testing.T) {
	for _, c := range []struct {
		name  string
		order int
		sizes []int
	}{
		{"S_3 x D_5", 4, []int{15}}, {"S_3 x D_5", 3, []int{1}}, {"S_3 x D_5", 5, []int{1}},
		{"S_3 x D_5", 12, []int{5}}, {"S_3 x D_5", 20, []int{3}}, {"S_3 x D_5", 15, []int{1}},
		{"A_4 x Z/5", 15, []int{4}},
		{"S_4", 8, []int{3}}, {"S_4", 3, []int{4}},
		{"A_5", 12, []int{5}}, {"A_5", 15, nil}, {"A_5", 20, nil}, {"A_5", 6, []int{10}},
		{"S_5", 24, []int{5}}, {"S_5", 40, nil}, {"S_5", 15, nil},
		{"GL_3(2)", 24, []int{7, 7}}, {"GL_3(2)", 21, []int{8}}, {"GL_3(2)", 56, nil},
	} {
		g := named(c.name)
		var sizes []int
		for _, cl := range Classes(g, ofOrder(subgroups(c.name), c.order)) {
			sizes = append(sizes, len(cl))
		}
		if !slices.Equal(sizes, c.sizes) {
			t.Errorf("%s, order %d: classes %v, want %v", c.name, c.order, sizes, c.sizes)
		}
	}
	if n := len(subgroups("D_15")); n != 28 {
		t.Errorf("D_15 has %d subgroups", n)
	}
}

// thm:schz-huppert: all chief factors have prime order exactly when all
// maximal subgroups have prime index.
func TestHuppert(t *testing.T) {
	yes := map[string]bool{"Z/15": true, "D_5": true, "D_15": true, "order 21": true, "Q_8": true, "S_3 x D_5": true}
	for _, g := range groups {
		super := true
		s := ChiefSeries(g.t)
		for i := 1; i < len(s); i++ {
			super = super && prime(len(s[i])/len(s[i-1]))
		}
		subs := subgroups(g.name)
		index := true
		for i, m := range subs {
			if len(m) == len(g.t) {
				continue
			}
			maximal := !slices.ContainsFunc(subs, func(h []int) bool {
				return len(h) > len(m) && len(h) < len(g.t) && Contains(h, m)
			})
			if maximal && !prime(len(g.t)/len(subs[i])) {
				index = false
			}
		}
		if super != index || super != yes[g.name] {
			t.Errorf("%s: supersolvable %v, prime indices %v", g.name, super, index)
		}
	}
}

func prime(n int) bool {
	ps := Primes(n)
	return len(ps) == 1 && ps[0] == n
}

func TestChiefFactors(t *testing.T) {
	want := map[string][]int{"S_4": {4, 3, 2}, "SL_2(3)": {2, 4, 3}, "A_5": {60}, "S_5": {60, 2}}
	for name, w := range want {
		s := ChiefSeries(named(name))
		var f []int
		for i := 1; i < len(s); i++ {
			f = append(f, len(s[i])/len(s[i-1]))
		}
		if !slices.Equal(f, w) {
			t.Errorf("%s: chief factors %v, want %v", name, f, w)
		}
	}
}

// Carter subgroups by a complete search: nilpotent and equal to the normalizer.
func TestCarter(t *testing.T) {
	want := map[string][2]int{"S_4": {8, 3}, "A_4": {3, 4}, "S_3 x D_5": {4, 15}, "order 21": {3, 7},
		"SL_2(3)": {6, 4}, "A_5": {0, 0}, "S_5": {8, 15}, "GL_3(2)": {8, 21}}
	for name, w := range want {
		g := named(name)
		var c [][]int
		for _, h := range subgroups(name) {
			n := 0
			for x := range g {
				if slices.Equal(Conjugate(g, x, h), h) {
					n++
				}
			}
			if n == len(h) && nilpotent(g, h) {
				c = append(c, h)
			}
		}
		got := [2]int{0, len(c)}
		if len(c) > 0 {
			got[0] = len(c[0])
			if len(Classes(g, c)) != 1 {
				t.Errorf("%s: Carter subgroups are not conjugate", name)
			}
		}
		if got != w {
			t.Errorf("%s: %v, want %v", name, got, w)
		}
	}
}

// nilpotent reports whether elements of coprime orders commute in h.
func nilpotent(t Group, h []int) bool {
	for _, x := range h {
		for _, y := range h {
			if a, b := t.Order(x), t.Order(y); gcd(a, b) == 1 && t[x][y] != t[y][x] {
				return false
			}
		}
	}
	return true
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func TestNilpotentNumbers(t *testing.T) {
	var list []int
	for n := 1; n <= 1000; n++ {
		if NilpotentNumber(n) {
			list = append(list, n)
		}
	}
	// The first terms of A056867.
	first := []int{1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 15, 16, 17, 19, 23, 25, 27, 29, 31, 32, 33, 35, 37, 41, 43, 45, 47, 49, 51, 53}
	if !slices.Equal(list[:len(first)], first) {
		t.Errorf("list starts with %v", list[:len(first)])
	}
	powers, cubefree := 0, 0
	for _, n := range list {
		if len(Primes(n)) <= 1 {
			powers++
		}
		if !slices.ContainsFunc(Primes(n), func(p int) bool { return n%(p*p*p) == 0 }) {
			cubefree++
		}
	}
	if len(list) != 386 || powers != 194 || cubefree != 365 {
		t.Errorf("%d numbers, %d prime powers with 1, %d without a cube", len(list), powers, cubefree)
	}
}
