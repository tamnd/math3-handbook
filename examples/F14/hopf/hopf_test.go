package hopf

import (
	"slices"
	"testing"
)

// cyclic returns the table of Z/m × Z/n. The pair (a, b) has the number an + b.
func cyclic(m, n int) [][]int {
	t := make([][]int, m*n)
	for x := range t {
		for y := range m * n {
			t[x] = append(t[x], (x/n+y/n)%m*n+(x%n+y%n)%n)
		}
	}
	return t
}

// symmetric returns the table of S_3, with the unit as number 0.
func symmetric() [][]int {
	perms := [][]int{{0, 1, 2}, {1, 2, 0}, {2, 0, 1}, {1, 0, 2}, {2, 1, 0}, {0, 2, 1}}
	t := make([][]int, 6)
	for i, s := range perms {
		for _, u := range perms {
			st := []int{s[u[0]], s[u[1]], s[u[2]]}
			t[i] = append(t[i], slices.IndexFunc(perms, func(v []int) bool { return slices.Equal(v, st) }))
		}
	}
	return t
}

// thm:hpfm-taft: the axioms hold, S has order 2n, and neither the product nor
// the coproduct is commutative.
func TestTaft(t *testing.T) {
	for _, c := range []struct{ n, q, p int }{{2, 2, 3}, {3, 2, 7}, {4, 2, 5}} {
		h := Taft(c.n, c.q, c.p)
		if err := h.Check(); err != nil {
			t.Fatalf("n = %d: %v", c.n, err)
		}
		if m := h.AntipodeOrder(); m != 2*c.n {
			t.Errorf("n = %d: S has order %d", c.n, m)
		}
		if h.Commutative() || Dual(h).Commutative() {
			t.Errorf("n = %d: commutative or cocommutative", c.n)
		}
	}
}

// The coproduct needs a primitive root: with q = 1 the axioms fail.
func TestTaftNeedsRoot(t *testing.T) {
	if Taft(3, 1, 7).Check() == nil {
		t.Error("q = 1 passed for n = 3")
	}
}

// ex:hpfm-sweedler, with g, x and gx = -xg over the field with 3 elements.
func TestSweedler(t *testing.T) {
	h := Taft(2, 2, 3) // basis 1, g, x, xg
	g, x := Vector{0, 1, 0, 0}, Vector{0, 0, 1, 0}
	gx := h.Product(g, x)
	minus := func(v Vector) Vector { return h.scale(2, v) }
	for _, c := range []struct{ got, want Vector }{
		{h.Product(x, g), minus(gx)},
		{h.Product(gx, g), minus(x)},
		{h.Product(g, gx), x},
		{h.Product(x, gx), make(Vector, 4)},
		{h.Product(gx, gx), make(Vector, 4)},
		{h.S(x), gx},
		{h.S(gx), minus(x)},
		{h.Coproduct(gx), h.sum(h.Tensor(g, gx), h.Tensor(gx, h.One))},
	} {
		if !slices.Equal(c.got, c.want) {
			t.Errorf("got %v, want %v", c.got, c.want)
		}
	}
}

// ex:hpfm-two-groups: over the field with 5 elements the two group algebras
// are both a product of four copies of the field, and the group-like elements
// are the two groups.
func TestTwoGroups(t *testing.T) {
	four, two := Group(cyclic(4, 1), 5), Group(cyclic(2, 2), 5)
	for i, h := range []*Hopf{four, two} {
		if err := h.Check(); err != nil {
			t.Fatal(err)
		}
		likes := h.GroupLikes()
		if len(likes) != 4 {
			t.Fatalf("%d group-like elements", len(likes))
		}
		squares := 0
		for _, x := range likes {
			if slices.Equal(h.Product(x, x), h.One) {
				squares++
			}
		}
		if want := []int{2, 4}[i]; squares != want {
			t.Errorf("%d elements with square 1, want %d", squares, want)
		}
		// prop:hpfm-fourier: four characters, so the dual has four group-likes.
		if n := len(Dual(h).GroupLikes()); n != 4 {
			t.Errorf("%d characters", n)
		}
	}
}

// exr:hpfm-grouplike-taft: the group-like elements are the powers of g.
func TestTaftGroupLikes(t *testing.T) {
	likes := Taft(2, 2, 3).GroupLikes()
	if len(likes) != 2 || likes[0][0] != 1 || likes[1][1] != 1 {
		t.Errorf("group-like elements: %v", likes)
	}
	if testing.Short() {
		return
	}
	h := Taft(3, 2, 7)
	for i := range h.N { // among the basis elements only 1, g and g^2
		like := slices.Equal(h.Comul[i], h.Tensor(h.basis(i), h.basis(i)))
		if like != (i < 3) {
			t.Errorf("basis element %d: %v", i, like)
		}
	}
}

// thm:hpfm-dual: the dual satisfies the axioms, and the double dual is H.
func TestDual(t *testing.T) {
	for _, h := range []*Hopf{Taft(3, 2, 7), Group(symmetric(), 5)} {
		d := Dual(h)
		if err := d.Check(); err != nil {
			t.Fatal(err)
		}
		dd := Dual(d)
		for i := range h.N {
			if !slices.Equal(dd.Comul[i], h.Comul[i]) || !slices.Equal(dd.Antipode[i], h.Antipode[i]) {
				t.Error("the double dual is different")
			}
		}
	}
	// S_3 has two homomorphisms to the nonzero numbers modulo 5.
	if n := len(Dual(Group(symmetric(), 5)).GroupLikes()); n != 2 {
		t.Errorf("%d characters of S_3", n)
	}
}

// thm:hpfm-shear: the shear is bijective for Hopf algebras, and not for the
// monoid {1, 0} under multiplication.
func TestShear(t *testing.T) {
	for _, h := range []*Hopf{Taft(2, 2, 3), Taft(3, 2, 7), Group(symmetric(), 5)} {
		if r := h.ShearRank(); r != h.N*h.N {
			t.Errorf("rank %d, want %d", r, h.N*h.N)
		}
	}
	m := Group([][]int{{0, 1}, {1, 1}}, 5)
	if m.Check() == nil {
		t.Error("the monoid {1, 0} passed as a group")
	}
	if r := m.ShearRank(); r != 3 {
		t.Errorf("rank %d for the monoid, want 3", r)
	}
}
