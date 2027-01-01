package psd

import (
	"math/big"
	"math/rand/v2"
	"testing"
)

// All tests are exact: the entries are rational numbers.

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func randInts(r *rand.Rand, m, n int, k int64) Matrix {
	a := New(m, n)
	for i := range a {
		for j := range a[i] {
			a[i][j].SetInt64(r.Int64N(2*k+1) - k)
		}
	}
	return a
}

// randPSD returns X X^T for a random integer matrix X with n rows and k
// columns, a positive semidefinite matrix of rank at most k.
func randPSD(r *rand.Rand, n, k int) Matrix {
	x := randInts(r, n, k, 3)
	return Mul(x, x.T())
}

func randSym(r *rand.Rand, n int, k int64) Matrix {
	a := randInts(r, n, n, k)
	return Add(a, a.T())
}

func TestElimination(t *testing.T) {
	m := FromInts([][]int64{{4, 2, -2}, {2, 5, 1}, {-2, 1, 3}})
	piv, err := Pivots(m)
	if err != nil {
		t.Fatal(err)
	}
	want := []*big.Rat{rat(4, 1), rat(4, 1), rat(1, 1)}
	for i := range want {
		if piv[i].Cmp(want[i]) != 0 {
			t.Fatalf("pivots %v, want 4, 4, 1", piv)
		}
	}
	if Det(m).Cmp(rat(16, 1)) != 0 {
		t.Fatalf("det %v, want 16", Det(m))
	}
	s, err := SchurComplement(m, 1)
	if err != nil {
		t.Fatal(err)
	}
	if !s.Equal(FromInts([][]int64{{4, 2}, {2, 2}})) {
		t.Fatalf("Schur complement %v", s)
	}
	if !IsPD(m) {
		t.Fatal("M is positive definite")
	}
	inv, _ := Inverse(m)
	if !Mul(m, inv).Equal(Identity(3)) {
		t.Fatal("inverse")
	}
}

func TestZeroPivot(t *testing.T) {
	// A zero pivot with a zero row is allowed; with a nonzero entry it is not.
	ok := FromInts([][]int64{{0, 0, 0}, {0, 2, 1}, {0, 1, 1}})
	bad := FromInts([][]int64{{0, 1}, {1, 5}})
	if !IsPSD(ok) || IsPD(ok) {
		t.Fatal("diag(0) plus a positive definite block is semidefinite, not definite")
	}
	if IsPSD(bad) {
		t.Fatal("[[0, 1], [1, 5]] has determinant -1")
	}
}

// TestAgainstDeterminants compares IsPSD with the test by all principal
// minors on random symmetric 3 by 3 matrices.
func TestAgainstDeterminants(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 1))
	subsets := [][]int{{0}, {1}, {2}, {0, 1}, {0, 2}, {1, 2}, {0, 1, 2}}
	for trial := 0; trial < 3000; trial++ {
		a := randSym(r, 3, 2)
		minors := true
		for _, s := range subsets {
			sub := New(len(s), len(s))
			for i, p := range s {
				for j, q := range s {
					sub[i][j].Set(a[p][q])
				}
			}
			if Det(sub).Sign() < 0 {
				minors = false
			}
		}
		if IsPSD(a) != minors {
			t.Fatalf("IsPSD(%v) = %v, principal minors say %v", a, IsPSD(a), minors)
		}
	}
}

func TestSchurProduct(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for trial := 0; trial < 300; trial++ {
		n := 2 + r.IntN(3)
		a, b := randPSD(r, n, 1+r.IntN(n)), randPSD(r, n, 1+r.IntN(n))
		if !IsPSD(Hadamard(a, b)) {
			t.Fatalf("the Schur product of %v and %v is not positive semidefinite", a, b)
		}
	}
}

func TestSquaresCanFail(t *testing.T) {
	a := FromInts([][]int64{{1, 1}, {1, 1}})
	b := FromInts([][]int64{{2, 1}, {1, 1}})
	if !Loewner(a, b) || Loewner(Mul(a, a), Mul(b, b)) {
		t.Fatal("the pair of the opening: A <= B but not A^2 <= B^2")
	}
	// Random pairs 0 <= A <= B: some keep the order of the squares, some do not.
	r := rand.New(rand.NewPCG(3, 4))
	kept, lost := 0, 0
	for trial := 0; trial < 2000; trial++ {
		a := randPSD(r, 2, 2)
		b := Add(a, randPSD(r, 2, 1))
		if Loewner(Mul(a, a), Mul(b, b)) {
			kept++
		} else {
			lost++
		}
	}
	if kept == 0 || lost == 0 {
		t.Fatalf("kept %d, lost %d", kept, lost)
	}
}

func TestChoi(t *testing.T) {
	ct := Choi(Transpose, 2)
	if IsPSD(ct) {
		t.Fatal("the Choi matrix of the transpose is the swap, with the eigenvalue -1")
	}
	id := Choi(func(x Matrix) Matrix { return x.Clone() }, 2)
	if !IsPSD(id) {
		t.Fatal("the identity map is completely positive")
	}
	for _, c := range []struct {
		c  *big.Rat
		cp bool
	}{{rat(0, 1), true}, {rat(1, 2), true}, {rat(3, 5), false}, {rat(1, 1), false}} {
		if got := IsPSD(Choi(Reduction(c.c), 2)); got != c.cp {
			t.Fatalf("c = %v: Choi matrix positive semidefinite %v, want %v", c.c, got, c.cp)
		}
	}
	// Psi_1 is positive: it maps random matrices x x^T of rank one to positive semidefinite matrices.
	r := rand.New(rand.NewPCG(5, 6))
	psi := Reduction(rat(1, 1))
	for trial := 0; trial < 200; trial++ {
		if x := randPSD(r, 2, 1); !IsPSD(psi(x)) {
			t.Fatalf("Psi_1(%v) is not positive semidefinite", x)
		}
	}
}

func TestGCDAndHilbert(t *testing.T) {
	g := GCD(8)
	if !IsPD(g) || Det(g).Cmp(rat(768, 1)) != 0 {
		t.Fatalf("gcd matrix: det %v, want 768", Det(g))
	}
	if Det(Hilbert(3)).Cmp(rat(1, 2160)) != 0 || Det(Hilbert(4)).Cmp(rat(1, 6048000)) != 0 {
		t.Fatal("Hilbert determinants")
	}
	if !IsPD(Hilbert(6)) {
		t.Fatal("the Hilbert matrix is positive definite")
	}
}
