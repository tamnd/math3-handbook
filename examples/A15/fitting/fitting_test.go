package fitting

import (
	"fmt"
	"maps"
	"slices"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// orders gives the orders of the elements.
func (g *Group) orders() []int {
	out := make([]int, len(g.Elems))
	for i, x := range g.Elems {
		out[i] = x.Order()
	}
	return out
}

// nilpotent counts, for each prime p, the elements of h whose order is a
// power of p. The subgroup h is nilpotent if and only if this is the p-part
// of its order.
func nilpotent(h Set, orders []int) bool {
	n := h.Len()
	for _, p := range primes(n) {
		part, count := 1, 0
		for n%(part*p) == 0 {
			part *= p
		}
		for i, in := range h {
			if in && part%orders[i] == 0 {
				count++
			}
		}
		if count != part {
			return false
		}
	}
	return true
}

func (s Set) key() string {
	b := make([]byte, len(s)/8+1)
	for i, in := range s {
		if in {
			b[i/8] |= 1 << (i % 8)
		}
	}
	return string(b)
}

// conjugate returns shs^{-1}.
func (g *Group) conjugate(s int, h Set) Set {
	out := make(Set, len(h))
	for _, x := range h.List() {
		out[g.Conj(s, x)] = true
	}
	return out
}

// subgroups returns one subgroup of each class of conjugate subgroups and
// the sizes of the classes.
func (g *Group) subgroups() (reps []Set, sizes []int) {
	seen := map[string]bool{}
	add := func(h Set) {
		if seen[h.key()] {
			return
		}
		seen[h.key()] = true
		class := []Set{h}
		for k := 0; k < len(class); k++ {
			for _, s := range g.Gens {
				if c := g.conjugate(s, class[k]); !seen[c.key()] {
					seen[c.key()] = true
					class = append(class, c)
				}
			}
		}
		reps, sizes = append(reps, h), append(sizes, len(class))
	}
	add(g.One())
	for k := 0; k < len(reps); k++ {
		_, few := g.Span(reps[k].List()...)
		for x := range g.Elems {
			if !reps[k][x] {
				h, _ := g.Span(append(slices.Clone(few), x)...)
				add(h)
			}
		}
	}
	return reps, sizes
}

// group makes the subgroup h a group of its own.
func (g *Group) group(h Set) *Group {
	_, few := g.Span(h.List()...)
	var gens []perm.Perm
	for _, x := range few {
		gens = append(gens, g.Elems[x])
	}
	return New(len(g.Elems[0]), gens)
}

type example struct {
	name string
	g    *Group
	want string // the orders of G, F(G), the components, F^*(G), the radical
}

// affine returns the group of the maps v -> Av+b on the p^2 vectors, for the
// matrices A that ms generate.
func affine(p int, ms ...Mat) *Group {
	maps := []func(x, y int) (int, int){
		func(x, y int) (int, int) { return x + 1, y },
		func(x, y int) (int, int) { return x, y + 1 },
	}
	for _, m := range ms {
		maps = append(maps, func(x, y int) (int, int) { return m[0]*x + m[1]*y, m[2]*x + m[3]*y })
	}
	var gens []perm.Perm
	for _, f := range maps {
		g := make(perm.Perm, p*p)
		for v := range g {
			x, y := f(v/p, v%p)
			g[v] = x%p*p + y%p
		}
		gens = append(gens, g)
	}
	return New(p*p, gens)
}

func examples() []example {
	return []example{
		{"S_3", Parse(3, "(1 2 3); (1 2)"), "6 3 [] 3 6"},
		{"S_4", Parse(4, "(1 2 3 4); (1 2)"), "24 4 [] 4 24"},
		{"GL_2(3)", Linear(3, upper, lower, Mat{2, 0, 0, 1}), "48 8 [] 8 48"},
		{"order 21", Parse(7, "(1 2 3 4 5 6 7); (2 3 5)(4 7 6)"), "21 7 [] 7 21"},
		{"S_5", Parse(5, "(1 2 3 4 5); (1 2)"), "120 1 [60] 60 1"},
		{"SL_2(5)", Linear(5, upper, lower), "120 2 [120] 120 2"},
		{"SL_2(5) and an element of order 4", Linear(5, upper, lower, Mat{2, 0, 0, 2}), "240 4 [120] 240 4"},
		{"GL_2(5)", Linear(5, upper, lower, Mat{2, 0, 0, 1}), "480 4 [120] 240 4"},
		{"A_5 x S_4", Parse(9, "(1 2 3 4 5); (1 2 3); (6 7 8 9); (6 7)"), "1440 4 [60] 240 24"},
		{"A_5 wr 2", Parse(10, "(1 2 3 4 5); (1 2 3); (1 6)(2 7)(3 8)(4 9)(5 10)"), "7200 1 [60 60] 3600 1"},
		{"SL_2(5) o SL_2(5)", CentralProduct(), "7200 2 [120 120] 7200 2"},
		{"S_4 x S_3", Parse(7, "(1 2 3 4); (1 2); (5 6 7); (5 6)"), "144 12 [] 12 144"},
		{"A_4 x S_3", Parse(7, "(1 2 3); (2 3 4); (5 6 7); (5 6)"), "72 12 [] 12 72"},
		{"S_6", Parse(6, "(1 2 3 4 5 6); (1 2)"), "720 1 [360] 360 1"},
		{"the maps v -> Av+b", affine(5, upper, lower), "3000 25 [] 25 50"},
	}
}

func TestExamples(t *testing.T) {
	for _, e := range examples() {
		g, one := e.g, e.g.One()
		var parts []int
		for _, k := range g.Components() {
			parts = append(parts, k.Len())
		}
		star := g.Star()
		got := fmt.Sprint(len(g.Elems), g.Fitting(one).Len(), parts, star.Len(), g.Radical().Len())
		if got != e.want {
			t.Errorf("%s: %s, want %s", e.name, got, e.want)
		}
		if !g.Centralizer(star).In(star) {
			t.Errorf("%s: F^* does not contain its centralizer", e.name)
		}
		// F(G) is the set of the x whose normal closure is nilpotent.
		orders, fit, seen := g.orders(), g.Fitting(one), make(Set, len(star))
		for x := range g.Elems {
			if seen[x] {
				continue
			}
			for _, y := range g.Class(x) {
				seen[y] = true
			}
			if nilpotent(g.Closure(g.Gens, x), orders) != fit[x] {
				t.Errorf("%s: the Fitting subgroup is wrong at %v", e.name, g.Elems[x])
			}
		}
	}
}

func TestDihedral(t *testing.T) {
	for n := 3; n <= 32; n++ {
		r, s := make(perm.Perm, n), make(perm.Perm, n)
		for i := range n {
			r[i], s[i] = (i+1)%n, (n-i)%n
		}
		want := n
		if n&(n-1) == 0 {
			want = 2 * n
		}
		if g := New(n, []perm.Perm{r, s}); len(g.Elems) != 2*n || g.Fitting(g.One()).Len() != want {
			t.Errorf("n = %d: the Fitting subgroup is wrong", n)
		}
	}
}

// The matrix scalars 2 and -1 of the example with SL_2(5).
func TestCentralizers(t *testing.T) {
	g := Linear(5, upper, lower, Mat{2, 0, 0, 2})
	layer, fit := g.Layer(), g.Fitting(g.One())
	if g.Centralizer(fit).Len() != 240 || g.Centralizer(layer).Len() != 4 || Meet(fit, layer).Len() != 2 {
		t.Error("the centralizers of F and E are wrong")
	}
	h := Parse(9, "(1 2 3 4 5); (1 2 3); (6 7 8 9); (6 7)")
	if h.Centralizer(h.Fitting(h.One())).Len() != 240 || h.Centralizer(h.Layer()).Len() != 24 {
		t.Error("the centralizers in A_5 x S_4 are wrong")
	}
}

func TestPSeries(t *testing.T) {
	// The p'-core of G/N is the product of the q-cores of the solvable group
	// O_{p'}; here it grows by the q-cores for the primes q other than p.
	prime := func(g *Group, p int, n Set) Set {
		for {
			m := n
			for _, q := range primes(len(g.Elems)) {
				if q != p {
					m = g.Join(m, g.PCore(q, m))
				}
			}
			if m.Len() == n.Len() {
				return n
			}
			n = m
		}
	}
	g := Parse(7, "(1 2 3); (2 3 4); (5 6 7); (5 6)")
	for p, want := range map[int]string{2: "[3 24 72 72]", 3: "[4 36 72 72]"} {
		var sizes []int
		n := g.One()
		for range 2 {
			n = prime(g, p, n)
			sizes = append(sizes, n.Len())
			n = g.PCore(p, n)
			sizes = append(sizes, n.Len())
		}
		if fmt.Sprint(sizes) != want {
			t.Errorf("p = %d: %v", p, sizes)
		}
	}
	// The last theorem of Section 7.6 for all p-subgroups of S_4 x S_3, and
	// its failure in S_5.
	check := func(g *Group, p int) bool {
		orders := g.orders()
		reps, _ := g.subgroups()
		all := prime(g, p, g.One())
		for _, r := range reps {
			n := r.Len()
			for n%p == 0 {
				n /= p
			}
			if n > 1 {
				continue
			}
			norm := make(Set, len(r))
			for x := range norm {
				norm[x] = g.conjugate(x, r).In(r)
			}
			// O_{p'}(N) for a solvable N: the p'-elements whose closure in N
			// has order prime to p.
			_, few := g.Span(norm.List()...)
			for x, in := range norm {
				if in && orders[x]%p != 0 && g.Closure(few, x).Len()%p != 0 && !all[x] {
					return false
				}
			}
		}
		return true
	}
	h := Parse(7, "(1 2 3 4); (1 2); (5 6 7); (5 6)")
	if !check(h, 2) || !check(h, 3) || !check(g, 2) || !check(g, 3) {
		t.Error("the theorem on p-local subgroups fails")
	}
	if check(Parse(5, "(1 2 3 4 5); (1 2)"), 2) {
		t.Error("S_5 has no 2-local subgroup with a larger core")
	}
}

func TestBaer(t *testing.T) {
	s6 := Parse(6, "(1 2 3 4 5 6); (1 2)")
	reps, sizes := s6.subgroups()
	total := 0
	for _, n := range sizes {
		total += n
	}
	if len(reps) != 56 || total != 1455 {
		t.Fatalf("S_6 has %d classes of %d subgroups", len(reps), total)
	}
	list := []*Group{Linear(3, upper, lower, Mat{2, 0, 0, 1}), Linear(5, upper, lower)}
	for _, h := range reps {
		list = append(list, s6.group(h))
	}
	for _, g := range list {
		orders, fit := g.orders(), g.Fitting(g.One())
		seen := make(Set, len(orders))
		for x := range orders {
			if seen[x] {
				continue
			}
			all := true
			for _, y := range g.Class(x) {
				seen[y] = true
				h, _ := g.Span(x, y)
				all = all && nilpotent(h, orders)
			}
			if all != fit[x] {
				t.Fatalf("Baer's theorem fails in a group of order %d", len(orders))
			}
		}
	}
}

func TestSubnormal(t *testing.T) {
	g := Parse(8, "(1 2 3 4 5 6 7 8); (2 8)(3 7)(4 6)")
	reps, sizes := g.subgroups()
	count := map[string]int{}
	for i, h := range reps {
		steps := 0
		_, few := g.Span(h.List()...)
		for up := g.All(); up.Len() > h.Len(); steps++ {
			_, by := g.Span(up.List()...)
			next := g.Closure(by, few...)
			if next.Len() == up.Len() {
				t.Fatal("a subgroup of D_8 is not subnormal")
			}
			up = next
		}
		count[fmt.Sprintf("order %d, %d steps", h.Len(), steps)] += sizes[i]
	}
	want := map[string]int{"order 1, 1 steps": 1, "order 2, 1 steps": 1, "order 2, 3 steps": 8, "order 4, 1 steps": 1,
		"order 4, 2 steps": 4, "order 8, 1 steps": 3, "order 16, 0 steps": 1}
	if !maps.Equal(count, want) {
		t.Error(count)
	}
}

func cycleType(p perm.Perm) string {
	var l []string
	for _, c := range p.Cycles() {
		if len(c) > 1 {
			l = append(l, fmt.Sprint(len(c)))
		}
	}
	slices.Sort(l)
	return strings.Join(l, " ")
}

func TestTotals(t *testing.T) {
	if len(Synthemes()) != 15 || len(Totals()) != 6 {
		t.Fatal("wrong numbers of pairings or totals")
	}
	g := Parse(6, "(1 2 3 4 5 6); (1 2)")
	images, change, sizes := map[string]bool{}, map[string]string{}, map[string]int{}
	phi := make([]perm.Perm, len(g.Elems))
	for i, x := range g.Elems {
		phi[i] = OnTotals(x)
		images[phi[i].Key()] = true
		a, b := cycleType(x), cycleType(phi[i])
		if old, ok := change[a]; ok && old != b {
			t.Errorf("the class %s has images of two types", a)
		}
		change[a] = b
		sizes[a]++
	}
	if len(images) != 720 {
		t.Error("the action on the totals is not faithful")
	}
	for i := range g.Elems {
		for _, s := range g.Gens {
			if !perm.Equal(phi[g.Mul(s, i)], perm.Mul(phi[s], phi[i])) {
				t.Fatal("not a homomorphism")
			}
		}
	}
	want := map[string]string{"": "", "2": "2 2 2", "2 2 2": "2", "2 2": "2 2", "3": "3 3", "3 3": "3", "4": "4", "2 4": "2 4", "5": "5", "6": "2 3", "2 3": "6"}
	if !maps.Equal(change, want) {
		t.Error(change)
	}
	if sizes["2"] != 15 || sizes["2 2 2"] != 15 || sizes["3"] != 40 || sizes["3 3"] != 40 || sizes["6"] != 120 || sizes["2 3"] != 120 ||
		sizes["2 2"] != 45 || sizes["4"] != 90 || sizes["2 4"] != 90 || sizes["5"] != 144 {
		t.Error(sizes)
	}
	// The examples of Section 7.7.
	for in, out := range map[string]string{"(1 2)": "(1 2)(3 4)(5 6)", "(1 2)(3 4)(5 6)": "(1 2)", "(1 2 3)": "(1 4 5)(2 6 3)"} {
		if got := OnTotals(perm.MustParse(in, 6)).String(); got != out {
			t.Errorf("%s goes to %s", in, got)
		}
	}
}

// autA6 returns Aut(A_6) on the 6 points and the 6 totals: S_6 together with
// one element that exchanges the two sets.
func autA6(t *testing.T) *Group {
	var gens []perm.Perm
	pair := func(x perm.Perm) perm.Perm {
		out := append(perm.Perm{}, x...)
		for _, i := range OnTotals(x) {
			out = append(out, i+6)
		}
		return out
	}
	s6 := Parse(6, "(1 2 3 4 5 6); (1 2)")
	for _, x := range s6.Gens {
		gens = append(gens, pair(s6.Elems[x]))
	}
	for _, a := range s6.Elems {
		good := true
		for _, x := range s6.Gens {
			y := s6.Elems[x]
			good = good && perm.Equal(OnTotals(OnTotals(y)), perm.Mul(a, perm.Mul(y, a.Inv())))
		}
		if good {
			swap := make(perm.Perm, 12)
			for i := range 6 {
				swap[i], swap[i+6] = a[i]+6, i
			}
			return New(12, append(gens, swap))
		}
	}
	t.Fatal("the square of the outer automorphism is not inner")
	return nil
}

func TestBetween(t *testing.T) {
	g := autA6(t)
	if len(g.Elems) != 1440 {
		t.Fatalf("the group has order %d", len(g.Elems))
	}
	a6, orders := g.Derived(g.All()), g.orders()
	if a6.Len() != 360 || g.Centralizer(a6).Len() != 1 || g.Star().Len() != 360 {
		t.Error("G is not almost simple with F^* = A_6")
	}
	var got []string
	done := g.One()
	_, few := g.Span(a6.List()...)
	for x := range g.Elems {
		if a6[x] || done[x] {
			continue
		}
		h, _ := g.Span(append(slices.Clone(few), x)...)
		if h.Len() != 720 {
			continue
		}
		points, outer := true, map[int]bool{}
		for _, y := range h.List() {
			done[y] = done[y] || !a6[y]
			points = points && g.Elems[y][0] < 6
			if !a6[y] {
				outer[orders[y]] = true
			}
		}
		got = append(got, fmt.Sprint(points, slices.Sorted(maps.Keys(outer))))
	}
	slices.Sort(got)
	if fmt.Sprint(got) != "[false [2 8 10] false [4 8] true [2 4 6]]" {
		t.Error(got)
	}
}

func TestTransitiveSix(t *testing.T) {
	s6 := Parse(6, "(1 2 3 4 5 6); (1 2)")
	reps, _ := s6.subgroups()
	var got []string
	for _, h := range reps {
		orbit := map[int]bool{}
		for _, x := range h.List() {
			orbit[s6.Elems[x][0]] = true
		}
		if len(orbit) < 6 {
			continue
		}
		g := s6.group(h)
		star := g.Star()
		if !g.Centralizer(star).In(star) {
			t.Error("F^* does not contain its centralizer")
		}
		got = append(got, fmt.Sprintf("%3d %2d %3d", h.Len(), g.Fitting(g.One()).Len(), star.Len()))
	}
	slices.Sort(got)
	want := []string{
		"  6  3   3", "  6  6   6", " 12  4   4", " 12  6   6", " 18  9   9", " 24  4   4", " 24  4   4", " 24  8   8",
		" 36  9   9", " 36  9   9", " 48  8   8", " 60  1  60", " 72  9   9", "120  1  60", "360  1 360", "720  1 360",
	}
	if !slices.Equal(got, want) {
		t.Errorf("%d groups\n%s", len(got), strings.Join(got, "\n"))
	}
}
