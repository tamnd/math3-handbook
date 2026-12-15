package smith

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/minpoly"
	"github.com/tamnd/math3-handbook/examples/A2/poly"
)

func equalPolys(a, b []poly.Poly) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if !poly.Equal(a[i], b[i]) {
			return false
		}
	}
	return true
}

func transpose(a minpoly.Matrix) minpoly.Matrix {
	t := minpoly.Zero(len(a))
	for i := range a {
		for j := range a {
			t[i][j] = new(big.Rat).Set(a[j][i])
		}
	}
	return t
}

// A unimodular S and its inverse, to hide a matrix in a similar one.
var (
	sMat  = [][]int64{{1, 1, 0, 0, 0}, {0, 1, 1, 0, 0}, {0, 0, 1, 1, 0}, {0, 0, 0, 1, 1}, {0, 0, 0, 0, 1}}
	siMat = [][]int64{{1, -1, 1, -1, 1}, {0, 1, -1, 1, -1}, {0, 0, 1, -1, 1}, {0, 0, 0, 1, -1}, {0, 0, 0, 0, 1}}
)

func TestSmithDiagonal(t *testing.T) {
	// diag(x, x + 1) has the Smith form diag(1, x(x + 1)): the gcd moves to the first place.
	m := PolyMatrix{{poly.New(0, 1), poly.Poly{}}, {poly.Poly{}, poly.New(1, 1)}}
	want := []poly.Poly{poly.New(1), poly.New(0, 1, 1)}
	if d := Smith(m); !equalPolys(d, want) {
		t.Fatalf("Smith %v", d)
	}
	// A matrix of rank 1 has one nonzero entry in its Smith form.
	m = PolyMatrix{{poly.New(0, 1), poly.New(0, 0, 1)}, {poly.New(0, 2), poly.New(0, 0, 2)}}
	if d := Smith(m); !poly.Equal(d[0], poly.New(0, 1)) || !d[1].IsZero() {
		t.Fatalf("Smith %v", d)
	}
}

func TestInvariantFactorsJordan(t *testing.T) {
	// J_2(1) + J_1(1): invariant factors x - 1 and (x - 1)^2.
	a := minpoly.FromInts([][]int64{{1, 1, 0}, {0, 1, 0}, {0, 0, 1}})
	want := []poly.Poly{poly.New(-1, 1), poly.New(1, -2, 1)}
	if f := InvariantFactors(a); !equalPolys(f, want) {
		t.Fatalf("factors %v", f)
	}
}

func TestCompanion(t *testing.T) {
	p := poly.New(5, -2, 0, 1) // x^3 - 2x + 5
	c := Companion(p)
	if !poly.Equal(minpoly.CharPoly(c), p) || !poly.Equal(minpoly.MinPoly(c), p) {
		t.Fatalf("companion of %v", p)
	}
	if f := InvariantFactors(c); len(f) != 1 || !poly.Equal(f[0], p) {
		t.Fatalf("factors %v", f)
	}
}

func TestRationalFormHidden(t *testing.T) {
	// R is the rational form with invariant factors x^2 + 1 and (x - 2)(x^2 + 1).
	d1, d2 := poly.New(1, 0, 1), poly.Mul(poly.New(-2, 1), poly.New(1, 0, 1))
	r := BlockDiagonal([]minpoly.Matrix{Companion(d1), Companion(d2)})
	a := minpoly.Mul(minpoly.Mul(minpoly.FromInts(sMat), r), minpoly.FromInts(siMat))
	if !minpoly.Equal(RationalForm(a), r) {
		t.Fatalf("rational form %v", RationalForm(a))
	}
	f := InvariantFactors(a)
	prod := poly.New(1)
	for _, g := range f {
		prod = poly.Mul(prod, g)
	}
	if !poly.Equal(prod, minpoly.CharPoly(a)) || !poly.Equal(f[len(f)-1], minpoly.MinPoly(a)) {
		t.Fatal("the product is not chi, or the last factor is not m")
	}
	e := ElementaryDivisors(f, []poly.Poly{poly.New(-2, 1), poly.New(1, 0, 1)})
	if e[0][0] != 0 || e[0][1] != 1 || e[1][0] != 1 || e[1][1] != 1 {
		t.Fatalf("elementary divisors %v", e)
	}
}

func TestSimilar(t *testing.T) {
	a := minpoly.FromInts([][]int64{{1, 2, 0}, {0, 1, 1}, {1, 0, 1}})
	if !Similar(a, transpose(a)) {
		t.Fatal("A is similar to its transpose")
	}
	// The two nilpotent matrices of Chapter 6 with chi = x^4 and m = x^2.
	n1 := minpoly.FromInts([][]int64{{0, 1, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 1}, {0, 0, 0, 0}})
	n2 := minpoly.FromInts([][]int64{{0, 1, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}})
	if Similar(n1, n2) {
		t.Fatal("N1 and N2 are not similar")
	}
}

func TestExerciseMatrixOfChapter6(t *testing.T) {
	// Jordan form J_3(1) + J_1(1) + J_2(-2): invariant factors x - 1 and (x - 1)^3 (x + 2)^2.
	a := minpoly.FromInts([][]int64{{0, 1, 4, 2, -1, 3}, {11, -4, 6, 0, -4, 4}, {13, -7, -1, -4, -2, -2},
		{-13, 7, 2, 5, 2, 2}, {-3, 2, 3, 2, 0, 3}, {-7, 4, -1, 1, 2, 0}})
	want := []poly.Poly{poly.New(-1, 1), poly.New(-4, 8, -1, -5, 1, 1)}
	if f := InvariantFactors(a); !equalPolys(f, want) {
		t.Fatalf("factors %v", f)
	}
}

func TestExerciseSimilarity(t *testing.T) {
	// The matrices of exr:rcf-compute-similar. All three have chi = (x - 1)^2 (x^2 - 2). A and B hide
	// C(x - 1) + C((x - 1)(x^2 - 2)); C hides C((x - 1)^2 (x^2 - 2)).
	a := minpoly.FromInts([][]int64{{0, -1, 1, 1}, {0, 1, 0, 0}, {0, -1, 1, -1}, {1, 1, -1, 0}})
	b := minpoly.FromInts([][]int64{{-4, -7, -5, 3}, {0, 1, 0, 0}, {2, 3, 3, -1}, {-1, -1, -1, 2}})
	c := minpoly.FromInts([][]int64{{3, -2, -1, 0}, {7, -4, 6, -8}, {-4, 2, -9, 10}, {-6, 3, -10, 12}})
	chi := poly.New(-2, 4, -1, -2, 1)
	for _, m := range []minpoly.Matrix{a, b, c} {
		if !poly.Equal(minpoly.CharPoly(m), chi) {
			t.Fatalf("chi %v", minpoly.CharPoly(m))
		}
	}
	two := []poly.Poly{poly.New(-1, 1), poly.New(2, -2, -1, 1)}
	if f := InvariantFactors(a); !equalPolys(f, two) {
		t.Fatalf("factors of A %v", f)
	}
	if f := InvariantFactors(b); !equalPolys(f, two) {
		t.Fatalf("factors of B %v", f)
	}
	if f := InvariantFactors(c); !equalPolys(f, []poly.Poly{chi}) {
		t.Fatalf("factors of C %v", f)
	}
	if !Similar(a, b) || Similar(a, c) || Similar(b, c) {
		t.Fatal("A ~ B, and C is similar to neither")
	}
	if !minpoly.Equal(RationalForm(c), Companion(chi)) {
		t.Fatal("C is cyclic")
	}
}
