package frobenius

import (
	"errors"
	"sort"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func order(n int, gens []perm.Perm) int { return int(permgroup.New(n, gens).Order().Int64()) }

// split runs Split and checks the result by brute force. The elements without
// a fixed point and the identity must form a normal subgroup, the kernel.
func split(t *testing.T, name string, gens []perm.Perm) (kernel, complement []perm.Perm) {
	t.Helper()
	n := len(gens[0])
	s, err := Split(n, gens)
	if err != nil {
		t.Fatalf("%s: %v", name, err)
	}
	all := elements(n, gens, 1<<20)
	kernel = elements(n, s.Kernel, n)
	if len(kernel) != n || len(all) != n*len(s.Complement) {
		t.Fatalf("%s: |G| = %d, |N| = %d, |H| = %d", name, len(all), len(kernel), len(s.Complement))
	}
	set := map[string]bool{}
	for _, x := range kernel {
		set[x.Key()] = true
	}
	for _, g := range all {
		k := FixedPoints(g)
		if k > 1 && k < n || (k == 1) == set[g.Key()] {
			t.Fatalf("%s: a wrong element with %d fixed points", name, k)
		}
	}
	for _, x := range s.Kernel {
		for _, g := range gens {
			if !set[perm.Mul(perm.Mul(g, x), g.Inv()).Key()] {
				t.Fatalf("%s: the kernel is not normal", name)
			}
		}
	}
	return kernel, s.Complement
}

func orders(list []perm.Perm) map[int]int {
	m := map[int]int{}
	for _, g := range list {
		m[g.Order()]++
	}
	return m
}

func same(a, b map[int]int) bool {
	if len(a) != len(b) {
		return false
	}
	for k, v := range a {
		if b[k] != v {
			return false
		}
	}
	return true
}

// The two groups of Section 6.1.
func TestOrder72(t *testing.T) {
	want := []struct {
		k      *NearField
		all, h map[int]int
	}{
		{Field(3, 2), map[int]int{1: 1, 2: 9, 3: 8, 4: 18, 8: 36}, map[int]int{1: 1, 2: 1, 4: 2, 8: 4}},
		{Dickson(3), map[int]int{1: 1, 2: 9, 3: 8, 4: 54}, map[int]int{1: 1, 2: 1, 4: 6}},
	}
	for i, w := range want {
		gens := w.k.Affine(2, 3, 4, 5, 6, 7, 8)
		_, h := split(t, "order 72", gens)
		if all := elements(9, gens, 100); len(all) != 72 || !same(orders(all), w.all) || !same(orders(h), w.h) {
			t.Errorf("group %d: orders %v and %v", i+1, orders(all), orders(h))
		}
	}
}

func TestNearFields(t *testing.T) {
	for _, q := range [][2]int{{2, 1}, {2, 3}, {3, 2}, {5, 2}, {3, 3}, {7, 1}, {2, 4}} {
		k := Field(q[0], q[1])
		if err := k.Check(); err != nil || k.LeftFailures() != 0 {
			t.Errorf("field %v: %v", q, err)
		}
	}
	for p, bad := range map[int]int{3: 288, 5: 8640, 7: 72576} {
		k := Dickson(p)
		if err := k.Check(); err != nil || k.LeftFailures() != bad {
			t.Errorf("near-field with %d elements: %v, %d failures", p*p, err, k.LeftFailures())
		}
		minus := k.Neg(1)
		for a := range k.Add {
			if k.Mul[a][minus] != k.Neg(a) {
				t.Errorf("%d times -1 is wrong", a)
			}
		}
	}
	k := Dickson(3)
	k.Mul[2][3], k.Mul[2][4] = k.Mul[2][4], k.Mul[2][3]
	if k.Check() == nil {
		t.Error("a wrong table passes")
	}
}

// The formula of ex:frbg-near-field-nine on the numbers s + ti, coded as s + 3t.
func TestNine(t *testing.T) {
	mul := func(a, b int) int {
		s, u, v, w := a%3, a/3, b%3, b/3
		return (s*v+2*u*w)%3 + 3*((s*w+u*v)%3)
	}
	k := &NearField{table(9), table(9)}
	differ := 0
	for a := 0; a < 9; a++ {
		for b := 0; b < 9; b++ {
			k.Add[a][b] = (a%3+b%3)%3 + 3*((a/3+b/3)%3)
			k.Mul[a][b] = mul(a, b)
			if b%3 != 0 && b/3 != 0 { // 1+i, 1-i, -1+i, -1-i are not squares
				k.Mul[a][b] = mul(mul(a, mul(a, a)), b)
			}
			if k.Mul[a][b] != mul(a, b) {
				differ++
			}
		}
	}
	if err := k.Check(); err != nil || differ != 24 {
		t.Fatal(err, differ)
	}
	count := map[int]int{}
	for a := 1; a < 9; a++ {
		count[k.Order(a)]++
	}
	if !same(count, map[int]int{1: 1, 2: 1, 4: 6}) {
		t.Error(count)
	}
	if i, z := 3, 4; k.Mul[i][z] != 1+3*2 || k.Mul[z][i] != 2+3 || k.Mul[z][z] != 2 {
		t.Error("the products of i and 1+i")
	}
}

func TestRefused(t *testing.T) {
	p := perm.MustParse
	for _, c := range []struct {
		n    int
		gens []perm.Perm
		err  error
	}{
		{4, []perm.Perm{p("(1 2)", 4)}, ErrTransitive},
		{5, []perm.Perm{p("(1 2 3 4 5)", 5)}, ErrRegular},
		{4, []perm.Perm{p("(1 2 3 4)", 4), p("(1 2)", 4)}, ErrTwoPoints},
		{6, Linear([]int{6}, [][]int{{-1}}), ErrTwoPoints},
		{49, Linear([]int{7, 7}, [][]int{{2, 0}, {0, 1}}), ErrTwoPoints},
	} {
		if _, err := Split(c.n, c.gens); !errors.Is(err, c.err) {
			t.Errorf("%v instead of %v", err, c.err)
		}
	}
	split(t, "A4", []perm.Perm{p("(1 2 3)", 4), p("(2 3 4)", 4)})
}

// The complement of order 120 on 121 points and the one of order 24 on 25.
func TestSpecialLinear(t *testing.T) {
	_, h := split(t, "121", Linear([]int{11, 11}, [][]int{{0, -1}, {1, 0}}, [][]int{{3, 1}, {0, 4}}))
	if !same(orders(h), map[int]int{1: 1, 2: 1, 3: 20, 4: 30, 5: 24, 6: 20, 10: 24}) {
		t.Error(orders(h))
	}
	_, h = split(t, "25", Linear([]int{5, 5}, [][]int{{0, -1}, {1, 0}}, [][]int{{1, 2}, {1, 3}}))
	if !same(orders(h), map[int]int{1: 1, 2: 1, 3: 8, 4: 6, 6: 8}) {
		t.Error(orders(h))
	}
}

// Example ex:frbg-order-63: the matrices generate a group of order 63 in
// which no element other than 1 fixes a vector other than 0.
func TestComplement63(t *testing.T) {
	type mat [3][3]int
	mul := func(a, b mat) (c mat) {
		for i := range c {
			for j := range c {
				for k := range c {
					c[i][j] = (c[i][j] + a[i][k]*b[k][j]) % 43
				}
			}
		}
		return c
	}
	one := mat{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}
	gens := []mat{{{4, 0, 0}, {0, 16, 0}, {0, 0, 41}}, {{0, 1, 0}, {0, 0, 1}, {6, 0, 0}}}
	list, seen := []mat{one}, map[mat]bool{one: true}
	for k := 0; k < len(list) && k < 100; k++ {
		for _, s := range gens {
			if x := mul(s, list[k]); !seen[x] {
				seen[x] = true
				list = append(list, x)
			}
		}
	}
	for _, a := range list[1:] {
		for i := range a {
			a[i][i]--
		}
		det := 0
		for i := 0; i < 3; i++ {
			det += a[0][i] * (a[1][(i+1)%3]*a[2][(i+2)%3] - a[1][(i+2)%3]*a[2][(i+1)%3])
		}
		if det%43 == 0 {
			t.Error("an element fixes a vector")
		}
	}
	if x, y := gens[0], gens[1]; len(list) != 63 || mul(y, x) != mul(mul(x, x), y) || mul(x, y) == mul(y, x) {
		t.Error("the group is wrong")
	}
}

// Example ex:frbg-heisenberg: the kernel of order 343 is not abelian.
func TestHeisenberg(t *testing.T) {
	code := func(a, b, c int) int { return a%7 + 7*(b%7) + 49*(c%7) }
	left := func(a, b, c int) perm.Perm {
		g := make(perm.Perm, 343)
		for x := range g {
			g[x] = code(a+x%7, b+x/7%7, c+x/49+a*(x/7%7))
		}
		return g
	}
	alpha := make(perm.Perm, 343)
	for x := range alpha {
		alpha[x] = code(2*(x%7), 2*(x/7%7), 4*(x/49))
	}
	gens := []perm.Perm{left(1, 0, 0), left(0, 1, 0), alpha}
	split(t, "1029", gens)
	if order(343, gens) != 1029 || perm.Equal(perm.Mul(gens[0], gens[1]), perm.Mul(gens[1], gens[0])) {
		t.Error("the group is wrong")
	}
}

// diagonal puts square blocks on the diagonal.
func diagonal(blocks ...[][]int) [][]int {
	n := 0
	for _, b := range blocks {
		n += len(b)
	}
	m, at := table(n), 0
	for _, b := range blocks {
		for i := range b {
			copy(m[at+i][at:], b[i])
		}
		at += len(b)
	}
	return m
}

// The thirty groups of the table in Section 6.9.
func TestUpTo60(t *testing.T) {
	type entry struct {
		m []int
		a [][]int
	}
	count := map[int]int{}
	add := func(name string, d int, e entry) {
		n := 1
		for _, k := range e.m {
			n *= k
		}
		gens := Linear(e.m, e.a)
		if order(n, gens) != n*d || n*d > 60 {
			t.Errorf("%s: order %d", name, order(n, gens))
		}
		_, h := split(t, name, gens)
		if orders(h)[d] == 0 {
			t.Errorf("%s: the complement is not cyclic", name)
		}
		count[n*d]++
	}
	minus := func(m ...int) entry {
		a := table(len(m))
		for i := range m {
			a[i][i] = -1
		}
		return entry{m, a}
	}
	for n := 3; n <= 30; n += 2 {
		add("order 2", 2, minus(n))
	}
	for _, m := range [][]int{{3, 3}, {5, 5}, {9, 3}, {3, 3, 3}} {
		add("order 2", 2, minus(m...))
	}
	w := [][]int{{0, -1}, {1, -1}} // of order 3
	one := func(p, a int) entry { return entry{[]int{p}, [][]int{{a}}} }
	add("order 3", 3, entry{[]int{2, 2}, w})
	add("order 3", 3, one(7, 2))
	add("order 3", 3, one(13, 3))
	add("order 3", 3, entry{[]int{4, 4}, w})
	add("order 3", 3, entry{[]int{2, 2, 2, 2}, diagonal(w, w)})
	add("order 3", 3, one(19, 7))
	add("order 4", 4, one(5, 2))
	add("order 4", 4, entry{[]int{3, 3}, [][]int{{0, -1}, {1, 0}}})
	add("order 4", 4, one(13, 5))
	add("order 5", 5, one(11, 3))
	add("order 6", 6, one(7, 3))
	add("order 7", 7, entry{[]int{2, 2, 2}, [][]int{{0, 0, 1}, {1, 0, 1}, {0, 1, 0}}})
	want := map[int]int{6: 1, 10: 1, 12: 1, 14: 1, 18: 2, 20: 1, 21: 1, 22: 1, 26: 1, 30: 1, 34: 1, 36: 1, 38: 1,
		39: 1, 42: 2, 46: 1, 48: 2, 50: 2, 52: 1, 54: 3, 55: 1, 56: 1, 57: 1, 58: 1}
	if !same(count, want) {
		t.Error(count)
	}
}

// All groups of maps x -> ax + b of Z/m and of a product of fields that are
// Frobenius groups with a cyclic complement, up to the order 500.
func TestUpTo500(t *testing.T) {
	built, tried := 0, 0
	for m := 3; m <= 250; m++ {
		for a := 2; a < m; a++ {
			d, frob := 1, true
			for x := a; x != 1 && d < m; x = x * a % m {
				frob = frob && gcd(x-1, m) == 1
				d++
			}
			if gcd(a, m) > 1 || m*d > 500 {
				continue
			}
			tried++
			gens := Linear([]int{m}, [][]int{{a}})
			if _, err := Split(m, gens); (err == nil) != frob {
				t.Fatalf("m = %d, a = %d: %v", m, a, err)
			}
			if frob {
				split(t, "cyclic", gens)
				built++
			}
		}
	}
	if built == 0 || tried == built {
		t.Error(built, tried)
	}
	t.Logf("%d of %d groups over Z/m are Frobenius groups", built, tried)

	var fields []*NearField
	for _, q := range [][2]int{{2, 2}, {5, 1}, {7, 1}, {2, 3}, {3, 2}, {11, 1}, {13, 1}, {2, 4}, {5, 2}, {3, 3}, {2, 5}, {7, 2}, {2, 6}, {3, 4}, {11, 2}, {5, 3}} {
		fields = append(fields, Field(q[0], q[1]))
	}
	built = 0
	var rec func(i, n, d int, gens []perm.Perm)
	rec = func(i, n, d int, gens []perm.Perm) {
		if n > 1 {
			split(t, "fields", gens)
			built++
		}
		for ; i < len(fields); i++ {
			k := fields[i]
			if q := k.Size(); n*q*d <= 500 && (q-1)%d == 0 {
				a := 1
				for k.Order(a) != d {
					a++
				}
				rec(i, n*q, d, product(n, d, gens, k, a))
			}
		}
	}
	for d := 2; d <= 22; d++ {
		rec(0, 1, d, []perm.Perm{{0}})
	}
	t.Logf("%d groups over products of fields", built)
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// product adds one more field to the kernel. The last generator of gens is
// the generator of the complement.
func product(n, d int, gens []perm.Perm, k *NearField, a int) []perm.Perm {
	pair := func(g, h perm.Perm) perm.Perm {
		r := make(perm.Perm, n*len(h))
		for x := range r {
			r[x] = g[x%n] + n*h[x/n]
		}
		return r
	}
	id, last := k.Map(1, 0), len(gens)-1
	var out []perm.Perm
	for _, g := range gens[:last] {
		out = append(out, pair(g, id))
	}
	for b := 1; b < k.Size(); b++ {
		out = append(out, pair(perm.Identity(n), k.Map(1, b)))
	}
	return append(out, pair(gens[last], k.Map(a, 0)))
}

// The group of order 192 of Section 6.9, with triples over the field with
// four elements. Its kernel is the smallest one that is not abelian.
func TestOrder192(t *testing.T) {
	f := Field(2, 2)
	code := func(a, b, c int) int { return a + 4*b + 16*c }
	left := func(a, b int) perm.Perm {
		g := make(perm.Perm, 64)
		for x := range g {
			g[x] = code(f.Add[a][x%4], f.Add[b][x/4%4], f.Add[x/16][f.Mul[a][x/4%4]])
		}
		return g
	}
	w := 2
	alpha := make(perm.Perm, 64)
	for x := range alpha {
		alpha[x] = code(f.Mul[w][x%4], f.Mul[w][x/4%4], f.Mul[f.Mul[w][w]][x/16])
	}
	gens := []perm.Perm{left(1, 0), left(0, 1), alpha}
	split(t, "192", gens)
	if order(64, gens) != 192 || perm.Equal(perm.Mul(gens[0], gens[1]), perm.Mul(gens[1], gens[0])) {
		t.Error("the group is wrong")
	}
}

// The group of order 1512 of Section 6.3 on the projective line over the
// field with eight elements. The point 8 is infinity.
func TestOrder1512(t *testing.T) {
	f := Field(2, 3)
	line := func(m func(x int) int) perm.Perm {
		g := make(perm.Perm, 9)
		for x := range g {
			g[x] = m(x)
		}
		return g
	}
	a := 1
	for f.Order(a) != 7 {
		a++
	}
	shift := line(func(x int) int {
		if x == 8 {
			return 8
		}
		return f.Add[x][1]
	})
	scale := line(func(x int) int {
		if x == 8 {
			return 8
		}
		return f.Mul[a][x]
	})
	invert := line(func(x int) int {
		for y := 1; y < 8 && x > 0 && x < 8; y++ {
			if f.Mul[x][y] == 1 {
				return y
			}
		}
		return 8 - x
	})
	square := line(func(x int) int {
		if x == 8 {
			return 8
		}
		return f.Mul[x][x]
	})
	all := elements(9, []perm.Perm{shift, scale, invert, square}, 1<<12)
	set := func(list []perm.Perm) map[string]bool {
		m := map[string]bool{}
		for _, g := range list {
			m[g.Key()] = true
		}
		return m
	}
	linear := set(elements(9, []perm.Perm{shift, scale, invert}, 1<<12))
	conj := func(g, x perm.Perm) perm.Perm { return perm.Mul(perm.Mul(g, x), g.Inv()) }
	normalizer := func(list []perm.Perm) (n []perm.Perm) {
		in := set(list)
		for _, g := range all {
			ok := true
			for _, x := range list {
				ok = ok && in[conj(g, x).Key()]
			}
			if ok {
				n = append(n, g)
			}
		}
		return n
	}
	// An element of order 9, its normalizer, and the Sylow 3-subgroup there.
	var nine perm.Perm
	for _, g := range all {
		if g.Order() == 9 && linear[g.Key()] {
			nine = g
		}
	}
	var sylow []perm.Perm
	for _, g := range normalizer(elements(9, []perm.Perm{nine}, 9)) {
		if g.Order()%2 == 1 {
			sylow = append(sylow, g)
		}
	}
	h := normalizer(sylow)
	if len(all) != 1512 || len(linear) != 504 || len(elements(9, sylow, 100)) != 27 || len(h) != 54 {
		t.Fatal(len(all), len(linear), len(sylow), len(h))
	}
	inH, inM := set(h), 0
	for _, x := range h {
		if linear[x.Key()] {
			inM++
		}
	}
	// The conjugates of H, and the elements that lie in no gHg^-1 \ gMg^-1.
	conjugates, removed := map[string]bool{}, map[string]bool{}
	for _, g := range all {
		meet, name := 0, make([]string, 0, 54)
		for _, x := range h {
			y := conj(g, x)
			name = append(name, y.Key())
			if inH[y.Key()] {
				meet++
			}
			if !linear[x.Key()] {
				removed[y.Key()] = true
			}
		}
		sort.Strings(name)
		conjugates[strings.Join(name, "|")] = true
		if meet != 54 && meet != 2 {
			t.Fatalf("an intersection of order %d", meet)
		}
	}
	if inM != 18 || len(conjugates) != 28 || len(removed) != 1008 {
		t.Error(inM, len(conjugates), len(removed))
	}
	for _, g := range all {
		if removed[g.Key()] == linear[g.Key()] {
			t.Fatal("N is not the group of the maps without a field automorphism")
		}
	}
}

// Example ex:frbg-sl25: the two pairs of matrices generate a group of 120
// pairs, and each matrix occurs in one pair. So it is an isomorphism.
func TestIsomorphismSL25(t *testing.T) {
	type pair [2][4]int
	mul := func(a, b pair) (c pair) {
		for i, p := range []int{5, 11} {
			x, y := a[i], b[i]
			c[i] = [4]int{(x[0]*y[0] + x[1]*y[2]) % p, (x[0]*y[1] + x[1]*y[3]) % p,
				(x[2]*y[0] + x[3]*y[2]) % p, (x[2]*y[1] + x[3]*y[3]) % p}
		}
		return c
	}
	gens := []pair{{{0, 4, 1, 0}, {0, 10, 1, 0}}, {{1, 1, 0, 1}, {3, 1, 0, 4}}}
	one := pair{{1, 0, 0, 1}, {1, 0, 0, 1}}
	list, seen := []pair{one}, map[pair]bool{one: true}
	for k := 0; k < len(list) && k < 1000; k++ {
		for _, s := range gens {
			if x := mul(s, list[k]); !seen[x] {
				seen[x] = true
				list = append(list, x)
			}
		}
	}
	left, right := map[[4]int]bool{}, map[[4]int]bool{}
	for _, x := range list {
		left[x[0]], right[x[1]] = true, true
	}
	if len(list) != 120 || len(left) != 120 || len(right) != 120 {
		t.Error(len(list), len(left), len(right))
	}
}
