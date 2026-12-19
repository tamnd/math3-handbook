package finlim

import (
	"math/rand"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F6/fincat"
)

// shape returns the category with the given objects, their identities, and
// the given arrows, numbered after the identities. No two arrows compose,
// so the only composites are those with an identity.
func shape(t *testing.T, objects int, arrows [][2]int) *fincat.Cat {
	c := &fincat.Cat{Objects: objects, Id: make([]int, objects)}
	for x := 0; x < objects; x++ {
		c.Id[x] = x
		c.Src = append(c.Src, x)
		c.Tgt = append(c.Tgt, x)
	}
	for _, a := range arrows {
		c.Src = append(c.Src, a[0])
		c.Tgt = append(c.Tgt, a[1])
	}
	m := len(c.Src)
	c.Comp = make([][]int, m)
	for g := 0; g < m; g++ {
		c.Comp[g] = make([]int, m)
		for f := 0; f < m; f++ {
			switch {
			case c.Tgt[f] != c.Src[g]:
				c.Comp[g][f] = fincat.None
			case g < objects:
				c.Comp[g][f] = f
			case f < objects:
				c.Comp[g][f] = g
			default:
				t.Fatal("two arrows compose")
			}
		}
	}
	if err := c.Check(); err != nil {
		t.Fatal(err)
	}
	return c
}

// identity returns the table of the identity map of a set of size n.
func identity(n int) []int {
	out := make([]int, n)
	for i := range out {
		out[i] = i
	}
	return out
}

// diagram returns the diagram on c with the given sizes and the given maps
// for the arrows that are not identities.
func diagram(t *testing.T, c *fincat.Cat, size []int, maps ...[]int) *Diagram {
	d := &Diagram{Shape: c, Size: size}
	for x := 0; x < c.Objects; x++ {
		d.Map = append(d.Map, identity(size[x]))
	}
	d.Map = append(d.Map, maps...)
	if err := d.Check(); err != nil {
		t.Fatal(err)
	}
	return d
}

// chain returns the diagram X_0 → X_1 → ... → X_{n-1} on the preorder
// 0 ≤ 1 ≤ ... ≤ n-1, with the given maps step[k]: X_k → X_{k+1}, and with
// the composites for the other morphisms. With down = true the arrows go
// the other way, X_{k+1} → X_k, as in a tower.
func chain(t *testing.T, size []int, step [][]int, down bool) *Diagram {
	n := len(size)
	leq := func(x, y int) bool { return x <= y }
	if down {
		leq = func(x, y int) bool { return x >= y }
	}
	c, err := fincat.Preorder(n, leq)
	if err != nil {
		t.Fatal(err)
	}
	d := &Diagram{Shape: c, Size: size, Map: make([][]int, c.Morphisms())}
	for f := range c.Src {
		x, y := c.Src[f], c.Tgt[f]
		m := identity(size[x])
		for k := x; k != y; { // compose the steps from x to y
			if down {
				m = apply(step[k-1], m)
				k--
			} else {
				m = apply(step[k], m)
				k++
			}
		}
		d.Map[f] = m
	}
	if err := d.Check(); err != nil {
		t.Fatal(err)
	}
	return d
}

// apply returns the table of g ∘ f.
func apply(g, f []int) []int {
	out := make([]int, len(f))
	for i, v := range f {
		out[i] = g[v]
	}
	return out
}

func TestProductOfTwoAndThree(t *testing.T) {
	d := diagram(t, shape(t, 2, nil), []int{2, 3})
	n, p := d.LimitCone()
	if n != 6 {
		t.Fatalf("the product of sets of sizes 2 and 3 has %d elements, want 6", n)
	}
	for size := 0; size <= 3; size++ {
		if ok, why := d.IsLimitCone(n, p, size); !ok {
			t.Fatalf("apex of size %d: %s", size, why)
		}
	}
	// A cone with an apex of size 5 that misses a pair is not a limit.
	q := [][]int{{0, 0, 0, 1, 1}, {0, 1, 2, 0, 1}}
	if ok, _ := d.IsLimitCone(5, q, 1); ok {
		t.Fatal("a cone that misses (1, 2) passed the test")
	}
	// The same 6 elements with a repeated projection are not a limit.
	q = [][]int{{0, 0, 0, 1, 1, 1}, {0, 1, 2, 0, 1, 1}}
	if ok, _ := d.IsLimitCone(6, q, 1); ok {
		t.Fatal("a cone that repeats (1, 1) passed the test")
	}
}

