package cfsg

import (
	"fmt"
	"maps"
	"math/big"
	"math/rand/v2"
	"slices"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A15/classical"
	"github.com/tamnd/math3-handbook/examples/A15/linear"
	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func order(gens ...perm.Perm) int64 { return permgroup.New(len(gens[0]), gens).Order().Int64() }

func product(ps ...perm.Perm) perm.Perm {
	out := perm.Identity(len(ps[0]))
	for _, p := range ps {
		out = perm.Mul(out, p)
	}
	return out
}

func one(ps ...perm.Perm) bool {
	p := product(ps...)
	return perm.Equal(p, perm.Identity(len(p)))
}

// The hypotheses of lem:cfsg-extension, the orders and the orbits along the
// chain of stabilizers for all six steps of thm:cfsg-mathieu.
func TestExtensions(t *testing.T) {
	want := map[string]struct {
		order  int64
		orbits string
	}{
		"M_10": {720, "[10 9 8"},
		"M_11": {7920, "[11 10 9 8"},
		"M_12": {95040, "[12 11 10 9 8"},
		"M_22": {443520, "[22 21 20"},
		"M_23": {10200960, "[23 22 21 20"},
		"M_24": {244823040, "[24 23 22 21 20"},
	}
	for _, s := range append(SmallChain(), LargeChain()...) {
		if err := s.Check(); err != nil {
			t.Errorf("%s: %v", s.Name, err)
		}
		w := want[s.Name]
		if n := order(s.All()...); n != w.order {
			t.Errorf("%s has order %d", s.Name, n)
		}
		if o := fmt.Sprint(Transitive(s.All(), s.New)); !strings.HasPrefix(o, w.orbits) {
			t.Errorf("%s has orbits %s", s.Name, o)
		}
		// The stabilizer of the new point is the old group and not larger.
		if order(FixedBy(s.All(), s.New)...) != order(s.Gens...) {
			t.Errorf("%s: wrong stabilizer", s.Name)
		}
		if !one(s.H, s.H) || !one(s.G, s.H, s.G, s.H, s.G, s.H) || !one(s.G, s.G) && s.Name != "M_10" {
			t.Errorf("%s: a relation fails", s.Name)
		}
	}
	if n := order(LargeChain()[0].Gens...); n != 20160 {
		t.Errorf("the group on the plane has order %d", n)
	}
}

// The relations by hand for the group of order 72 and its extensions.
func TestNinePoints(t *testing.T) {
	a, b := Quaternion()
	if q := Elements([]perm.Perm{a, b}); len(q) != 8 || len(Involutions(q)) != 1 {
		t.Error("a and b do not generate a quaternion group")
	}
	s := SmallChain()
	if order(s[0].Gens...) != 72 {
		t.Error("the group on nine points does not have order 72")
	}
	h1, h2, h3 := s[0].H, s[1].H, s[2].H
	text := func(exponents string) string { // exponents k to the printed numbers k+2
		return strings.Map(func(r rune) rune {
			if r >= '0' && r <= '7' {
				return r + 2
			}
			return r
		}, exponents)
	}
	// Inside the eight powers of z, without the added points.
	inner := func(p perm.Perm) string {
		q := perm.Identity(12)
		for k := 1; k < 9; k++ {
			q[k] = p[k]
		}
		return q.String()
	}
	for _, c := range []struct {
		name, want string
		p          perm.Perm
	}{
		{"h1", "(1 7)(2 6)(3 5)", h1},
		{"h2", "(1 2)(3 7)(5 6)", h2},
		{"h3", "(1 3)(2 6)(5 7)", h3},
		{"h1 h2", "(1 6 3)(2 7 5)", product(h1, h2)},
		{"h2 h3", "(1 7 6)(2 5 3)", product(h2, h3)},
	} {
		if got := inner(c.p); got != perm.MustParse(text(c.want), 12).String() {
			t.Errorf("%s: %s", c.name, got)
		}
	}
	if !perm.Equal(product(h2, a, h2), b) || !perm.Equal(product(h2, b, h2), a) {
		t.Error("h2 does not exchange a and b")
	}
	if !one(h3, a, h3, a) || !perm.Equal(product(h3, b, h3), product(a, b)) {
		t.Error("h3 does not act on the quaternion group as stated")
	}
	for c := range 9 {
		if !perm.Equal(product(h2, Shift(c), h2), Shift(h2[c])) || !perm.Equal(product(h3, Shift(c), h3), Shift(h3[c])) {
			t.Error("h2 or h3 does not normalize the translations")
		}
	}
	if !one(h1, h3, h1, h3) {
		t.Error("h1 and h3 do not commute")
	}
}

// rename returns the permutation with the point i called name[i].
func rename(name []int, p perm.Perm) perm.Perm {
	q := make(perm.Perm, len(p))
	for i := range p {
		q[name[i]] = name[p[i]]
	}
	return q
}

// The two shuffles of Section 1.1 generate the group M_12 of Section 11.3
// after the cards have got the names of the points.
func TestShuffles(t *testing.T) {
	m12 := permgroup.New(12, SmallChain()[2].All())
	name := []int{11, 0, 7, 6, 2, 9, 1, 4, 10, 5, 8, 3}
	var gens []perm.Perm
	for _, s := range permgroup.Shuffles() {
		gens = append(gens, rename(name, s))
		if !m12.Contains(gens[len(gens)-1]) {
			t.Error("a shuffle is not in M_12")
		}
	}
	if order(gens...) != 95040 {
		t.Error("the shuffles do not generate M_12")
	}
}

func eleven() (a, b, c perm.Perm) {
	return perm.MustParse("(1 2 3 4 5 6 7 8 9 10 11)", 12), perm.MustParse("(3 7 11 8)(4 10 5 6)", 12),
		perm.MustParse("(1 12)(2 9)(3 10 11 6)(4 7 5 8)", 12)
}

// together returns the permutations of a disjoint union.
func together(p, q perm.Perm) perm.Perm {
	r := make(perm.Perm, 0, len(p)+len(q))
	r = append(r, p...)
	for _, x := range q {
		r = append(r, x+len(p))
	}
	return r
}

// The exercises on the two kinds of M_11 in M_12.
func TestTwoEleven(t *testing.T) {
	a, b, c := eleven()
	if order(a, b) != 7920 || order(a, c) != 7920 || order(a, b, c) != 95040 {
		t.Error("wrong orders")
	}
	if o := fmt.Sprint(Transitive([]perm.Perm{a, c}, 11)); !strings.HasPrefix(o, "[12 11 10 6") {
		t.Error("orbits", o)
	}
	name := []int{0, 7, 2, 10, 4, 5, 9, 8, 6, 1, 3, 11}
	m12 := permgroup.New(12, SmallChain()[2].All())
	for _, s := range []perm.Perm{a, b, c} {
		if !m12.Contains(rename(name, s)) {
			t.Error("not in M_12")
		}
	}
	// a -> a^-1, b -> c is an isomorphism: the group of pairs is not larger.
	if order(together(a, a.Inv()), together(b, c)) != 7920 {
		t.Error("the two groups are not isomorphic in this way")
	}
	// The stabilizer of a point is PSL_2(11).
	fixed := FixedBy([]perm.Perm{a, c}, 11)
	v := perm.MustParse("(2 4)(3 9)(5 10)(7 11)", 12)
	if order(fixed...) != 660 || !permgroup.New(12, fixed).Contains(v) || order(a, v) != 660 {
		t.Error("wrong stabilizer")
	}
	f := linear.NewField(11, 1)
	m := f.OnPoints(linear.Mat{{1, 1}, {0, 1}}, linear.Mat{{0, 5}, {2, 0}})
	if order(m...) != 660 || order(together(a, m[0]), together(v, m[1])) != 660 {
		t.Error("the stabilizer is not PSL_2(11) in this way")
	}
}

// The counts in the proof that M_11 is simple, and its involutions.
func TestElevenSimple(t *testing.T) {
	list := Elements(SmallChain()[1].All())
	count, fixed := map[int]int{}, map[int]int{}
	for _, g := range list {
		count[g.Order()]++
		if g.Order() == 2 {
			f := 0
			for x := range 11 {
				if g[x] == x {
					f++
				}
			}
			fixed[f]++
		}
	}
	if !maps.Equal(fixed, map[int]int{3: 165}) {
		t.Error("involutions", fixed)
	}
	if count[11] != 1440 { // 144 subgroups of order 11
		t.Error("elements of order 11:", count[11])
	}
}

// The blocks of six points in the exercise on five points in one block.
func TestBlocks(t *testing.T) {
	gens := SmallChain()[2].All()
	key := func(b []int) string { slices.Sort(b); return fmt.Sprint(b) }
	start := []int{0, 1, 5, Inf1, Inf2, Inf3}
	list, seen := [][]int{start}, map[string]bool{key(start): true}
	for i := 0; i < len(list); i++ {
		for _, g := range gens {
			var c []int
			for _, x := range list[i] {
				c = append(c, g[x])
			}
			if k := key(c); !seen[k] {
				seen[k] = true
				list = append(list, c)
			}
		}
	}
	fives := map[string]int{}
	for _, b := range list {
		for i := range b {
			fives[key(append(slices.Clone(b[:i]), b[i+1:]...))]++
		}
	}
	if len(list) != 132 || len(fives) != 792 {
		t.Error(len(list), "blocks,", len(fives), "sets of five points")
	}
	a, b := Quaternion()
	ab := product(a, a)
	if !perm.Equal(ab, product(b, b)) || ab[1] != 5 {
		t.Error("a^2 is not y -> -y")
	}
}

func psl2(q int) []perm.Perm {
	p, e := PrimePower(big.NewInt(int64(q)))
	f := linear.NewField(int(p.Int64()), e)
	return f.OnPoints(f.SL(2)...)
}

// The pairs of involutions in A_5 and PSL_2(8).
func TestPairs(t *testing.T) {
	a5 := []perm.Perm{perm.MustParse("(1 2 3)", 5), perm.MustParse("(1 2 3 4 5)", 5)}
	for _, c := range []struct {
		name  string
		gens  []perm.Perm
		t     int
		pairs map[int]int
	}{
		{"A_5", a5, 15, map[int]int{1: 15, 2: 30, 3: 60, 5: 120}},
		{"PSL_2(8)", psl2(8), 63, map[int]int{1: 63, 2: 378, 3: 504, 7: 1512, 9: 1512}},
	} {
		us := Involutions(Elements(c.gens))
		if got := Pairs(us); len(us) != c.t || !maps.Equal(got, c.pairs) {
			t.Errorf("%s: %d involutions, pairs %v", c.name, len(us), got)
		}
	}
}

// The centralizers of involutions in PSL_2(q): one class, order q or q -+ 1.
func TestCentralizers(t *testing.T) {
	for _, q := range []int{4, 5, 7, 8, 9, 11, 13, 16, 17} {
		list := Elements(psl2(q))
		want := q
		switch q % 4 {
		case 1:
			want = q - 1
		case 3:
			want = q + 1
		}
		us := Involutions(list)
		if len(us)*want != len(list) {
			t.Errorf("q = %d: %d involutions", q, len(us))
		}
		n := 0
		for _, g := range list {
			if perm.Equal(product(g, us[0]), product(us[0], g)) {
				n++
			}
		}
		if n != want {
			t.Errorf("q = %d: centralizer of order %d", q, n)
		}
	}
}

// The groups PSL_3(3) and M_11 have one class of involutions, and the
// centralizer of an involution is GL_2(3) in both.
func TestSameCentralizer(t *testing.T) {
	f := linear.NewField(3, 1)
	var gl []perm.Perm // two generators of GL_2(3) on the vectors other than 0
	for _, m := range []linear.Mat{{{1, 1}, {0, 1}}, {{0, 1}, {1, 0}}, {{2, 0}, {0, 1}}} {
		p := make(perm.Perm, 8)
		for x := range 8 {
			v := f.Apply(m, []int{(x + 1) / 3, (x + 1) % 3})
			p[x] = 3*v[0] + v[1] - 1
		}
		gl = append(gl, p)
	}
	gl = []perm.Perm{product(gl[0], gl[1]), gl[2]}
	if order(gl...) != 48 {
		t.Fatal("not generators of GL_2(3):", order(gl...))
	}
	for name, gens := range map[string][]perm.Perm{"PSL_3(3)": f.OnPoints(f.SL(3)...), "M_11": SmallChain()[1].All()} {
		list := Elements(gens)
		us := Involutions(list)
		var c []perm.Perm
		for _, g := range list {
			if perm.Equal(product(g, us[0]), product(us[0], g)) {
				c = append(c, g)
			}
		}
		if len(c) != 48 || len(us)*48 != len(list) {
			t.Errorf("%s: %d involutions, centralizer of order %d", name, len(us), len(c))
		}
		found := false
		for _, x := range c {
			for _, y := range c {
				if !found && x.Order() == gl[0].Order() && y.Order() == 2 && order(x, y) == 48 {
					found = order(together(gl[0], x), together(gl[1], y)) == 48
				}
			}
		}
		if !found {
			t.Errorf("%s: the centralizer is not GL_2(3)", name)
		}
	}
}

// alg:cfsg-recognize on generators.
func TestNameGroup(t *testing.T) {
	r := rand.New(rand.NewPCG(11, 15))
	plane := linear.NewField(2, 2)
	a, b, c := eleven()
	for _, s := range []struct {
		want string
		gens []perm.Perm
	}{
		{"A_8", []perm.Perm{perm.MustParse("(1 2 3)", 8), perm.MustParse("(2 3 4 5 6 7 8)", 8)}},
		{"PSL_3(4)", plane.OnPoints(plane.SL(3)...)},
		{"M_12", permgroup.Shuffles()},
		{"M_11", []perm.Perm{a, b}},
		{"M_11", []perm.Perm{a, c}},
		{"M_24", LargeChain()[2].All()},
		{"PSL_2(8)", psl2(8)},
	} {
		if got := NameGroup(s.gens, r); fmt.Sprint(got) != "["+s.want+"]" {
			t.Errorf("%v instead of %s", got, s.want)
		}
	}
	// The share of the elements of order 15.
	count := func(gens []perm.Perm) (n int) {
		for _, g := range Elements(gens) {
			if g.Order() == 15 {
				n++
			}
		}
		return n
	}
	if n := count([]perm.Perm{perm.MustParse("(1 2 3)", 8), perm.MustParse("(2 3 4 5 6 7 8)", 8)}); n != 2688 {
		t.Error("A_8 has", n, "elements of order 15")
	}
	if n := count(plane.OnPoints(plane.SL(3)...)); n != 0 {
		t.Error("PSL_3(4) has", n, "elements of order 15")
	}
}

// The affine group on eight points: four points of a plane.
func TestAffineEight(t *testing.T) {
	var gens []perm.Perm
	f := linear.NewField(2, 1)
	for _, m := range f.SL(3) {
		p := make(perm.Perm, 8)
		for x := range 8 {
			v := f.Apply(m, []int{x & 1, x >> 1 & 1, x >> 2})
			p[x] = v[0] + 2*v[1] + 4*v[2]
		}
		gens = append(gens, p)
	}
	shift := make(perm.Perm, 8)
	for x := range 8 {
		shift[x] = x ^ 1
	}
	gens = append(gens, shift)
	if order(gens...) != 1344 {
		t.Fatal("wrong order")
	}
	for _, xyz := range [][3]int{{0, 1, 2}, {1, 2, 4}, {7, 3, 6}} {
		var fixed [8]int
		n := 0
		for _, g := range Elements(gens) {
			if g[xyz[0]] == xyz[0] && g[xyz[1]] == xyz[1] && g[xyz[2]] == xyz[2] {
				n++
				for x := range 8 {
					if g[x] == x {
						fixed[x]++
					}
				}
			}
		}
		all := 0
		for x := range 8 {
			if fixed[x] == n {
				all++
			}
		}
		if n != 4 || all != 4 {
			t.Errorf("%v: stabilizer of order %d with %d fixed points", xyz, n, all)
		}
	}
}

// The numbers of nonabelian simple groups below 10^3, ..., 10^8.
func TestBelow(t *testing.T) {
	for _, c := range []struct {
		limit          int64
		groups, orders int
	}{
		{1e3, 5, 5}, {1e4, 16, 16}, {1e5, 31, 30}, {1e6, 56, 55}, {1e7, 97, 96}, {1e8, 161, 160},
	} {
		orders := map[string]bool{}
		list := Below(c.limit)
		for _, s := range list {
			orders[s.Order.String()] = true
		}
		if len(list) != c.groups || len(orders) != c.orders {
			t.Errorf("below %d: %d groups, %d orders", c.limit, len(list), len(orders))
		}
	}
	var others, sizes []string
	psl2, alternating := 0, 0
	for _, s := range Below(1e6) {
		switch {
		case strings.HasPrefix(s.Name, "PSL_2("):
			psl2++
		case strings.HasPrefix(s.Name, "A_"):
			alternating++
		case !strings.Contains(s.Name, "("):
			others = append(others, s.Name)
			sizes = append(sizes, s.Order.String())
		}
	}
	if fmt.Sprint(others, sizes) != "[M_11 M_12 J_1 M_22 J_2] [7920 95040 175560 443520 604800]" {
		t.Error(others, sizes)
	}
	if psl2 != 37 || alternating != 5 {
		t.Error(psl2, "groups PSL_2(q) and", alternating, "alternating groups")
	}
}

// The formulas agree with the program of Chapter 9.
func TestFormulas(t *testing.T) {
	n := 0
	for _, f := range families(new(big.Int).Exp(big.NewInt(10), big.NewInt(60), nil)) {
		for _, q := range []int{2, 3, 4, 5, 7, 8, 9} {
			if f.Kind == "B" && q%2 == 0 {
				continue
			}
			b := big.NewInt(int64(q))
			x := f.Universal(b)
			x.Div(x, big.NewInt(int64(f.Center(b))))
			if x.Cmp(classical.Simple(f.Kind, f.M, q)) != 0 {
				t.Errorf("%v, q = %d: %v", f, q, x)
			}
			n++
		}
	}
	if n < 100 {
		t.Error("only", n, "tests")
	}
}

func TestRecognize(t *testing.T) {
	number := func(s string) *big.Int { n, _ := new(big.Int).SetString(s, 10); return n }
	for _, c := range []struct{ n, want string }{
		{"60", "[A_5]"},
		{"168", "[PSL_2(7)]"},
		{"360", "[A_6]"},
		{"720", "[]"},
		{"20160", "[A_8 PSL_3(4)]"},
		{"25920", "[PSp_4(3)]"},
		{"25921", "[]"},
		{"17971200", "[2F_4(2)']"},
		{"4585351680", "[PSp_6(3) PΩ_7(3)]"},
		{"244823040", "[M_24]"},
	} {
		if got := fmt.Sprint(Recognize(number(c.n))); got != c.want {
			t.Errorf("order %s: %s", c.n, got)
		}
	}
	for _, s := range append(Below(1e8), Sporadic()...) {
		if got := Recognize(s.Order); !slices.Contains(got, s.Name) || len(got) != 1 && s.Order.Int64() != 20160 {
			t.Errorf("%s: %v", s.Name, got)
		}
	}
	// thm:cfsg-orders for all orders below 10^20.
	groups := map[string][]string{}
	for _, f := range families(number("100000000000000000000")) {
		if f.Kind == "A" && f.M == 1 {
			continue // too many values of q
		}
		for k := int64(2); ; k++ {
			q := big.NewInt(k)
			n := f.Universal(q)
			n.Div(n, big.NewInt(int64(f.Center(q))))
			if n.Cmp(number("100000000000000000000")) > 0 {
				break
			}
			if p, e := PrimePower(q); e > 0 && f.allowed(q, p, e) {
				groups[n.String()] = append(groups[n.String()], f.Name(q))
			}
		}
	}
	for n, names := range groups {
		if len(names) > 1 && !(len(names) == 2 && strings.HasPrefix(names[0], "PΩ_") && strings.HasPrefix(names[1], "PSp_")) {
			t.Errorf("order %s: %v", n, names)
		}
	}
}

// The table of the sporadic groups.
func TestSporadic(t *testing.T) {
	list := Sporadic()
	if len(list) != 26 || fmt.Sprint(Pariahs()) != "[J_1 J_3 J_4 Ly Ru O'N]" {
		t.Error(len(list), Pariahs())
	}
	at := map[string]string{}
	for _, s := range list {
		at[s.Name] = s.Order.String()
	}
	for name, want := range map[string]string{
		"M_11": "7920", "M_12": "95040", "M_22": "443520", "M_23": "10200960", "M_24": "244823040",
		"J_1": "175560", "J_2": "604800",
		"M": "808017424794512875886459904961710757005754368000000000",
	} {
		if at[name] != want {
			t.Errorf("%s: %s", name, at[name])
		}
	}
	// A quotient of a subgroup has an order that divides the order.
	monster := list[25].Order
	for _, s := range list[:25] {
		if new(big.Int).Mod(monster, s.Order).Sign() != 0 != slices.Contains([]string{"J_4", "Ly"}, s.Name) {
			t.Error(s.Name)
		}
	}
}
