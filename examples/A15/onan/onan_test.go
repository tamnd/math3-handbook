package onan

import (
	"fmt"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A15/fitting"
	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func find(p []int, x int) int {
	for p[x] != x {
		p[x] = p[p[x]]
		x = p[x]
	}
	return x
}

// connected is a second test of primitivity, by thm:prim-higman: all orbital
// graphs off the diagonal are connected. It returns the rank too.
func connected(gens []perm.Perm) (primitive bool, rank int) {
	n := len(gens[0])
	to := make([]perm.Perm, n) // to[x] sends 0 to x
	to[0] = perm.Identity(n)
	queue := []int{0}
	sub := make([]int, n) // the orbits of the stabilizer of 0
	for x := range sub {
		sub[x] = x
	}
	for i := 0; i < len(queue); i++ {
		x := queue[i]
		for _, s := range gens {
			if y := s[x]; to[y] == nil {
				to[y] = perm.Mul(s, to[x])
				queue = append(queue, y)
			}
		}
	}
	if len(queue) < n {
		return false, 0
	}
	for x := range n { // Schreier's generators of the stabilizer
		for _, s := range gens {
			h, back := perm.Mul(s, to[x]), to[s[x]].Inv()
			for y := range n {
				if a, b := find(sub, y), find(sub, back[h[y]]); a != b {
					sub[b] = a
				}
			}
		}
	}
	orbits := map[int][]int{}
	for z := range n {
		r := find(sub, z)
		orbits[r] = append(orbits[r], z)
	}
	primitive = true
	for _, orbit := range orbits {
		if orbit[0] == 0 {
			continue
		}
		part, parts := make([]int, n), n
		for x := range part {
			part[x] = x
		}
		for x := 0; x < n && parts > 1; x++ { // the arcs from x
			for _, z := range orbit {
				if a, b := find(part, x), find(part, to[x][z]); a != b {
					part[b] = a
					parts--
				}
			}
		}
		primitive = primitive && parts == 1
	}
	return primitive, len(orbits)
}

// check tests primitivity by both methods and returns the rank.
func check(t *testing.T, name string, gens []perm.Perm, want bool) int {
	t.Helper()
	p, rank := connected(gens)
	if q := permgroup.Primitive(gens); p != want || q != want {
		t.Errorf("%s: primitive is %v and %v, want %v", name, p, q, want)
	}
	return rank
}

func order(gens []perm.Perm) int64 { return permgroup.New(len(gens[0]), gens).Order().Int64() }

func TestSmall(t *testing.T) {
	t.Parallel()
	want := map[int]string{ // the numbers of affine and almost simple groups
		5: "3+2", 6: "0+4", 7: "4+3", 8: "3+4", 9: "7+4", 10: "0+9", 11: "4+4", 12: "0+6",
	}
	for n := 5; n <= 12; n++ {
		count := map[Type]int{}
		for _, g := range Small(n) {
			check(t, g.Name, g.Gens, true)
			o := order(g.Gens)
			if o > 50000 { // A_n, S_n and M_12
				count[AlmostSimple]++
				continue
			}
			ty, _ := Find(fitting.New(n, g.Gens))
			count[ty]++
		}
		if s := fmt.Sprintf("%d+%d", count[Affine], count[AlmostSimple]); s != want[n] {
			t.Errorf("degree %d: %s, want %s", n, s, want[n])
		}
	}
}

// For n up to 7 every pair that generates a primitive group generates a
// conjugate of a group of the list, and each group of the list arises.
func TestPairs(t *testing.T) {
	t.Parallel()
	for n := 5; n <= 7; n++ {
		list := Small(n)
		all := fitting.New(n, Symmetric(n))
		seen := make([]bool, len(all.Elems))
		found := map[string]bool{}
		for i := range all.Elems {
			if seen[i] {
				continue
			}
			for _, j := range all.Class(i) {
				seen[j] = true
			}
			for _, b := range all.Elems {
				g := []perm.Perm{all.Elems[i], b}
				if permgroup.Primitive(g) {
					found[fmt.Sprint(order(g))] = true
				}
			}
		}
		want := map[string]bool{}
		for _, g := range list {
			want[fmt.Sprint(order(g.Gens))] = true
		}
		if len(want) != len(list) || fmt.Sprint(want) != fmt.Sprint(found) {
			t.Errorf("degree %d: orders %v, want %v", n, found, want)
		}
	}
}

// a5 returns A_5 as a listed group and the conjugation by (1 2).
func a5() (*fitting.Group, perm.Perm) {
	t := fitting.New(5, Alternating(5))
	return t, Conjugation(t, perm.MustParse("(1 2)", 5))
}

func TestDiagonalPairs(t *testing.T) {
	t.Parallel()
	a, tau := a5()
	one, swap := perm.Identity(2), perm.Perm{1, 0}
	id := perm.Identity(60)
	socle := DiagonalSocle(a, 2)
	outer := InDiagonal(a, Repeat(tau, 2), one)
	flip := InDiagonal(a, Repeat(id, 2), swap)
	for _, c := range []struct {
		name  string
		more  []perm.Perm
		order int64
		rank  int
	}{
		{"T^2", nil, 3600, 5}, {"with tau", []perm.Perm{outer}, 7200, 4}, {"with swap", []perm.Perm{flip}, 7200, 5},
		{"with both in one", []perm.Perm{perm.Mul(outer, flip)}, 7200, 4}, {"W", []perm.Perm{outer, flip}, 14400, 4},
	} {
		gens := append(slices.Clone(socle), c.more...)
		if r := check(t, c.name, gens, true); r != c.rank || order(gens) != c.order {
			t.Errorf("%s: order %d and rank %d", c.name, order(gens), r)
		}
		if ty, k := Find(fitting.New(60, gens)); ty != Diagonal || k != 2 {
			t.Errorf("%s: %v, %d", c.name, ty, k)
		}
	}
}

func TestProducts(t *testing.T) {
	t.Parallel()
	s2 := []perm.Perm{{1, 0}}
	five := []perm.Perm{line(5, 1, 1)}
	check(t, "Z/5 wr S_2", Wreath(five, s2), false)
	check(t, "S_2 wr S_3", Wreath(s2, Symmetric(3)), false)
	check(t, "S_5 x S_5", Wreath(Symmetric(5), []perm.Perm{{0, 1}}), false)
	check(t, "AGL_1(5) wr S_2", Wreath([]perm.Perm{line(5, 1, 1), line(5, 2, 0)}, s2), true)
	for m := 5; m <= 7; m++ {
		if r := check(t, "S_m wr S_2", Wreath(Symmetric(m), s2), true); r != 3 {
			t.Errorf("S_%d wr S_2 has rank %d", m, r)
		}
	}
	if r := check(t, "S_5 wr S_3", Wreath(Symmetric(5), Symmetric(3)), true); r != 4 {
		t.Errorf("S_5 wr S_3 has rank %d", r)
	}
	// Socle A_5 x A_5 on 25, 36 and 100 points: the four groups G above it.
	for _, y := range []struct {
		m    int
		even []perm.Perm
		odd  perm.Perm
	}{
		{5, Alternating(5), perm.MustParse("(1 2)", 5)},
		{6, square(permgroup.PGL2(5)), permgroup.PGL2(5)[1]},
		{10, onPairs(Alternating(5)), permgroup.OnPairs(perm.MustParse("(1 2)", 5))},
	} {
		one := perm.Identity(y.m)
		socle := Wreath(y.even, []perm.Perm{{0, 1}})
		flip := InProduct([]perm.Perm{one, one}, perm.Perm{1, 0})
		left := InProduct([]perm.Perm{y.odd, one}, perm.Perm{0, 1})
		both := InProduct([]perm.Perm{y.odd, y.odd}, perm.Perm{0, 1})
		for i, more := range [][]perm.Perm{{flip}, {perm.Mul(left, flip)}, {both, flip}, {left, flip}} {
			gens := append(slices.Clone(socle), more...)
			check(t, "socle A_5 x A_5", gens, true)
			if want := []int64{7200, 14400, 14400, 28800}[i]; order(gens) != want {
				t.Errorf("order %d, want %d", order(gens), want)
			}
			if y.m == 10 && i > 0 {
				continue // the lists are long
			}
			if ty, k := Find(fitting.New(y.m*y.m, gens)); ty != Product || k != 2 {
				t.Errorf("degree %d: %v, %d", y.m*y.m, ty, k)
			}
		}
	}
}

func onPairs(gens []perm.Perm) (out []perm.Perm) {
	for _, g := range gens {
		out = append(out, permgroup.OnPairs(g))
	}
	return out
}

// Degree 3600: T^3 with a cycle of order 3 on top, and (T x T) wr S_2.
func TestDegree3600(t *testing.T) {
	t.Parallel()
	a, _ := a5()
	id := Repeat(perm.Identity(60), 3)
	socle := DiagonalSocle(a, 3)
	check(t, "T^3", socle, false)
	swap := append(slices.Clone(socle), InDiagonal(a, id, perm.Perm{1, 0, 2}))
	check(t, "T^3 with a swap", swap, false)
	cyc := append(slices.Clone(socle), InDiagonal(a, id, perm.Perm{1, 2, 0}))
	check(t, "T^3 with a 3-cycle", cyc, true)
	pro := Wreath(DiagonalSocle(a, 2), []perm.Perm{{1, 0}})
	if p, _ := connected(pro); !p {
		t.Error("(T x T) wr S_2 is not primitive")
	}
}

// subgroups lists representatives of the classes of subgroups of g.
func subgroups(g *fitting.Group) (reps []fitting.Set, total int) {
	key := func(h fitting.Set) string { return fmt.Sprint(h.List()) }
	seen := map[string]bool{key(g.One()): true}
	reps, total = []fitting.Set{g.One()}, 1
	for i := 0; i < len(reps); i++ {
		for x := range g.Elems {
			if reps[i][x] {
				continue
			}
			h := g.Join(reps[i])
			h, _ = g.Span(append(h.List(), x)...)
			if seen[key(h)] {
				continue
			}
			reps = append(reps, h)
			for s := range g.Elems {
				c := make(fitting.Set, len(h))
				for _, y := range h.List() {
					c[g.Conj(s, y)] = true
				}
				if k := key(c); !seen[k] {
					seen[k] = true
					total++
				}
			}
		}
	}
	return reps, total
}

func TestGoursat(t *testing.T) {
	t.Parallel()
	if _, n := subgroups(fitting.Parse(6, "(1 2 3);(1 2);(4 5 6);(4 5)")); n != 60 {
		t.Errorf("S_3 x S_3 has %d subgroups, want 60", n)
	}
}

// The irreducible subgroups of GL_2(5) up to conjugacy give the primitive
// groups of affine type on 25 points.
func TestPlane(t *testing.T) {
	t.Parallel()
	gl := fitting.Linear(5, fitting.Mat{1, 1, 0, 1}, fitting.Mat{1, 0, 1, 1}, fitting.Mat{2, 0, 0, 1})
	reps, _ := subgroups(gl)
	count := 0
	for _, h := range reps {
		gens := []perm.Perm{fromMap(25, func(v int) int { return v/5*5 + (v+1)%5 }),
			fromMap(25, func(v int) int { return (v + 5) % 25 })}
		_, few := gl.Span(h.List()...)
		for _, x := range few {
			gens = append(gens, append(perm.Perm{0}, fromMap(24, func(v int) int { return gl.Elems[x][v] + 1 })...))
		}
		if p, _ := connected(gens); p {
			count++
			if ty, k := Find(fitting.New(25, gens)); ty != Affine || k != 2 {
				t.Errorf("%v, %d", ty, k)
			}
		}
	}
	if len(gl.Elems) != 480 || count != 22 {
		t.Errorf("%d matrices, %d primitive groups, want 480 and 22", len(gl.Elems), count)
	}
}

// twist builds the twisted wreath product for the group K = A_n on n points,
// L the stabilizer of the last point and T = A_5. Trivial makes phi trivial.
func twist(n int, trivial bool) *TwistedWreath {
	t, k := fitting.New(5, Alternating(5)), fitting.New(n, Alternating(n))
	phi := map[int]perm.Perm{}
	for b, p := range k.Elems {
		if p[n-1] != n-1 {
			continue
		}
		phi[b] = perm.Identity(60)
		if !trivial {
			phi[b] = Conjugation(t, p[:5])
		}
	}
	return NewTwisted(t, k, phi)
}

func TestTwisted(t *testing.T) {
	t.Parallel()
	r := rand.New(rand.NewPCG(10, 15))
	w := twist(6, false)
	if w.Degree().String() != "46656000000" || w.Order().String() != "16796160000000" {
		t.Errorf("degree %v, order %v", w.Degree(), w.Order())
	}
	random := func() Elem {
		e := Elem{make([]int, 6), r.IntN(360)}
		for i := range e.F {
			e.F[i] = r.IntN(60)
		}
		return e
	}
	for range 2000 {
		x, y, z := random(), random(), random()
		if fmt.Sprint(w.Mul(w.Mul(x, y), z)) != fmt.Sprint(w.Mul(x, w.Mul(y, z))) {
			t.Fatal("the product is not associative")
		}
		b := r.IntN(360)
		if _, ok := w.phi[b]; ok { // f(ab) = phi(b)^{-1}(f(a))
			if w.Value(x.F, w.K.Mul(x.A, b)) != w.phi[b].Inv()[w.Value(x.F, x.A)] {
				t.Fatal("f is not in N")
			}
		}
	}
	// The K-invariant subgroup of N that f generates.
	span := func(w *TwistedWreath, f []int) string {
		var gens []perm.Perm
		for a := range w.K.Elems {
			gens = append(gens, w.OnCopies(w.Act(a, f)))
		}
		return permgroup.New(len(gens[0]), gens).Order().String()
	}
	for _, f := range [][]int{{1, 0, 0, 0, 0, 0}, {1, 1, 1, 1, 1, 1}, {1, 1, 0, 0, 0, 0}, random().F, random().F} {
		if s := span(w, f); s != "46656000000" {
			t.Errorf("%v generates a subgroup of order %s", f, s)
		}
	}
	if s := span(twist(6, true), []int{1, 1, 1, 1, 1, 1}); s == "46656000000" {
		t.Error("with trivial phi the constant functions form an invariant subgroup")
	}
}

// Of 20000 random pairs, the number that lie in a conjugate of each group of
// the list without A_n and S_n. The mean number of these conjugates for a pair
// is |P|^2/(|N| n!), where N is the normalizer of P in S_n.
func TestRandomPairs(t *testing.T) {
	t.Parallel()
	r := rand.New(rand.NewPCG(3, 4))
	want := map[int]string{5: "[190 777 3085]", 6: "[776 2994]", 7: "[5 17 40 171 603]", 8: "[9 69 572 38 168]"}
	for n := 5; n <= 8; n++ {
		list := Small(n)
		list = list[:len(list)-2]
		finders, counts := make([]*Finder, len(list)), make([]int, len(list))
		for i, g := range list {
			finders[i] = NewFinder(fitting.New(n, g.Gens))
		}
		for range 20000 {
			a, b := perm.Perm(r.Perm(n)), perm.Perm(r.Perm(n))
			for i, f := range finders {
				if f.Holds(a, b) {
					counts[i]++
				}
			}
		}
		if s := fmt.Sprint(counts); s != want[n] {
			t.Errorf("degree %d: %s, want %s", n, s, want[n])
		}
	}
}
