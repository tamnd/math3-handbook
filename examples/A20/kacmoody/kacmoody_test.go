package kacmoody

import (
	"fmt"
	"math/big"
	"testing"
)

func sym(a int) [][]int { return [][]int{{2, -a}, {-a, 2}} }

// The type A_2 (a = 1) gives sl_3: three positive roots, each of multiplicity 1, and nothing above height 2.
func TestSl3(t *testing.T) {
	alg := New(sym(1), 8)
	for h := 1; h <= 8; h++ {
		for p := 0; p <= h; p++ {
			want := 0
			if (p == 1 && h-p == 0) || (p == 0 && h-p == 1) || (p == 1 && h-p == 1) {
				want = 1
			}
			if got := alg.Dim(p, h-p); got != want {
				t.Errorf("a = 1, degree (%d, %d): got %d, want %d", p, h-p, got, want)
			}
		}
	}
}

// The affine matrix (a = 2): the degrees (p, q) with |p - q| <= 1 have dimension 1, all others 0.
func TestAffine(t *testing.T) {
	alg := New(sym(2), 12)
	for h := 1; h <= 12; h++ {
		for p := 0; p <= h; p++ {
			q, want := h-p, 0
			if p-q <= 1 && q-p <= 1 {
				want = 1
			}
			if got := alg.Dim(p, q); got != want {
				t.Errorf("a = 2, degree (%d, %d): got %d, want %d", p, q, got, want)
			}
		}
	}
}

// The values of the plan for a = 3 (Section 2.8) and a = 4, as listed in Section 7.5.
func TestHyperbolic(t *testing.T) {
	type v struct{ p, q, m int }
	a3 := []v{{1, 1, 1}, {2, 2, 1}, {2, 3, 2}, {2, 4, 1}, {3, 3, 3}, {3, 4, 4}, {3, 5, 4}, {3, 6, 3}, {4, 4, 6},
		{4, 5, 9}, {4, 6, 9}, {5, 5, 16}, {5, 6, 23}, {5, 7, 27}, {6, 6, 39}, {6, 7, 60}, {7, 7, 107}}
	alg := NewBox(sym(3), 14, 7)
	for _, x := range a3 {
		if got := alg.Dim(x.p, x.q); got != x.m {
			t.Errorf("a = 3, degree (%d, %d): got %d, want %d", x.p, x.q, got, x.m)
		}
		if got := alg.Dim(x.q, x.p); got != x.m {
			t.Errorf("a = 3, degree (%d, %d): got %d, want %d by symmetry", x.q, x.p, got, x.m)
		}
	}
	alg4 := New(sym(4), 12)
	for k, m := range []int{1, 3, 8, 23, 64} {
		if got := alg4.Dim(k+2, k+2); got != m {
			t.Errorf("a = 4, degree (%d, %d): got %d, want %d", k+2, k+2, got, m)
		}
	}
}

// The real roots of a = 3 have multiplicity 1, and (2, 1) and (3, 1) are such roots. The Serre relation
// (ad e_1)^(1 - a_12) e_2 = 0 kills the degree (4, 1) and above.
func TestStrings(t *testing.T) {
	for a := 1; a <= 4; a++ {
		alg := New(sym(a), 8)
		for k := 0; k <= 6; k++ {
			want := 0
			if k <= a {
				want = 1
			}
			if got := alg.Dim(k, 1); got != want {
				t.Errorf("a = %d, degree (%d, 1): got %d, want %d", a, k, got, want)
			}
		}
	}
}

// For A = (2, -1; -2, 2) the degree (1, 2) has dimension 1 and (2, 1) has dimension 0; the transpose swaps them.
func TestTranspose(t *testing.T) {
	a := New([][]int{{2, -1}, {-2, 2}}, 6)
	at := New([][]int{{2, -2}, {-1, 2}}, 6)
	if a.Dim(1, 1) != 1 || at.Dim(1, 1) != 1 {
		t.Error("degree (1, 1) should have dimension 1")
	}
	if a.Dim(1, 2) != 1 || a.Dim(2, 1) != 0 || at.Dim(1, 2) != 0 || at.Dim(2, 1) != 1 {
		t.Error("the transposes should differ in the degrees (1, 2) and (2, 1)")
	}
}

