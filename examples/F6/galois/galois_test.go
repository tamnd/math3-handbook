package galois

import (
	"fmt"
	"math"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F6/fincat"
	"github.com/tamnd/math3-handbook/examples/F6/functors"
)

// subsets returns the subsets of {0, ..., n-1} as bit masks, ordered by
// inclusion.
func subsets(n int) *Poset {
	return New(1<<n, func(a, b int) bool { return a&^b == 0 })
}

// TestFloor checks that the floor is the right adjoint and the ceiling the
// left adjoint of the inclusion of the integers from -5 to 5 into the
// quarters from -5 to 5.
func TestFloor(t *testing.T) {
	Z := New(11, func(a, b int) bool { return a <= b }) // a stands for a - 5
	R := New(41, func(a, b int) bool { return a <= b }) // a stands for (a - 20) / 4
	incl := make([]int, 11)
	for n := range incl {
		incl[n] = 4 * n
	}
	floor, ok := RightAdjoint(Z, R, incl)
	if !ok {
		t.Fatal("the inclusion has no right adjoint")
	}
	ceil, ok := LeftAdjoint(R, Z, incl)
	if !ok {
		t.Fatal("the inclusion has no left adjoint")
	}
	for y := 0; y < 41; y++ {
		x := float64(y-20) / 4
		if floor[y]-5 != int(math.Floor(x)) || ceil[y]-5 != int(math.Ceil(x)) {
			t.Fatalf("at %v: floor %d, ceiling %d", x, floor[y]-5, ceil[y]-5)
		}
	}
}

// TestImages checks, for random maps f: X → Y between small sets, that the
// direct image is left adjoint to the inverse image, and that the right
// adjoint of the inverse image sends B to {y : f^{-1}(y) ⊆ B}.
func TestImages(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 300; trial++ {
		nx, ny := 1+r.Intn(4), 1+r.Intn(4)
		f := make([]int, nx)
		for i := range f {
			f[i] = r.Intn(ny)
		}
		PX, PY := subsets(nx), subsets(ny)
		inv := make([]int, 1<<ny)
		for b := range inv {
			for i := range f {
				if b>>f[i]&1 == 1 {
					inv[b] |= 1 << i
				}
			}
		}
		img, ok := LeftAdjoint(PX, PY, inv)
		if !ok {
			t.Fatal("the inverse image has no left adjoint")
		}
		all, ok := RightAdjoint(PY, PX, inv)
		if !ok {
			t.Fatal("the inverse image has no right adjoint")
		}
		for a := range img {
			want := 0
			for i := range f {
				if a>>i&1 == 1 {
					want |= 1 << f[i]
				}
			}
			if img[a] != want {
				t.Fatalf("f = %v: the left adjoint at %b is %b, not the image %b", f, a, img[a], want)
			}
			want = 0
			for y := 0; y < ny; y++ {
				fibre := 0
				for i := range f {
					if f[i] == y {
						fibre |= 1 << i
					}
				}
				if fibre&^a == 0 {
					want |= 1 << y
				}
			}
			if all[a] != want {
				t.Fatalf("f = %v: the right adjoint at %b is %b, not %b", f, a, all[a], want)
			}
		}
	}
}

// TestNoAdjoint checks two maps with no adjoint on the chain 0 < 1 < 2:
// the constant map 1 has neither adjoint, the map 0, 0, 2 has a right
// adjoint, and the map 0, 0, 1 has no left adjoint, since it does not keep
// the top.
func TestNoAdjoint(t *testing.T) {
	P := New(3, func(a, b int) bool { return a <= b })
	if _, ok := RightAdjoint(P, P, []int{1, 1, 1}); ok {
		t.Error("the constant map 1 has a right adjoint")
	}
	if _, ok := LeftAdjoint(P, P, []int{1, 1, 1}); ok {
		t.Error("the constant map 1 has a left adjoint")
	}
	if _, ok := RightAdjoint(P, P, []int{0, 0, 2}); !ok {
		t.Error("the map 0, 0, 2 has no right adjoint")
	}
	if _, ok := LeftAdjoint(P, P, []int{0, 0, 1}); ok {
		t.Error("the map 0, 0, 1 has a left adjoint")
	}
}

