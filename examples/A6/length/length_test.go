package length

import (
	"math/big"
	"testing"
)

// The lengths of Section 9.4: Z/60 has length 4, Z/360 has length 6, and an
// abelian group of order n has length Omega(n), whatever its invariant factors.
func TestGroupLength(t *testing.T) {
	cases := []struct {
		inv  []int64
		want int
	}{
		{[]int64{1}, 0},
		{[]int64{12}, 3},
		{[]int64{60}, 4},
		{[]int64{360}, 6},
		{[]int64{6, 60}, 6},
		{[]int64{2, 2, 90}, 6},
		{[]int64{97}, 1},
		{[]int64{1 << 20}, 20},
	}
	for _, c := range cases {
		if got := GroupLength(c.inv); got != c.want {
			t.Errorf("GroupLength(%v) = %d, want %d", c.inv, got, c.want)
		}
	}
	f := Factors([]int64{6, 60})
	if len(f) != 3 || f[2] != 3 || f[3] != 2 || f[5] != 1 {
		t.Errorf("Factors(6, 60) = %v", f)
	}
}

// Omega computed by brute force, to check GroupLength on all n up to 2000.
func TestGroupLengthBrute(t *testing.T) {
	for n := int64(1); n <= 2000; n++ {
		k, m := 0, n
		for p := int64(2); m > 1; p++ {
			for m%p == 0 {
				m /= p
				k++
			}
		}
		if got := GroupLength([]int64{n}); got != k {
			t.Fatalf("GroupLength(%d) = %d, want %d", n, got, k)
		}
	}
}

// The lengths of F_p[x]/(f): x^4 + x = x (x + 1) (x^2 + x + 1) over F_2, and
// x^4 - x^2 = x^2 (x - 1) (x + 1) over F_5. x^2 + 1 is irreducible over F_3 and
// is (x + 2)(x + 3) over F_5. Constants have length 0.
func TestPolyLength(t *testing.T) {
	cases := []struct {
		f    []int64
		p    int64
		want int
	}{
		{[]int64{0, 1, 0, 0, 1}, 2, 3},
		{[]int64{0, 0, -1, 0, 1}, 5, 4},
		{[]int64{1, 0, 1}, 3, 1},
		{[]int64{1, 0, 1}, 5, 2},
		{[]int64{3}, 7, 0},
		{[]int64{0, 0, 0, 1}, 2, 3},
		{[]int64{1, 1, 0, 0, 0, 0, 0, 0, 0, 1}, 2, 1}, // x^9 + x + 1 is irreducible over F_2
		{[]int64{1, 0, 0, 0, 0, 0, 0, 0, 0, 1}, 2, 3}, // x^9 + 1 = (x + 1)(x^2 + x + 1)(x^6 + x^3 + 1)
	}
	for _, c := range cases {
		if got := PolyLength(c.f, c.p); got != c.want {
			t.Errorf("PolyLength(%v, %d) = %d, want %d", c.f, c.p, got, c.want)
		}
	}
}

// dot returns c . v for an integer vector c.
func dot(c []int64, v []*big.Rat) *big.Rat {
	s := new(big.Rat)
	for i, x := range v {
		s.Add(s, new(big.Rat).Mul(big.NewRat(c[i], 1), x))
	}
	return s
}