// The lemma of Section 2.4: on each degree the map x -> ([e_j, x])_j is injective.
func TestVacuum(t *testing.T) {
	for _, a := range [][][]int{sym(3), {{2, -1, 0}, {-2, 2, -1}, {0, -3, 2}}, {{2, -2, -1}, {-2, 2, -1}, {-1, -1, 2}}} {
		alg := New(a, 7)
		for deg, s := range alg.spaces {
			if r := alg.ERank(s.deg); r != s.dim {
				t.Errorf("degree %s: rank %d, dimension %d", deg, r, s.dim)
			}
		}
	}
}

// The computed bracket is antisymmetric and satisfies the Jacobi identity on basis elements.
func TestJacobi(t *testing.T) {
	for _, a := range [][][]int{sym(3), {{2, -1}, {-3, 2}}, {{2, -2, -1}, {-2, 2, -1}, {-1, -1, 2}}} {
		alg := New(a, 8)
		var basis []Elem
		for _, s := range alg.spaces {
			if height(s.deg) <= 3 {
				for b := 0; b < s.dim; b++ {
					basis = append(basis, alg.Basis(s.deg, b))
				}
			}
		}
		for _, x := range basis {
			for _, y := range basis {
				xy, yx := alg.Bracket(x, y), alg.Bracket(y, x)
				xy.C.addScaled(big.NewRat(1, 1), yx.C)
				if !xy.C.isZero() {
					t.Fatalf("A = %v: [x, y] + [y, x] != 0 for degrees %v, %v", a, x.Deg, y.Deg)
				}
				for _, z := range basis {
					if height(x.Deg)+height(y.Deg)+height(z.Deg) > alg.MaxHeight {
						continue
					}
					j := alg.Bracket(x, alg.Bracket(y, z))
					j.C.addScaled(big.NewRat(1, 1), alg.Bracket(y, alg.Bracket(z, x)).C)
					j.C.addScaled(big.NewRat(1, 1), alg.Bracket(z, alg.Bracket(x, y)).C)
					if !j.C.isZero() {
						t.Fatalf("A = %v: Jacobi fails for degrees %v, %v, %v", a, x.Deg, y.Deg, z.Deg)
					}
				}
			}
		}
	}
}

// Witt's formula on two letters, for the exercise on the free Lie algebra.
func TestFreeDim(t *testing.T) {
	want := map[[2]int]int64{{1, 0}: 1, {1, 1}: 1, {2, 1}: 1, {3, 1}: 1, {2, 2}: 1, {4, 1}: 1, {3, 2}: 2, {2, 0}: 0, {3, 3}: 3}
	for d, w := range want {
		if got := FreeDim([]int{d[0], d[1]}); got != w {
			t.Errorf("free degree %v: got %d, want %d", d, got, w)
		}
	}
	alg := New(sym(3), 10)
	for h := 1; h <= 10; h++ {
		for p := 0; p <= h; p++ {
			if int64(alg.Dim(p, h-p)) > FreeDim([]int{p, h - p}) {
				t.Errorf("degree (%d, %d) larger than in the free Lie algebra", p, h-p)
			}
		}
	}
}

// Example prints the multiplicities of a = 3 up to the height 8, the computation of the exercise in Chapter 2.
func Example() {
	alg := New(sym(3), 8)
	for p := 1; p <= 4; p++ {
		for q := p; p+q <= 8; q++ {
			if m := alg.Dim(p, q); m > 0 {
				fmt.Printf("(%d,%d):%d ", p, q, m)
			}
		}
	}
	fmt.Println()
	// Output: (1,1):1 (1,2):1 (1,3):1 (2,2):1 (2,3):2 (2,4):1 (2,5):1 (3,3):3 (3,4):4 (3,5):4 (4,4):6
}
