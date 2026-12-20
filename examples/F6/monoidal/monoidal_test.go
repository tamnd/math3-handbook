package monoidal

import (
	"math/big"
	"math/rand"
	"testing"
)

// TestSwap checks that the swap of Q^2 ⊗ Q^3 is a 6 × 6 permutation
// matrix whose square, the swap of Q^3 ⊗ Q^2 after it, is the identity.
func TestSwap(t *testing.T) {
	s := Braid(Even(2), Even(3))
	if s.Rows() != 6 || s.Cols() != 6 {
		t.Fatalf("swap is %d × %d, want 6 × 6", s.Rows(), s.Cols())
	}
	one := big.NewRat(1, 1)
	for i := range s {
		ones := 0
		for j := range s[i] {
			switch {
			case s[i][j].Cmp(one) == 0:
				ones++
			case s[i][j].Sign() != 0:
				t.Fatalf("swap has entry %v", s[i][j])
			}
		}
		if ones != 1 {
			t.Fatalf("row %d of the swap has %d ones", i, ones)
		}
	}
	if Equal(s, Identity(6)) {
		t.Error("the swap of Q^2 ⊗ Q^3 is the identity")
	}
	if !Equal(Mul(Braid(Even(3), Even(2)), s), Identity(6)) {
		t.Error("the square of the swap is not the identity")
	}
	// e_0 ⊗ f_1 has the index 1 and goes to f_1 ⊗ e_0, with the index 2
	if s[2][1].Cmp(one) != 0 {
		t.Error("the swap does not send e_0 ⊗ f_1 to f_1 ⊗ e_0")
	}
}

// TestPentagon checks the pentagon on the dimensions 1, 2, 2, 3, both for
// plain and for graded spaces, and the triangle.
func TestPentagon(t *testing.T) {
	if !Pentagon(Even(1), Even(2), Even(2), Even(3)) {
		t.Error("the pentagon fails on the dimensions 1, 2, 2, 3")
	}
	if !Pentagon(Graded{1}, Graded{0, 1}, Graded{1, 1}, Graded{0, 1, 1}) {
		t.Error("the pentagon fails on graded spaces")
	}
	a := Assoc(Even(1), Even(2), Even(2))
	if !Equal(a, Identity(4)) {
		t.Error("the associator does not have the identity matrix")
	}
	if !Triangle(Even(2), Even(3)) {
		t.Error("the triangle fails")
	}
}

// TestHexagons checks the hexagons and the symmetry for the swap and for
// the sign rule, and that the sign rule differs from the swap.
func TestHexagons(t *testing.T) {
	spaces := []Graded{Even(1), Even(2), {1}, {0, 1}, {1, 1}, {0, 1, 1}}
	for _, u := range spaces {
		for _, v := range spaces {
			if !Symmetric(u, v) {
				t.Errorf("σ σ ≠ 1 for %v, %v", u, v)
			}
			for _, w := range spaces {
				if !Hexagons(u, v, w) {
					t.Errorf("a hexagon fails for %v, %v, %v", u, v, w)
				}
			}
		}
	}
	odd := Graded{1}
	if !Equal(Braid(odd, odd), FromInts([][]int64{{-1}})) {
		t.Error("the braiding of two odd lines is not -1")
	}
}

// TestNatural checks that the Kronecker product is associative and that
// the swap is natural, on random rational matrices.
func TestNatural(t *testing.T) {
	r := rand.New(rand.NewSource(10))
	random := func(n, m int) Matrix {
		a := Zero(n, m)
		for i := range a {
			for j := range a[i] {
				a[i][j].SetFrac64(int64(r.Intn(11)-5), int64(r.Intn(4)+1))
			}
		}
		return a
	}
	for trial := 0; trial < 20; trial++ {
		a := random(1+r.Intn(3), 1+r.Intn(3))
		b := random(1+r.Intn(3), 1+r.Intn(3))
		c := random(1+r.Intn(3), 1+r.Intn(3))
		if !Equal(Kron(Kron(a, b), c), Kron(a, Kron(b, c))) {
			t.Fatal("(a ⊗ b) ⊗ c ≠ a ⊗ (b ⊗ c)")
		}
		if !Natural(a, b) {
			t.Fatal("the swap is not natural")
		}
		d := random(b.Cols(), 1+r.Intn(3))
		e := random(c.Cols(), 1+r.Intn(3))
		if !Equal(Mul(Kron(b, c), Kron(d, e)), Kron(Mul(b, d), Mul(c, e))) {
			t.Fatal("(b ⊗ c)(d ⊗ e) ≠ b d ⊗ c e")
		}
	}
}

// TestCurry checks that there are 3^(2·2) = 81 maps from a 2 × 2 set to a
// 3-set, that currying is a bijection onto the 9^2 maps X → Z^Y, and that
// uncurrying inverts it.
func TestCurry(t *testing.T) {
	nx, ny, nz := 2, 2, 3
	maps := AllMaps(nx*ny, nz)
	if len(maps) != 81 || Pow(Pow(nz, ny), nx) != 81 {
		t.Fatalf("%d maps X × Y → Z, want 81", len(maps))
	}
	seen := make(map[int]bool)
	for _, f := range maps {
		g := Curry(f, nx, ny, nz)
		seen[Code(g, Pow(nz, ny))] = true
		h := Uncurry(g, ny, nz)
		for k := range f {
			if f[k] != h[k] {
				t.Fatalf("uncurry(curry(%v)) = %v", f, h)
			}
		}
	}
	if len(seen) != 81 {
		t.Errorf("curry hits %d maps X → Z^Y, want 81", len(seen))
	}
	f := []int{0, 1, 2, 2} // f(0, 0) = 0, f(0, 1) = 1, f(1, 0) = 2, f(1, 1) = 2
	g := Curry(f, 2, 2, 3)
	if g[0] != 3 || g[1] != 8 {
		t.Errorf("curry(%v) = %v, want [3 8]", f, g)
	}
	if Eval(g[0], 1, 3) != 1 {
		t.Error("ev(f(0, -), 1) ≠ f(0, 1)")
	}
}
