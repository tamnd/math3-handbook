package stone

import "testing"

// The exercise exr:stn-compute: P({0, ..., n-1}) has n ultrafilters, and each is principal.
func TestUltrafiltersArePrincipal(t *testing.T) {
	for n := 1; n <= 4; n++ {
		b := Algebra{n}
		us := b.Ultrafilters()
		if len(us) != n {
			t.Errorf("n = %d: %d ultrafilters", n, len(us))
		}
		for _, u := range us {
			principal := false
			for i := range n {
				if u == b.Principal(i) {
					principal = true
				}
			}
			if !principal {
				t.Errorf("n = %d: the ultrafilter %b is not principal", n, u)
			}
		}
	}
}

// The free Boolean algebra on two generators is Clop of 2^2: the sets e(x) and e(y) generate all 16 subsets of
// the four points 00, 01, 10, 11, coded as 0, 1, 2, 3 with x the high bit.
func TestFreeOnTwo(t *testing.T) {
	ex := 1<<2 | 1<<3 // the points with x = 1
	ey := 1<<1 | 1<<3 // the points with y = 1
	if got := Generated(4, []int{ex, ey}); got != 16 {
		t.Errorf("the free algebra on two generators has %d elements, want 16", got)
	}
	if got := Generated(3, []int{1}); got != 4 {
		t.Errorf("one set generates %d elements, want 4", got)
	}
}

// The dual of an injective homomorphism is onto (thm:stn-maps, part 4), and that of a homomorphism that is not
// injective is not onto.
func TestDualOfEmbedding(t *testing.T) {
	cases := []struct {
		h    Hom
		onto bool
	}{
		{Hom{2, 3, []int{0, 1, 1}}, true},    // g is onto, so h is injective
		{Hom{3, 4, []int{0, 1, 2, 2}}, true}, // the same
		{Hom{3, 2, []int{0, 1}}, false},      // g misses 2, so h({2}) = 0
		{Hom{4, 4, []int{3, 2, 1, 0}}, true}, // an automorphism
	}
	for _, c := range cases {
		a, b := Algebra{c.h.M}, Algebra{c.h.N}
		hit := map[uint64]bool{}
		for _, v := range b.Ultrafilters() {
			u := c.h.Dual(v)
			if !a.IsUltrafilter(u) {
				t.Fatalf("%v: the dual of %b is no ultrafilter", c.h, v)
			}
			hit[u] = true
		}
		if onto := len(hit) == len(a.Ultrafilters()); onto != c.onto {
			t.Errorf("%v: onto = %v, want %v", c.h, onto, c.onto)
		}
	}
}

// The pieces of the Cantor set at step 2 are [0, 1/9], [2/9, 1/3], [2/3, 7/9], [8/9, 1], and the cylinder of the
// word t goes to the piece with the left end of exr:stn-cylinders.
func TestCantorPieces(t *testing.T) {
	want := []int{0, 2, 6, 8}
	got := Pieces(2)
	for i := range want {
		if got[i] != want[i] {
			t.Fatalf("Pieces(2) = %v, want %v", got, want)
		}
	}
	words := [][]int{{0, 0}, {0, 1}, {1, 0}, {1, 1}}
	for i, w := range words {
		if Piece(w) != want[i] {
			t.Errorf("the word %v gives %d, want %d", w, Piece(w), want[i])
		}
	}
	if n := len(Pieces(5)); n != 32 {
		t.Errorf("step 5 has %d intervals", n)
	}
}