// checkFitting checks that ker and im are subspaces that A maps into
// themselves, that together they give a basis of Q^d, that A^n kills ker,
// and that A is injective on im.
func checkFitting(t *testing.T, a Matrix, n int, ker, im [][]*big.Rat) {
	t.Helper()
	d := len(a)
	if len(ker)+len(im) != d {
		t.Fatalf("dimensions %d + %d != %d", len(ker), len(im), d)
	}
	basis := make(Matrix, d)
	for i := range basis {
		basis[i] = make([]*big.Rat, d)
	}
	for j, v := range append(append([][]*big.Rat{}, ker...), im...) {
		for i := range v {
			basis[i][j] = v[i]
		}
	}
	if Rank(basis) != d {
		t.Fatalf("ker and im do not span Q^%d", d)
	}
	apply := func(m Matrix, v []*big.Rat) []*big.Rat {
		w := make([]*big.Rat, d)
		for i := range w {
			w[i] = new(big.Rat)
			for k := range v {
				w[i].Add(w[i], new(big.Rat).Mul(m[i][k], v[k]))
			}
		}
		return w
	}
	inSpan := func(s [][]*big.Rat, v []*big.Rat) bool {
		m := make(Matrix, d)
		for i := range m {
			m[i] = make([]*big.Rat, len(s)+1)
			for j, u := range s {
				m[i][j] = u[i]
			}
			m[i][len(s)] = v[i]
		}
		return Rank(m) == len(s)
	}
	for _, v := range ker {
		if !inSpan(ker, apply(a, v)) {
			t.Errorf("A does not map ker into itself")
		}
		w := v
		for k := 0; k < n; k++ {
			w = apply(a, w)
		}
		for _, x := range w {
			if x.Sign() != 0 {
				t.Errorf("A^%d does not kill %v", n, v)
			}
		}
	}
	images := [][]*big.Rat{}
	for _, v := range im {
		w := apply(a, v)
		if !inSpan(im, w) {
			t.Errorf("A does not map im into itself")
		}
		images = append(images, w)
	}
	if len(im) > 0 {
		m := make(Matrix, d)
		for i := range m {
			m[i] = make([]*big.Rat, len(im))
			for j, u := range images {
				m[i][j] = u[i]
			}
		}
		if Rank(m) != len(im) {
			t.Errorf("A is not injective on im")
		}
	}
}

// The matrix of Example ex:flen-fitting-matrix: n = 2, ker A^2 is the plane
// 4a + 2b + 3c = 0, and the image of A^2 is the line of e_1.
func TestFittingExample(t *testing.T) {
	a := NewMatrix([][]int64{{2, 1, 1}, {0, 0, 1}, {0, 0, 0}})
	n, ker, im := Fitting(a)
	if n != 2 || len(ker) != 2 || len(im) != 1 {
		t.Fatalf("n = %d, dim ker = %d, dim im = %d", n, len(ker), len(im))
	}
	for _, v := range ker {
		if dot([]int64{4, 2, 3}, v).Sign() != 0 {
			t.Errorf("%v is not in the plane", v)
		}
	}
	if y := im[0]; y[1].Sign() != 0 || y[2].Sign() != 0 || y[0].Sign() == 0 {
		t.Errorf("im = %v, not the line of e_1", y)
	}
	checkFitting(t, a, n, ker, im)
}

// More matrices: invertible (n = 0), nilpotent, the check of Section 9.5, the
// matrix of Example ex:flen-jordan-blocks, and a matrix with a long chain.
func TestFittingMore(t *testing.T) {
	cases := []struct {
		a      [][]int64
		n, dim int
	}{
		{[][]int64{{1, 2}, {3, 4}}, 0, 0},
		{[][]int64{{0, 1, 0}, {0, 0, 1}, {0, 0, 0}}, 3, 3},
		{[][]int64{{0, 1}, {0, 1}}, 1, 1},
		{[][]int64{{0, 1, 0}, {0, 0, 0}, {0, 0, 1}}, 2, 2},
		{[][]int64{{0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 0}, {1, 1, 1, 5}}, 3, 3},
		{[][]int64{{0, 0}, {0, 0}}, 1, 2},
	}
	for _, c := range cases {
		a := NewMatrix(c.a)
		n, ker, im := Fitting(a)
		if n != c.n || len(ker) != c.dim {
			t.Errorf("Fitting(%v): n = %d, dim ker = %d, want %d and %d", c.a, n, len(ker), c.n, c.dim)
			continue
		}
		checkFitting(t, a, n, ker, im)
	}
}