// topologies returns the topologies on n points, each as the list of its
// open sets.
func topologies(n int) [][]int {
	full := 1<<n - 1
	var out [][]int
	for fam := 0; fam < 1<<(1<<n); fam++ {
		if fam&1 == 0 || fam>>full&1 == 0 {
			continue
		}
		ok := true
		for a := 0; a <= full && ok; a++ {
			for b := 0; b <= full && ok; b++ {
				if fam>>a&1 == 1 && fam>>b&1 == 1 && (fam>>(a|b)&1 == 0 || fam>>(a&b)&1 == 0) {
					ok = false
				}
			}
		}
		if ok {
			var opens []int
			for a := 0; a <= full; a++ {
				if fam>>a&1 == 1 {
					opens = append(opens, a)
				}
			}
			out = append(out, opens)
		}
	}
	return out
}

// TestKuratowski checks, for each of the 29 topologies on 3 points, that
// the inclusion of the closed sets into all subsets has a left adjoint,
// that the closure operator it gives satisfies the Kuratowski axioms, and
// that its closed elements are the closed sets.
func TestKuratowski(t *testing.T) {
	tops := topologies(3)
	if len(tops) != 29 {
		t.Fatalf("%d topologies on 3 points, not 29", len(tops))
	}
	P := subsets(3)
	for _, opens := range tops {
		var closed []int
		for _, u := range opens {
			closed = append(closed, 7&^u)
		}
		Q := New(len(closed), func(a, b int) bool { return closed[a]&^closed[b] == 0 })
		incl := make([]int, len(closed))
		copy(incl, closed)
		F, ok := LeftAdjoint(P, Q, incl)
		if !ok {
			t.Fatalf("opens %v: the inclusion has no left adjoint", opens)
		}
		c, fixed := Closure(F, incl)
		if !IsClosureOperator(P, c) {
			t.Fatalf("opens %v: %v is not a closure operator", opens, c)
		}
		if c[0] != 0 {
			t.Fatalf("opens %v: the closure of the empty set is %b", opens, c[0])
		}
		for a := 0; a < 8; a++ {
			for b := 0; b < 8; b++ {
				if c[a|b] != c[a]|c[b] {
					t.Fatalf("opens %v: cl(%b ∪ %b) is not cl(%b) ∪ cl(%b)", opens, a, b, a, b)
				}
			}
		}
		if fmt.Sprint(fixed) != fmt.Sprint(sorted(closed)) {
			t.Fatalf("opens %v: the closed elements %v are not the closed sets %v", opens, fixed, closed)
		}
	}
}

func sorted(a []int) []int {
	b := append([]int{}, a...)
	for i := range b {
		for j := i + 1; j < len(b); j++ {
			if b[j] < b[i] {
				b[i], b[j] = b[j], b[i]
			}
		}
	}
	return b
}

// TestFixedPoints checks, for random maps f between small sets, that the
// direct image and the inverse image restrict to inverse bijections
// between the closed elements on the two sides.
func TestFixedPoints(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for trial := 0; trial < 300; trial++ {
		nx, ny := 1+r.Intn(4), 1+r.Intn(4)
		f := make([]int, nx)
		for i := range f {
			f[i] = r.Intn(ny)
		}
		PX, PY := subsets(nx), subsets(ny)
		inv := make([]int, 1<<ny)
		for b := range inv {
			for i := range f {
				if b>>f[i]&1 == 1 {
					inv[b] |= 1 << i
				}
			}
		}
		img, _ := LeftAdjoint(PX, PY, inv)
		_, left := Closure(img, inv)  // the x with G F x = x
		_, right := Closure(inv, img) // the y with F G y = y
		if len(left) != len(right) {
			t.Fatalf("f = %v: %d closed elements on the left, %d on the right", f, len(left), len(right))
		}
		for _, a := range left {
			if inv[img[a]] != a {
				t.Fatalf("f = %v: %b is not fixed", f, a)
			}
			if img[inv[img[a]]] != img[a] {
				t.Fatalf("f = %v: F(%b) is not closed", f, a)
			}
		}
		if !IsClosureOperator(PX, compose(inv, img)) {
			t.Fatalf("f = %v: G F is not a closure operator", f)
		}
	}
}

func compose(g, f []int) []int {
	h := make([]int, len(f))
	for x := range f {
		h[x] = g[f[x]]
	}
	return h
}

