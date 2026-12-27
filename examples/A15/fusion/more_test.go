package fusion

import (
	"fmt"
	"maps"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// sizes writes the sizes of the classes of elements other than 1, by the
// order of the elements.
func (f *Fusion) sizes(classes []Set) string {
	by := map[int][]int{}
	for _, c := range classes {
		o := f.P[c.List()[0]].Order()
		by[int(o)] = append(by[int(o)], c.Len())
	}
	s := ""
	for _, o := range slices.Sorted(maps.Keys(by)) {
		if o > 1 {
			slices.Sort(by[o])
			s += fmt.Sprintf("%d%v", o, by[o])
		}
	}
	return s
}

func equal(a, b Choice) bool {
	return maps.EqualFunc(a, b, func(x, y []Auto) bool { return slices.Equal(x, y) })
}

// The table of exr:fusn-patterns.
func TestPatterns(t *testing.T) {
	quaternion := Named{"Q_8", 8, "(1 2 3 4)(5 6 7 8); (1 5 3 7)(2 8 4 6)"}
	cases := []struct {
		g      Named
		want   []string
		orbits int
		groups []string // finite groups with these patterns
	}{
		{Opening()[0], []string{"2[1 2 2]4[2]", "2[2 3]4[2]", "2[2 3]4[2]", "2[5]4[2]"}, 3, []string{"D_4 at 2", "S_4 at 2", "GL_3(2) at 2"}},
		{quaternion, []string{"2[1]4[2 2 2]", "2[1]4[6]"}, 2, []string{"SL_2(3) at 2"}},
	}
	for _, c := range cases {
		f := New(c.g.Points, c.g.Perms(), 2, rng())
		ps := f.Patterns()
		var got []string
		for _, p := range ps {
			got = append(got, f.sizes(f.Fused(p)))
		}
		slices.Sort(got)
		if len(f.P) != 8 || !slices.Equal(got, c.want) {
			t.Errorf("%s: %v", c.g.Name, got)
		}
		autos := f.Automorphisms(f.Whole())
		if want := map[string]int{"D_4": 8, "Q_8": 24}[c.g.Name]; len(autos) != want {
			t.Errorf("%s: %d automorphisms", c.g.Name, len(autos))
		}
		orbits := 0
		for i, p := range ps {
			first := true
			for _, a := range autos {
				m := f.Move(a, p)
				first = first && slices.IndexFunc(ps, func(q Choice) bool { return equal(m, q) }) >= i
			}
			if first {
				orbits++
			}
		}
		if orbits != c.orbits {
			t.Errorf("%s: %d orbits", c.g.Name, orbits)
		}
		for _, name := range c.groups {
			h := stock()[name]
			if s := h.sizes(h.Classes()); !slices.Contains(c.want, s) {
				t.Errorf("%s: classes %s", name, s)
			}
		}
	}
}

// affine returns the permutation v -> Mv + b of the vectors over F_q. The
// vector v has the number v[0] + v[1] q + ...
func affine(q int, m []int, b ...int) perm.Perm {
	n, size := len(b), 1
	for range n {
		size *= q
	}
	out := make(perm.Perm, size)
	for k := range out {
		v, r := make([]int, n), k
		for i := range v {
			v[i], r = r%q, r/q
		}
		for i := n - 1; i >= 0; i-- {
			s := b[i]
			for j := range v {
				s += m[i*n+j] * v[j]
			}
			out[k] = out[k]*q + s%q
		}
	}
	return out
}

func fixed(x perm.Perm) int {
	n := 0
	for i, y := range x {
		if i == y {
			n++
		}
	}
	return n
}

// controls reports whether the elements hs of G give all maps between
// subgroups of P.
func (f *Fusion) controls(hs []int) bool {
	for _, a := range f.Subgroups() {
		if !same(f.all(a.List(), numbers(len(f.G))), f.all(a.List(), hs)) {
			return false
		}
	}
	return true
}

func conj(g, x perm.Perm) perm.Perm { return perm.Mul(g, perm.Mul(x, g.Inv())) }

// set returns the subgroup of P that the permutations generate.
func (f *Fusion) set(xs ...perm.Perm) Set {
	var s Set
	for _, x := range xs {
		s |= 1 << f.Index(x)
	}
	return f.Span(s)
}

// ex:fusn-quaternion and ex:fusn-focal-quaternion.
func TestQuaternionExample(t *testing.T) {
	i, j, w := affine(5, []int{0, 1, 4, 0}, 0, 0), affine(5, []int{2, 0, 0, 3}, 0, 0), affine(5, []int{1, 3, 4, 3}, 0, 0)
	id := []int{1, 0, 0, 1}
	f := With(25, []perm.Perm{i, j, w, affine(5, id, 1, 0), affine(5, id, 0, 1)}, []perm.Perm{i, j}, 2)
	z := perm.Mul(i, i)
	c := f.Normalizer(f.set(z))
	if len(f.G) != 600 || len(f.P) != 8 || f.sizes(f.Classes()) != "2[1]4[6]" || len(c) != 24 || !f.controls(c) {
		t.Error("the group of order 600", len(f.G), len(f.P), len(c))
	}
	if !perm.Equal(z, affine(5, []int{4, 0, 0, 4}, 0, 0)) || fixed(z) != 1 || w.Order() != 3 || f.Focal() != f.Whole() {
		t.Error("the element z")
	}
	a, b := conj(w, i), conj(w, conj(w, i))
	if f.set(i) == f.set(a) || f.set(i) == f.set(b) || f.set(a) == f.set(b) {
		t.Error("w does not permute the three subgroups of order 4")
	}
}

// ex:fusn-a7, ex:fusn-s3s3 and the comparison of A_7 with S_7.
func TestAbelianExamples(t *testing.T) {
	at := func(s string) perm.Perm { return perm.MustParse(s, 7) }
	x, y, g, c := at("(1 2 3)"), at("(4 5 6)"), at("(1 4 7 3 6 2 5)"), at("(1 3 7)")
	f := With(7, []perm.Perm{at("(1 2 3 4 5 6 7)"), x}, []perm.Perm{x, y}, 3)
	s := With(7, []perm.Perm{at("(1 2 3 4 5 6 7)"), at("(1 2)")}, []perm.Perm{x, y}, 3)
	n := perm.Mul(c, g)
	if !perm.Equal(conj(g, x), y) || !perm.Equal(conj(g, y), at("(7 1 2)")) || !perm.Equal(conj(c, y), y) ||
		!perm.Equal(conj(c, at("(7 1 2)")), at("(1 3 2)")) || !perm.Equal(n, at("(1 4)(2 5 3 6)")) {
		t.Error("the elements of the example")
	}
	norm := f.Normalizer(f.Whole())
	if len(f.G) != 2520 || len(norm) != 36 || !f.controls(norm) || f.sizes(f.Classes()) != "3[4 4]" || s.sizes(s.Classes()) != "3[4 4]" {
		t.Error("A_7 or S_7 at 3", len(norm))
	}
	count := func(f *Fusion) (k, odd int) {
		for _, g := range f.G {
			if perm.Equal(conj(g, x), x) && perm.Equal(conj(g, y), y.Inv()) {
				k++
				if g.Sign() < 0 {
					odd++
				}
			}
		}
		return k, odd
	}
	if a, _ := count(f); a != 0 {
		t.Error("the map exists in A_7")
	}
	if a, odd := count(s); a != 9 || odd != 9 {
		t.Error("the map in S_7", a, odd)
	}
	if q := stock()["S_3 x S_3 at 3"]; q.sizes(q.Classes()) != "3[2 2 4]" {
		t.Error("S_3 x S_3")
	}
}

// ex:fusn-two-steps, its check question, and the control in Section 5.2.
func TestTwoSteps(t *testing.T) {
	m := func(a ...int) perm.Perm { return affine(2, a, 0, 0, 0) }
	x, y, z := m(1, 1, 0, 0, 1, 0, 0, 0, 1), m(1, 0, 0, 0, 1, 1, 0, 0, 1), m(1, 0, 1, 0, 1, 0, 0, 0, 1)
	g1, g2 := m(1, 0, 0, 0, 0, 1, 0, 1, 0), m(0, 1, 0, 1, 0, 0, 0, 0, 1)
	f := With(8, []perm.Perm{x, y, g1, g2}, []perm.Perm{x, y}, 2)
	xz, yz := perm.Mul(x, z), perm.Mul(y, z)
	if len(f.G) != 168 || len(f.P) != 8 || len(f.Normalizer(f.Whole())) != 8 || !perm.Equal(perm.Mul(x, y).Pow(2), z) {
		t.Error("the group")
	}
	if !perm.Equal(conj(g1, x), z) || !perm.Equal(conj(g2, z), y) || !perm.Equal(conj(y, xz), x) || !perm.Equal(conj(x, y), yz) {
		t.Error("the steps")
	}
	for _, q := range []struct {
		s Set
		g perm.Perm
	}{{f.set(x, z), g1}, {f.set(y, z), g2}, {f.set(x, z), y}, {f.set(y, z), x}} {
		k := slices.IndexFunc(f.G, func(h perm.Perm) bool { return perm.Equal(h, q.g) })
		if im, ok := f.Image(k, q.s); !ok || im != q.s || len(f.Normalizer(q.s)) != 24 {
			t.Error("a step does not normalize its subgroup")
		}
	}
	if e := f.Essential(); len(e) != 2 || !slices.Contains(e, f.set(x, z)) || !slices.Contains(e, f.set(y, z)) {
		t.Error("the essential subgroups")
	}
}

// ex:fusn-count.
func TestFixedVectors(t *testing.T) {
	if n := fixed(affine(2, []int{0, 1, 1, 0}, 0, 0)); 4/n != 2 {
		t.Error("p = 2", n)
	}
	if n := fixed(affine(3, []int{0, 0, 1, 1, 0, 0, 0, 1, 0}, 0, 0, 0)); 27/n != 9 {
		t.Error("p = 3", n)
	}
}

// exr:fusn-semidihedral, exr:fusn-focal-symmetric, exr:fusn-sylow-three,
// exr:fusn-psl and the first check question.
func TestExerciseGroups(t *testing.T) {
	gl := New(9, []perm.Perm{affine(3, []int{1, 1, 0, 1}, 0, 0), affine(3, []int{0, 1, 1, 0}, 0, 0)}, 2, rng())
	if s := gl.sizes(gl.Classes()); len(gl.G) != 48 || s != "2[1 4]4[6]8[2 2]" {
		t.Error("GL_2(3)", len(gl.G), s)
	}
	inner := New(9, gl.P, 2, rng())
	if s := inner.sizes(inner.Classes()); s != "2[1 4]4[2 4]8[2 2]" {
		t.Error("SD_16", s)
	}
	six := stock()["S_6 at 2"]
	orders := map[int]int{}
	for _, x := range six.Focal().List() {
		orders[six.P[x].Order()]++
		if six.P[x].Sign() < 0 {
			t.Error("an odd element in the focal subgroup of S_6")
		}
	}
	if orders[2] != 5 || orders[4] != 2 {
		t.Error("S_6", orders)
	}
	for name, want := range map[string]string{"A_4": "3[1 1] 1", "S_4": "3[2] 3", "A_5": "3[2] 3"} {
		f := stock()[name+" at 3"]
		if got := f.sizes(f.Classes()) + fmt.Sprint(" ", f.Focal().Len()); got != want {
			t.Error(name, got)
		}
	}
	for _, p := range []int{5, 7, 11, 13} {
		// x -> x+1 and x -> -1/x generate the group
		all := transferPSL(p)
		gens := []perm.Perm{all[0], all[2]}
		f := New(p+1, gens, p, rng())
		if got := f.sizes(f.Classes()); len(f.G) != p*(p*p-1)/2 || got != fmt.Sprintf("%d[%d %d]", p, (p-1)/2, (p-1)/2) || len(f.Essential()) != 0 {
			t.Error("PSL_2", p, len(f.G), got)
		}
	}
	f := New(7, Named{"", 7, "(1 2 3 4); (1 2); (5 6 7)"}.Perms(), 2, rng())
	if len(f.G) != 72 || f.sizes(f.Classes()) != "2[2 3]4[2]" || f.outerPlain("V") != 6 || f.outerPlain("U") != 2 {
		t.Error("S_4 x Z/3")
	}
}

// outerPlain returns the order of N_G(Q)/C_G(Q) for the subgroup V or U of
// the group P in Section 5.1.
func (f *Fusion) outerPlain(name string) int {
	for _, q := range f.Subgroups() {
		odd, order4 := false, false
		for _, x := range q.List() {
			odd = odd || f.P[x].Sign() < 0
			order4 = order4 || f.P[x].Order() == 4
		}
		if q.Len() != 4 || order4 || odd != (name == "U") {
			continue
		}
		return f.auto(q)
	}
	return 0
}

// auto returns the order of N_G(Q)/C_G(Q).
func (f *Fusion) auto(q Set) int {
	norm, c := f.Normalizer(q), 0
	for _, g := range norm {
		if f.Centralizes(g, q) {
			c++
		}
	}
	return len(norm) / c
}

// exr:fusn-index-p: the orders of P with O^p(G), P' and the focal subgroup,
// and the formula Foc = P'R for all groups of the stock.
func TestIndexP(t *testing.T) {
	want := map[string]string{"D_4 at 2": "1 2 2", "S_4 at 2": "4 2 4", "GL_3(2) at 2": "8 2 8"}
	for name, f := range stock() {
		var k []perm.Perm
		for _, g := range f.G {
			if g.Order()%f.Prime != 0 {
				k = append(k, g)
			}
		}
		n := len(f.G[0])
		in := map[string]bool{}
		for _, g := range Elements(n, fewer(n, k)) {
			in[g.Key()] = true
		}
		r, d := Set(1), Set(1)
		for i, x := range f.P {
			if in[x.Key()] {
				r |= 1 << i
			}
			for j := range f.P {
				d |= 1 << f.Mul[f.Mul[i][j]][f.Mul[f.Inv[i]][f.Inv[j]]]
			}
		}
		d = f.Span(d)
		if f.Span(r|d) != f.Focal() {
			t.Errorf("%s: P'R is not the focal subgroup", name)
		}
		if w := want[name]; w != "" && w != fmt.Sprint(r.Len(), d.Len(), f.Focal().Len()) {
			t.Errorf("%s: %d %d %d", name, r.Len(), d.Len(), f.Focal().Len())
		}
	}
}

// fewer leaves out generators that the earlier ones generate.
func fewer(n int, gens []perm.Perm) []perm.Perm {
	var out []perm.Perm
	seen := map[string]bool{perm.Identity(n).Key(): true}
	for _, g := range gens {
		if !seen[g.Key()] {
			out = append(out, g)
			for _, x := range Elements(n, out) {
				seen[x.Key()] = true
			}
		}
	}
	return out
}

// ex:fusn-system-s4: ten subgroups in seven classes, and the orders of Aut.
func TestSystemS4(t *testing.T) {
	f := stock()["S_4 at 2"]
	seen := map[Set]bool{}
	got := []string{}
	for _, a := range f.Subgroups() {
		if seen[a] {
			continue
		}
		size := 0
		for g := range f.G {
			if b, ok := f.Image(g, a); ok && !seen[b] {
				seen[b] = true
				size++
			}
		}
		got = append(got, fmt.Sprintf("%d:%d:%d", a.Len(), size, f.auto(a)))
	}
	slices.Sort(got)
	if s := fmt.Sprint(got); s != "[1:1:1 2:2:1 2:3:1 4:1:2 4:1:2 4:1:6 8:1:4]" {
		t.Error(s)
	}
}

// Section 5.8: the group of order 216, where the normalizer of Z(J(P)) does
// not control fusion.
func TestExcludedGroup(t *testing.T) {
	f := stock()["3^2:SL_2(3) at 3"]
	_, z := f.InP(f.Whole())
	e := f.Essential()
	if len(f.G) != 216 || len(f.P) != 27 || f.thompsonSubgroup() != f.Whole() || z.Len() != 3 || len(e) != 1 || e[0].Len() != 9 {
		t.Fatal("the group")
	}
	if f.controls(f.Normalizer(z)) {
		t.Error("the normalizer of the center controls fusion")
	}
	if !slices.ContainsFunc(f.Classes(), func(c Set) bool { return (c&e[0]).Len() == 8 && (c&z).Len() == 2 }) {
		t.Error("the eight elements are not fused")
	}
}

// The second table of Section 5.9, ex:fusn-m11, and the table of Section 5.1.
func TestResults(t *testing.T) {
	want := map[string]string{
		"GL_3(2)": "2[5]4[2] 8", "A_7": "2[5]4[2] 8", "SL_2(3)": "2[1]4[6] 8",
		"S_6": "2[3 3 5]4[2 2] 8", "M_11": "2[5]4[6]8[2 2] 16",
	}
	for name, w := range want {
		f := stock()[name+" at 2"]
		if got := f.sizes(f.Classes()) + fmt.Sprint(" ", f.Focal().Len()); got != w {
			t.Error(name, got)
		}
	}
	for name, w := range map[string]string{"D_4": "2 2", "S_4": "6 2", "S_5": "6 2"} {
		f := stock()[name+" at 2"]
		if got := fmt.Sprint(f.outerPlain("V"), f.outerPlain("U")); got != w {
			t.Error(name, got)
		}
	}
	// only one proper 2-subgroup of S_4 has a normalizer that is no 2-group
	f, bad := stock()["S_4 at 2"], 0
	for _, q := range f.Subgroups()[1:] {
		if n := len(f.Normalizer(q)); n != part(n, 2) {
			bad++
		}
	}
	if bad != 1 {
		t.Error("S_4", bad)
	}
}