func TestPullback(t *testing.T) {
	// 2 → 1 ← 3: the pullback over a point is the product.
	c := shape(t, 3, [][2]int{{0, 2}, {1, 2}})
	d := diagram(t, c, []int{2, 3, 1}, []int{0, 0}, []int{0, 0, 0})
	if got := len(d.Limit()); got != 6 {
		t.Fatalf("the pullback of 2 → 1 ← 3 has %d elements, want 6", got)
	}
	// The fibre product of f(x) = x mod 2 on {0, 1, 2, 3} and g(y) = y mod 2
	// on {0, 1, 2}: the pairs with x and y of the same parity.
	d = diagram(t, c, []int{4, 3, 2}, []int{0, 1, 0, 1}, []int{0, 1, 0})
	n, p := d.LimitCone()
	if n != 6 {
		t.Fatalf("the fibre product has %d elements, want 6", n)
	}
	for size := 0; size <= 2; size++ {
		if ok, why := d.IsLimitCone(n, p, size); !ok {
			t.Fatalf("apex of size %d: %s", size, why)
		}
	}
}

func TestCoequalizer(t *testing.T) {
	// The two maps 2 → 3, 0 ↦ 0, 1 ↦ 1 and 0 ↦ 1, 1 ↦ 2, glue all of 3.
	q, k := Coequalizer(3, []int{0, 1}, []int{1, 2})
	if k != 1 || !reflect.DeepEqual(q, []int{0, 0, 0}) {
		t.Fatalf("coequalizer %v with %d classes, want one class", q, k)
	}
	// The same as the colimit of the diagram on the parallel pair.
	d := diagram(t, fincat.ParallelPair(), []int{2, 3}, []int{0, 1}, []int{1, 2})
	if _, _, k := d.Colimit(); k != 1 {
		t.Fatalf("the colimit has %d classes, want 1", k)
	}
	// The equalizer of the same maps is empty.
	if got := len(d.Limit()); got != 0 {
		t.Fatalf("the equalizer has %d elements, want 0", got)
	}
}

func TestCoequalizerFiveToEight(t *testing.T) {
	// The exercise: f = (0 1 2 3 4) and g = (1 2 0 5 6) from 5 to 8.
	f := []int{0, 1, 2, 3, 4}
	g := []int{1, 2, 0, 5, 6}
	q, k := Coequalizer(8, f, g)
	if k != 4 || !reflect.DeepEqual(q, []int{0, 0, 0, 1, 2, 1, 2, 3}) {
		t.Fatalf("coequalizer %v with %d classes, want 4 classes {0, 1, 2}, {3, 5}, {4, 6}, {7}", q, k)
	}
	for a := range f {
		if q[f[a]] != q[g[a]] {
			t.Fatalf("q ∘ f and q ∘ g differ at %d", a)
		}
	}
}

func TestPushout(t *testing.T) {
	// The wedge of two sets with two points each, glued at one point: 3.
	if _, k := Pushout(2, 2, []int{0}, []int{0}); k != 3 {
		t.Fatalf("the wedge has %d points, want 3", k)
	}
	// Gluing the two ends 0 and 2 of C = {0, 1, 2} to the point B = {0}:
	// A = {0, 1} with f = (0 0) and g = (0 2).
	q, k := Pushout(1, 3, []int{0, 0}, []int{0, 2})
	if k != 2 || q[0] != q[1] || q[1] != q[3] || q[2] == q[1] {
		t.Fatalf("pushout %v with %d classes, want {b, c0, c2} and {c1}", q, k)
	}
	// The pushout agrees with the colimit of the span B ← A → C.
	c := shape(t, 3, [][2]int{{0, 1}, {0, 2}})
	d := diagram(t, c, []int{2, 1, 3}, []int{0, 0}, []int{0, 2})
	if _, _, k2 := d.Colimit(); k2 != k {
		t.Fatalf("colimit of the span has %d classes, pushout %d", k2, k)
	}
}

func TestTwoAdic(t *testing.T) {
	// The tower Z/64 → Z/32 → ... → Z/2 of reductions, as X_5 → ... → X_0,
	// with X_k = Z/2^{k+1}.
	size := []int{2, 4, 8, 16, 32, 64}
	var step [][]int
	for k := 1; k < len(size); k++ {
		r := make([]int, size[k])
		for x := range r {
			r[x] = x % size[k-1]
		}
		step = append(step, r)
	}
	d := chain(t, size, step, true)
	fam := d.Limit()
	if len(fam) != 64 {
		t.Fatalf("the limit has %d families, want 64", len(fam))
	}
	// The family of -1 is (1, 3, 7, 15, 31, 63): all its binary digits are 1.
	for _, x := range fam {
		if x[5] != 63 {
			continue
		}
		for k, v := range x {
			if v != size[k]-1 {
				t.Fatalf("the family of -1 has %d at Z/%d", v, size[k])
			}
		}
		return
	}
	t.Fatal("no family ends in 63")
}

