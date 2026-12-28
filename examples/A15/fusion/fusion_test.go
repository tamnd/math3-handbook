package fusion

import (
	"fmt"
	"maps"
	"math/rand/v2"
	"slices"
	"sync"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A15/transfer"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func rng() *rand.Rand { return rand.New(rand.NewPCG(1, 2)) }

func others() []Named {
	return []Named{
		{"S_3", 3, "(1 2 3); (1 2)"},
		{"A_4", 4, "(1 2 3); (1 2)(3 4)"},
		{"A_5", 5, "(1 2 3); (3 4 5)"},
		{"S_6", 6, "(1 2 3 4 5 6); (1 2)"},
		{"A_7", 7, "(1 2 3 4 5 6 7); (1 2 3)"},
		{"S_3 x S_3", 6, "(1 2 3); (1 2); (4 5 6); (4 5)"},
		{"SL_2(3)", 8, "(1 2 3 4)(5 6 7 8); (1 5 3 7)(2 8 4 6); (2 5 6)(4 7 8)"},
		{"M_11", 11, "(1 2 3 4 5 6 7 8 9 10 11); (3 7 11 8)(4 10 5 6)"},
		{"S_3 wr Z/2", 6, "(1 2 3); (1 2); (1 4)(2 5)(3 6)"},
		{"order 21", 7, "(1 2 3 4 5 6 7); (2 3 5)(4 7 6)"},
		{"3^2:SL_2(3)", 9, "(1 2 3)(4 5 6)(7 8 9); (1 4 7)(2 5 8)(3 6 9); (4 5 6)(7 9 8); (2 4 3 7)(5 6 9 8)"},
		{"order 60", 8, "(1 2 3 4 5); (6 7 8); (2 3 5 4)(7 8)"},
		{"PSL_2(11)", 12, permsOf(12, transferPSL(11))},
	}
}

// transferPSL gives x -> x+1, x -> 3x and x -> -1/x on the points 0..p-1 and
// infinity, the last point.
func transferPSL(p int) []perm.Perm {
	a, b, c := perm.Identity(p+1), perm.Identity(p+1), perm.Identity(p+1)
	for x := range p {
		a[x], b[x] = (x+1)%p, 3*x%p
		for y := range p {
			if x*y%p == p-1 {
				c[x] = y
			}
		}
	}
	c[0], c[p] = p, 0
	return []perm.Perm{a, b, c}
}

func permsOf(n int, ps []perm.Perm) string {
	s := ""
	for i, x := range ps {
		if i > 0 {
			s += ";"
		}
		s += x.String()
	}
	return s
}

// stock returns the fusion of all groups above at 2 and 3, and of random
// groups of permutations of nine points of order at most 700. Of these
// 40 have an order divisible by 27.
var stock = sync.OnceValue(func() map[string]*Fusion {
	out := map[string]*Fusion{}
	for _, g := range append(Opening(), others()...) {
		for _, p := range []int{2, 3, 5} {
			if f := New(g.Points, g.Perms(), p, rng()); len(f.P) > 1 {
				out[fmt.Sprintf("%s at %d", g.Name, p)] = f
			}
		}
	}
	r := rng()
	for k, large := 0, 0; large < 40; k++ {
		a, b := perm.Perm(r.Perm(9)), perm.Perm(r.Perm(9))
		a, b = a.Pow(1+r.IntN(4)), b.Pow(1+r.IntN(4))
		g := []perm.Perm{a, b}
		o := permgroup.New(9, g).Order().Int64()
		if o > 700 || o%9 != 0 || o%81 == 0 || k%4 != 0 && o%27 != 0 {
			continue
		}
		if o%27 == 0 {
			large++
		}
		out[fmt.Sprintf("random %d at 2", k)] = New(9, g, 2, r)
		out[fmt.Sprintf("random %d at 3", k)] = New(9, g, 3, r)
	}
	return out
})

func TestOpeningTable(t *testing.T) {
	want := map[string]string{
		"D_4": "[1 2 2] focal 2 essential 0", "S_4": "[2 3] focal 4 essential 1", "S_5": "[2 3] focal 4 essential 1",
		"GL_3(2)": "[5] focal 8 essential 2", "A_6": "[5] focal 8 essential 2",
	}
	order := map[string]int{"D_4": 8, "S_4": 24, "S_5": 120, "GL_3(2)": 168, "A_6": 360}
	for _, g := range Opening() {
		f := New(g.Points, g.Perms(), 2, rng())
		var two []int
		four := 0
		for _, c := range f.Classes() {
			switch f.P[c.List()[0]].Order() {
			case 2:
				two = append(two, c.Len())
			case 4:
				four++
			}
		}
		slices.Sort(two)
		got := fmt.Sprintf("%v focal %d essential %d", two, f.Focal().Len(), len(f.Essential()))
		if got != want[g.Name] || len(f.G) != order[g.Name] || four != 1 {
			t.Errorf("%s: order %d, %s", g.Name, len(f.G), got)
		}
		for _, q := range f.Essential() {
			if q.Len() != 4 || len(f.Normalizer(q)) != 24 || f.Outer(q) != 6 {
				t.Errorf("%s: essential subgroup of order %d", g.Name, q.Len())
			}
		}
	}
}

// The focal subgroup from the fusion, and P with G' from commutators.
func TestFocal(t *testing.T) {
	for name, f := range stock() {
		n := len(f.G[0])
		d := transfer.Derived(n, few(f.G))
		var s Set
		for i, x := range f.P {
			if d.Contains(x) {
				s |= 1 << i
			}
		}
		if s != f.Focal() {
			t.Errorf("%s: P with G' has %d elements, the focal subgroup %d", name, s.Len(), f.Focal().Len())
		}
	}
}

// few returns generators of the group with the elements g.
func few(g []perm.Perm) []perm.Perm {
	r := rng()
	for {
		s := []perm.Perm{g[r.IntN(len(g))], g[r.IntN(len(g))], g[r.IntN(len(g))]}
		if permgroup.New(len(g[0]), s).Order().Int64() == int64(len(g)) {
			return s
		}
	}
}

// restrict writes the map x -> g x g^-1 on the elements of A as a string, or
// returns "" if the image is not in P.
func (f *Fusion) restrict(g int, a []int) string {
	out := make([]byte, len(a))
	for i, x := range a {
		if f.Act[g][x] < 0 {
			return ""
		}
		out[i] = byte(f.Act[g][x] + 1)
	}
	return string(out)
}

func same(a, b map[string]bool) bool { return maps.Equal(a, b) }

// reach returns all maps A -> P that are products of maps from the listed
// normalizers.
func (f *Fusion) reach(a []int, qs []Set, norm map[Set][]int) map[string]bool {
	start := f.restrict(0, a)
	seen := map[string]bool{start: true}
	for todo := []string{start}; len(todo) > 0; todo = todo[1:] {
		var im Set
		for _, y := range []byte(todo[0]) {
			im |= 1 << (y - 1)
		}
		for _, q := range qs {
			if !im.In(q) {
				continue
			}
			for _, g := range norm[q] {
				out := make([]byte, len(a))
				for i, y := range []byte(todo[0]) {
					out[i] = byte(f.Act[g][y-1] + 1)
				}
				if s := string(out); !seen[s] {
					seen[s] = true
					todo = append(todo, s)
				}
			}
		}
	}
	return seen
}

func (f *Fusion) all(a []int, gs []int) map[string]bool {
	out := map[string]bool{}
	for _, g := range gs {
		if s := f.restrict(g, a); s != "" {
			out[s] = true
		}
	}
	return out
}

func numbers(n int) []int {
	out := make([]int, n)
	for i := range out {
		out[i] = i
	}
	return out
}

// Theorem thm:fusn-essential: the essential subgroups and P give all maps.
func TestAlperin(t *testing.T) {
	for name, f := range stock() {
		qs := append(f.Essential(), f.Whole())
		norm := map[Set][]int{}
		for _, q := range qs {
			norm[q] = f.Normalizer(q)
			if !f.FullyNormalized(q) {
				t.Errorf("%s: an essential subgroup that is not fully normalized", name)
			}
		}
		for _, a := range f.Subgroups() {
			if !same(f.all(a.List(), numbers(len(f.G))), f.reach(a.List(), qs, norm)) {
				t.Errorf("%s: maps on a subgroup of order %d are missing", name, a.Len())
			}
		}
	}
	// without one of its two essential subgroups, GL_3(2) has fewer maps
	g := Opening()[3]
	f := New(g.Points, g.Perms(), 2, rng())
	e := f.Essential()
	norm := map[Set][]int{e[0]: f.Normalizer(e[0]), f.Whole(): f.Normalizer(f.Whole())}
	miss := false
	for _, a := range f.Subgroups() {
		miss = miss || !same(f.all(a.List(), numbers(len(f.G))), f.reach(a.List(), []Set{e[0], f.Whole()}, norm))
	}
	if !miss {
		t.Error("GL_3(2): one essential subgroup is enough")
	}
}

// nilpotent decides whether the group with the elements gs of G has a normal
// p-complement: the elements of order prime to p form a subgroup.
func (f *Fusion) nilpotent(gs []int) bool {
	var k []perm.Perm
	for _, g := range gs {
		if f.G[g].Order()%f.Prime != 0 {
			k = append(k, f.G[g])
		}
	}
	return generate(k) == len(k)
}

// Theorem thm:fusn-frobenius, the conditions one by one.
func TestFrobenius(t *testing.T) {
	yes := 0
	for name, f := range stock() {
		one := f.nilpotent(numbers(len(f.G)))
		two, three, four, five := true, true, true, true
		inP := make([]int, len(f.P))
		for i, x := range f.P {
			inP[i] = slices.IndexFunc(f.G, func(g perm.Perm) bool { return perm.Equal(g, x) })
		}
		for _, q := range f.Subgroups() {
			norm := f.Normalizer(q)
			if q.Len() > 1 {
				two = two && f.nilpotent(norm)
			}
			c := 0
			for _, g := range norm {
				if f.Centralizes(g, q) {
					c++
				}
			}
			three = three && part(len(norm)/c, f.Prime) == len(norm)/c
			four = four && same(f.all(q.List(), numbers(len(f.G))), f.all(q.List(), inP))
		}
		for _, c := range f.Classes() {
			var o Set
			for _, y := range f.P {
				o |= 1 << f.Index(perm.Mul(y, perm.Mul(f.P[c.List()[0]], y.Inv())))
			}
			five = five && o == c
		}
		if two != one || three != one || four != one || five != one {
			t.Errorf("%s: %v %v %v %v %v", name, one, two, three, four, five)
		}
		if one {
			yes++
		}
	}
	if yes < 10 {
		t.Errorf("only %d groups with a normal p-complement", yes)
	}
}

// thompsonSubgroup returns J(P).
func (f *Fusion) thompsonSubgroup() Set {
	best, j := 0, Set(1)
	for _, a := range f.Subgroups() {
		if _, c := f.InP(a); !a.In(c) {
			continue
		}
		if a.Len() > best {
			best, j = a.Len(), 1
		}
		if a.Len() == best {
			j |= a
		}
	}
	return f.Span(j)
}

func TestThompson(t *testing.T) {
	yes, first, second := 0, 0, 0
	for name, f := range stock() {
		_, z := f.InP(f.Whole())
		var cz []int
		for _, g := range f.Normalizer(z) {
			if f.Centralizes(g, z) {
				cz = append(cz, g)
			}
		}
		one, two := f.nilpotent(f.Normalizer(f.thompsonSubgroup())), f.nilpotent(cz)
		all := f.nilpotent(numbers(len(f.G)))
		if f.Prime == 2 {
			if name == "S_4 at 2" && (!one || !two || all) {
				t.Errorf("S_4: %v %v %v", one, two, all)
			}
			continue
		}
		if (one && two) != all {
			t.Errorf("%s: %v %v %v", name, one, two, all)
		}
		if all {
			yes++
		} else if one {
			first++
		} else if two {
			second++
		}
	}
	t.Logf("%d groups with a complement; only the first condition %d, only the second %d", yes, first, second)
}

// Theorem thm:fusn-grun: if Z(P) is weakly closed, its normalizer controls.
func TestGrun(t *testing.T) {
	yes := 0
	for name, f := range stock() {
		_, z := f.InP(f.Whole())
		closed := true
		for g := range f.G {
			if s, ok := f.Image(g, z); ok && s != z {
				closed = false
			}
		}
		if !closed {
			continue
		}
		yes++
		n := f.Normalizer(z)
		for _, a := range f.Subgroups() {
			if !same(f.all(a.List(), numbers(len(f.G))), f.all(a.List(), n)) {
				t.Errorf("%s: the normalizer of the center does not control fusion", name)
			}
		}
	}
	t.Logf("%d groups with a weakly closed center", yes)
}

// Theorem thm:fusn-saturated by definition: each subgroup A has a conjugate B
// such that Aut_P(B) is a Sylow subgroup of Aut_G(B), and each map from a
// subgroup onto B extends to its extender.
func TestSaturated(t *testing.T) {
	for name, f := range stock() {
		if len(f.G) > 400 {
			continue
		}
		for _, a := range f.Subgroups() {
			ok := false
			for g := range f.G {
				if b, in := f.Image(g, a); in && !ok {
					ok = f.receptive(b)
				}
			}
			if !ok {
				t.Errorf("%s: no good conjugate of a subgroup of order %d", name, a.Len())
			}
		}
	}
}

func (f *Fusion) receptive(b Set) bool {
	if !f.FullyNormalized(b) {
		return false
	}
	inner := map[string]bool{} // Aut_P(B)
	bl := b.List()
	norm, _ := f.InP(b)
	for _, x := range norm.List() {
		s := make([]byte, len(bl))
		for i, y := range bl {
			s[i] = byte(f.Mul[f.Mul[x][y]][f.Inv[x]] + 1)
		}
		inner[string(s)] = true
	}
	for g := range f.G { // the map c_h from A = g^-1 B g to B, h = g
		var a Set
		back := map[int]int{}
		for x := range f.P {
			if y := f.Act[g][x]; y >= 0 && b.Has(y) {
				a |= 1 << x
				back[y] = x
			}
		}
		if a.Len() != b.Len() {
			continue
		}
		na, _ := f.InP(a)
		var ext Set
		for _, x := range na.List() {
			s := make([]byte, len(bl))
			for i, y := range bl {
				s[i] = byte(f.Act[g][f.Mul[f.Mul[x][back[y]]][f.Inv[x]]] + 1)
			}
			if inner[string(s)] {
				ext |= 1 << x
			}
		}
		found := false
		for h := range f.G {
			if f.restrict(h, a.List()) == f.restrict(g, a.List()) && f.restrict(h, ext.List()) != "" {
				found = true
				break
			}
		}
		if !found {
			return false
		}
	}
	return true
}

// meets describes the parts of the graph of the Sylow subgroups of G, joined
// when they meet in more than 1: the number of subgroups and of parts.
func (f *Fusion) meets() (sylow, parts int) {
	sets := []map[string]bool{}
	for g := range f.G {
		c := map[string]bool{}
		for _, x := range f.P {
			c[perm.Mul(f.G[g], perm.Mul(x, f.G[g].Inv())).Key()] = true
		}
		if !slices.ContainsFunc(sets, func(d map[string]bool) bool { return maps.Equal(c, d) }) {
			sets = append(sets, c)
		}
	}
	part := make([]int, len(sets))
	var visit func(i, k int)
	visit = func(i, k int) {
		part[i] = k
		for j := range sets {
			meet := 0
			for x := range sets[i] {
				if sets[j][x] {
					meet++
				}
			}
			if part[j] == 0 && meet > 1 {
				visit(j, k)
			}
		}
	}
	for i := range sets {
		if part[i] == 0 {
			parts++
			visit(i, parts)
		}
	}
	return len(sets), parts
}

func TestSylowGraph(t *testing.T) {
	want := map[string]string{"S_3": "3 3", "S_4": "3 1", "order 60": "15 5", "A_5": "5 5", "S_5": "15 1", "GL_3(2)": "21 1"}
	for name, w := range want {
		sylow, parts := stock()[name+" at 2"].meets()
		if got := fmt.Sprint(sylow, parts); got != w {
			t.Errorf("%s: %s", name, got)
		}
	}
}

func TestEssential(t *testing.T) {
	want := map[string]string{
		"S_6 at 2": "16: 8/6/48 8/6/48", "A_7 at 2": "8: 4/6/24 4/6/72", "M_11 at 2": "16: 4/6/24 4/6/24 8/6/48",
		"PSL_2(11) at 5": "5:", "A_5 at 5": "5:", "SL_2(3) at 2": "8:", "3^2:SL_2(3) at 3": "27: 9/24/216",
	}
	for name, w := range want {
		f := stock()[name]
		got := fmt.Sprintf("%d:", len(f.P))
		for _, q := range f.Essential() {
			got += fmt.Sprintf(" %d/%d/%d", q.Len(), f.Outer(q), len(f.Normalizer(q)))
		}
		if got != w {
			t.Errorf("%s: %s", name, got)
		}
	}
}
