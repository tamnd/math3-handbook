package postquantum

import (
	"math/rand"
	"slices"
	"testing"
)

func TestSmallTransform(t *testing.T) {
	r := Ring{N: 4, Q: 17, Zeta: 2, Levels: 2}
	a, b := []int64{1, 2, 0, 0}, []int64{3, 0, 0, 1}
	if got := r.MulDirect(a, b); !slices.Equal(got, []int64{1, 6, 0, 1}) {
		t.Errorf("a b = %v", got)
	}
	var va, vb []int64
	for _, x := range []int64{2, 8, 15, 9} {
		va = append(va, Eval(a, x, 17))
		vb = append(vb, Eval(b, x, 17))
	}
	if !slices.Equal(va, []int64{5, 0, 14, 2}) || !slices.Equal(vb, []int64{11, 5, 12, 1}) {
		t.Errorf("values %v %v", va, vb)
	}
	fa, n := r.NTT(a)
	if n != 4 || !slices.Equal(fa, []int64{5, 14, 0, 2}) {
		t.Errorf("NTT(a) = %v with %d products", fa, n)
	}
	if got := r.Mul(a, b); !slices.Equal(got, []int64{1, 6, 0, 1}) {
		t.Errorf("Mul = %v", got)
	}
	if PowMod(4, 15, 17) != 13 || PowMod(2, 15, 17) != 9 {
		t.Error("inverses modulo 17")
	}
}

func TestFigureEight(t *testing.T) {
	r := Ring{N: 8, Q: 17, Zeta: 3, Levels: 3}
	f, n := r.NTT([]int64{1, 2, 3, 4, 5, 6, 7, 8})
	if n != 12 || !slices.Equal(f, []int64{5, 0, 13, 8, 9, 11, 5, 8}) {
		t.Errorf("NTT = %v with %d products", f, n)
	}
}

func TestOrders(t *testing.T) {
	if Order(17, 3329) != 256 || PowMod(17, 128, 3329) != 3328 {
		t.Error("order of 17")
	}
	var squares []int64
	for e := 0; e <= 7; e++ {
		squares = append(squares, PowMod(17, 1<<e, 3329))
	}
	if !slices.Equal(squares, []int64{17, 289, 296, 1062, 2642, 2580, 1729, 3328}) {
		t.Errorf("squares %v", squares)
	}
	if 3328%512 == 0 || 3329%512 != 257 || 257*257%512 != 1 {
		t.Error("3329 modulo 512")
	}
	if Order(1753, 8380417) != 512 || (8380417-1)%512 != 0 {
		t.Error("order of 1753")
	}
	if PowMod(128, 3329-2, 3329) != 3303 {
		t.Error("128^-1 modulo 3329")
	}
	// The first constants of Appendix A of FIPS 203.
	var z []int64
	for k := 0; k < 8; k++ {
		z = append(z, PowMod(17, int64(BitRev(k, 7)), 3329))
	}
	if !slices.Equal(z, []int64{1, 1729, 2580, 3289, 2642, 630, 1897, 848}) {
		t.Errorf("zetas %v", z)
	}
}

func TestLeavesAreIrreducible(t *testing.T) {
	r := Ring{N: 256, Q: 3329, Zeta: 17, Levels: 7}
	seen := map[int64]bool{}
	for i := 0; i < 128; i++ {
		g := r.Leaf(i)
		if PowMod(g, (3329-1)/2, 3329) != 3328 {
			t.Errorf("leaf %d: %d is a square", i, g)
		}
		seen[g] = true
	}
	if len(seen) != 128 {
		t.Errorf("%d distinct leaves", len(seen))
	}
}

func randomPoly(rng *rand.Rand, n int, q int64) []int64 {
	a := make([]int64, n)
	for i := range a {
		a[i] = rng.Int63n(q)
	}
	return a
}

func TestProducts(t *testing.T) {
	rng := rand.New(rand.NewSource(11))
	for _, r := range []Ring{{256, 3329, 17, 7}, {256, 8380417, 1753, 8}} {
		for trial := 0; trial < 100; trial++ {
			a, b := randomPoly(rng, r.N, r.Q), randomPoly(rng, r.N, r.Q)
			if !slices.Equal(r.Mul(a, b), r.MulDirect(a, b)) {
				t.Fatalf("q = %d: products differ", r.Q)
			}
			if f, _ := r.NTT(a); !slices.Equal(r.InvNTT(f), a) {
				t.Fatalf("q = %d: inverse fails", r.Q)
			}
		}
		if _, n := r.NTT(make([]int64, r.N)); n != 128*r.Levels {
			t.Errorf("q = %d: %d products", r.Q, n)
		}
	}
}
