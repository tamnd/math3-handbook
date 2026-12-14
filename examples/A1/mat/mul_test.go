package mat

import (
	"fmt"
	"math/rand"
	"testing"
)

func equal(a, b Matrix, tol float64) bool {
	if len(a) != len(b) || cols(a) != cols(b) {
		return false
	}
	for i := range a {
		for j := range a[i] {
			d := a[i][j] - b[i][j]
			if d > tol || d < -tol {
				return false
			}
		}
	}
	return true
}

func random(m, n int, r *rand.Rand) Matrix {
	a := Zero(m, n)
	for i := range a {
		for j := range a[i] {
			a[i][j] = r.Float64()*2 - 1
		}
	}
	return a
}

// The product of Section 3.2, Example ex:product-four-ways.
func TestMulExample(t *testing.T) {
	a := Matrix{{1, 2}, {3, 4}}
	b := Matrix{{2, 0}, {1, 3}}
	ab, err := Mul(a, b)
	if err != nil || !equal(ab, Matrix{{4, 6}, {10, 12}}, 0) {
		t.Fatalf("AB = %v, %v", ab, err)
	}
	ba, _ := Mul(b, a)
	if !equal(ba, Matrix{{2, 4}, {10, 14}}, 0) {
		t.Fatalf("BA = %v", ba)
	}
}

// Rotate and shear in the two orders, Example ex:composition-order.
func TestMulOrder(t *testing.T) {
	s := Matrix{{1, 1}, {0, 1}}
	r := Matrix{{0, -1}, {1, 0}}
	sr, _ := Mul(s, r)
	rs, _ := Mul(r, s)
	if !equal(sr, Matrix{{1, -1}, {1, 0}}, 0) || !equal(rs, Matrix{{0, -1}, {1, 1}}, 0) {
		t.Fatalf("SR = %v, RS = %v", sr, rs)
	}
}

func TestMulShape(t *testing.T) {
	if _, err := Mul(Zero(2, 3), Zero(2, 3)); err != ErrShape {
		t.Fatalf("err = %v", err)
	}
	if _, err := MulBlocked(Zero(2, 3), Zero(3, 2), 0); err != ErrShape {
		t.Fatalf("err = %v", err)
	}
}

// All three loops agree, on sizes that are not multiples of the tile.
func TestMulAgree(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, s := range [][3]int{{1, 1, 1}, {3, 5, 2}, {17, 9, 23}, {64, 64, 64}, {70, 33, 41}} {
		a, b := random(s[0], s[1], r), random(s[1], s[2], r)
		c1, _ := Mul(a, b)
		c2, _ := MulEntries(a, b)
		for _, tile := range []int{1, 4, 16, 100} {
			c3, _ := MulBlocked(a, b, tile)
			if !equal(c1, c3, 1e-12) {
				t.Fatalf("blocked %v tile %d", s, tile)
			}
		}
		if !equal(c1, c2, 1e-12) {
			t.Fatalf("entries %v", s)
		}
	}
}

// (AB)C = A(BC) and (AB)^T = B^T A^T, up to rounding.
func TestMulRules(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	a, b, c := random(4, 5, r), random(5, 3, r), random(3, 6, r)
	ab, _ := Mul(a, b)
	abc1, _ := Mul(ab, c)
	bc, _ := Mul(b, c)
	abc2, _ := Mul(a, bc)
	if !equal(abc1, abc2, 1e-12) {
		t.Fatal("(AB)C != A(BC)")
	}
	btat, _ := Mul(Transpose(b), Transpose(a))
	if !equal(Transpose(ab), btat, 0) {
		t.Fatal("(AB)^T != B^T A^T")
	}
	ia, _ := Mul(Identity(4), a)
	if !equal(ia, a, 0) {
		t.Fatal("IA != A")
	}
}

// The benchmarks give the data of fig:blocked-speed:
// go test -run XXX -bench Mul -benchtime 3x ./mat
func BenchmarkMul(bm *testing.B) {
	r := rand.New(rand.NewSource(3))
	for _, n := range []int{128, 256, 512, 1024} {
		a, b := random(n, n, r), random(n, n, r)
		bm.Run(fmt.Sprintf("entries/n=%d", n), func(bm *testing.B) {
			for i := 0; i < bm.N; i++ {
				MulEntries(a, b)
			}
		})
		bm.Run(fmt.Sprintf("rows/n=%d", n), func(bm *testing.B) {
			for i := 0; i < bm.N; i++ {
				Mul(a, b)
			}
		})
		bm.Run(fmt.Sprintf("tiled/n=%d", n), func(bm *testing.B) {
			for i := 0; i < bm.N; i++ {
				MulBlocked(a, b, 64)
			}
		})
	}
}