func TestTowerUniversal(t *testing.T) {
	d := chain(t, []int{2, 4, 8}, [][]int{{0, 1, 0, 1}, {0, 1, 2, 3, 0, 1, 2, 3}}, true)
	n, p := d.LimitCone()
	for size := 0; size <= 2; size++ {
		if ok, why := d.IsLimitCone(n, p, size); !ok {
			t.Fatalf("apex of size %d: %s", size, why)
		}
	}
}

// randomMap returns a random table of a map from n to m.
func randomMap(r *rand.Rand, n, m int) []int {
	out := make([]int, n)
	for i := range out {
		out[i] = r.Intn(m)
	}
	return out
}

func TestByEqualizer(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	pair := fincat.ParallelPair()
	cospan := shape(t, 3, [][2]int{{0, 2}, {1, 2}})
	for trial := 0; trial < 200; trial++ {
		s := []int{1 + r.Intn(4), 1 + r.Intn(4), 1 + r.Intn(4)}
		ds := []*Diagram{
			diagram(t, pair, s[:2], randomMap(r, s[0], s[1]), randomMap(r, s[0], s[1])),
			diagram(t, cospan, s, randomMap(r, s[0], s[2]), randomMap(r, s[1], s[2])),
			chain(t, s, [][]int{randomMap(r, s[1], s[0]), randomMap(r, s[2], s[1])}, true),
		}
		for _, d := range ds {
			if a, b := d.Limit(), d.ByEqualizer(); !reflect.DeepEqual(a, b) {
				t.Fatalf("Limit %v and ByEqualizer %v differ", a, b)
			}
		}
	}
}

func TestChainColimit(t *testing.T) {
	// The union of the chain {0} ⊆ {0, 1} ⊆ {0, 1, 2}.
	d := chain(t, []int{1, 2, 3}, [][]int{{0}, {0, 1}}, false)
	if _, _, k := d.Colimit(); k != 3 {
		t.Fatalf("the union has %d elements, want 3", k)
	}
}

// product returns the diagram i ↦ A(i) × B(i) on the shape of A and B,
// with the pair (x, y) numbered x |B(i)| + y.
func product(t *testing.T, A, B *Diagram) *Diagram {
	C := A.Shape
	d := &Diagram{Shape: C, Size: make([]int, C.Objects), Map: make([][]int, C.Morphisms())}
	for i := range d.Size {
		d.Size[i] = A.Size[i] * B.Size[i]
	}
	for f := range C.Src {
		i, j := C.Src[f], C.Tgt[f]
		for x := 0; x < A.Size[i]; x++ {
			for y := 0; y < B.Size[i]; y++ {
				d.Map[f] = append(d.Map[f], A.Map[f][x]*B.Size[j]+B.Map[f][y])
			}
		}
	}
	if err := d.Check(); err != nil {
		t.Fatal(err)
	}
	return d
}

func TestFilteredCommutes(t *testing.T) {
	// On the chain 0 → 1 → 2, a filtered category, the colimit of the
	// products is the product of the colimits.
	A := chain(t, []int{1, 2, 3}, [][]int{{0}, {0, 1}}, false)
	B := chain(t, []int{2, 3, 4}, [][]int{{0, 1}, {0, 1, 2}}, false)
	_, _, a := A.Colimit()
	_, _, b := B.Colimit()
	if _, _, k := product(t, A, B).Colimit(); k != a*b || k != 12 {
		t.Fatalf("colim(A × B) has %d elements, colim A × colim B has %d", k, a*b)
	}
	// On the discrete category with two objects, not filtered, the colimit
	// is the disjoint union, and it does not commute with the product.
	disc := shape(t, 2, nil)
	A = diagram(t, disc, []int{1, 3})
	B = diagram(t, disc, []int{2, 4})
	_, _, a = A.Colimit()
	_, _, b = B.Colimit()
	if _, _, k := product(t, A, B).Colimit(); k != 14 || a*b != 24 {
		t.Fatalf("colim(A × B) has %d elements and colim A × colim B has %d, want 14 and 24", k, a*b)
	}
}