// TestTriangles checks the triangle identities of the adjunctions that
// Galois connections give, and of the adjunction F ⊣ G between the
// category 1 and a category C with an initial object, where F picks the
// initial object. It also checks that a wrong counit fails.
func TestTriangles(t *testing.T) {
	Z := New(11, func(a, b int) bool { return a <= b })
	R := New(41, func(a, b int) bool { return a <= b })
	incl := make([]int, 11)
	for n := range incl {
		incl[n] = 4 * n
	}
	floor, _ := RightAdjoint(Z, R, incl)
	a, err := FromGalois(Z, R, incl, floor)
	if err != nil {
		t.Fatal(err)
	}
	if err := a.Check(); err != nil {
		t.Fatal(err)
	}
	// C: objects 0, 1, 2; identities 0, 1, 2; u: 0 → 1 (3), v: 0 → 2 (4),
	// p, q: 1 → 2 (5, 6), with p u = q u = v.
	C := &fincat.Cat{
		Objects: 3,
		Src:     []int{0, 1, 2, 0, 0, 1, 1},
		Tgt:     []int{0, 1, 2, 1, 2, 2, 2},
		Id:      []int{0, 1, 2},
		Names:   []string{"1_0", "1_1", "1_2", "u", "v", "p", "q"},
		Comp:    make([][]int, 7),
	}
	for g := range C.Comp {
		C.Comp[g] = make([]int, 7)
		for f := range C.Comp[g] {
			switch {
			case C.Tgt[f] != C.Src[g]:
				C.Comp[g][f] = fincat.None
			case f < 3:
				C.Comp[g][f] = g
			case g < 3:
				C.Comp[g][f] = f
			default:
				C.Comp[g][f] = 4 // p ∘ u = q ∘ u = v
			}
		}
	}
	if err := C.Check(); err != nil {
		t.Fatal(err)
	}
	one, err := fincat.Preorder(1, func(x, y int) bool { return true })
	if err != nil {
		t.Fatal(err)
	}
	F := &functors.Functor{C: one, D: C, Ob: []int{0}, Mor: []int{0}}
	G := &functors.Functor{C: C, D: one, Ob: []int{0, 0, 0}, Mor: make([]int, 7)}
	b := &Adjunction{F: F, G: G, Unit: []int{0}, Counit: []int{0, 3, 4}}
	if err := b.Check(); err != nil {
		t.Fatal(err)
	}
	if got := b.Transpose(0, 4); got != 0 {
		t.Fatalf("the transpose of v is %d", got)
	}
	F.Ob, F.Mor = []int{1}, []int{1}
	b.Counit = []int{0, 1, 5} // there is no morphism 1 → 0, so put any
	if err := b.Check(); err == nil {
		t.Fatal("an adjunction with F picking 1 passed")
	}
}

// TestFreeMonoid checks the triangle identities of the free monoid
// adjunction on words of length at most 3, for Z/3 under addition and for
// {0, 1} under multiplication. It also checks that each map of letters
// extends to a homomorphism, and that different maps give different
// homomorphisms, so that the homomorphisms from the free monoid on k
// letters to M are |M|^k in number.
func TestFreeMonoid(t *testing.T) {
	Z3 := &Monoid{Mul: [][]int{{0, 1, 2}, {1, 2, 0}, {2, 0, 1}}, E: 0}
	B := &Monoid{Mul: [][]int{{0, 0}, {0, 1}}, E: 1}
	for _, M := range []*Monoid{Z3, B} {
		for k := 1; k <= 3; k++ {
			if err := FreeMonoidTriangles(k, 3, M); err != nil {
				t.Fatal(err)
			}
			ws := Words(k, 3)
			index := map[string]int{}
			for i, w := range ws {
				index[fmt.Sprint(w)] = i
			}
			seen := map[string]bool{}
			for _, phi := range Words(len(M.Mul), k) {
				if len(phi) != k {
					continue
				}
				h := Extend(phi, 3, M)
				for i, u := range ws {
					for j, v := range ws {
						if len(u)+len(v) > 3 {
							continue
						}
						uv := append(append([]int{}, u...), v...)
						if h[index[fmt.Sprint(uv)]] != M.Mul[h[i]][h[j]] {
							t.Fatalf("the extension of %v does not respect %v %v", phi, u, v)
						}
					}
				}
				seen[fmt.Sprint(h)] = true
			}
			want := int(math.Pow(float64(len(M.Mul)), float64(k)))
			if len(seen) != want {
				t.Fatalf("%d homomorphisms from the free monoid on %d letters, not %d", len(seen), k, want)
			}
		}
	}
}
