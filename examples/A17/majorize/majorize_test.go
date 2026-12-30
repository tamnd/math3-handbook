package majorize

import (
	"math/big"
	"math/rand"
	"testing"
)

// The lists of Section 3.1: y = (7, 3, 2, 0) and x = (4, 4, 2, 2).
func TestOpening(t *testing.T) {
	y, x := Ints(7, 3, 2, 0), Ints(4, 4, 2, 2)
	if !Majorized(x, y) || Majorized(y, x) {
		t.Fatal("expected x majorized by y and not the other way")
	}
	trs, err := TransfersDown(x, y)
	if err != nil {
		t.Fatal(err)
	}
	want := []Transfer{{0, 1, R(3, 4)}, {0, 3, R(2, 3)}}
	if len(trs) != len(want) {
		t.Fatalf("got %d transfers, want 2", len(trs))
	}
	for i, tr := range trs {
		if tr.J != want[i].J || tr.K != want[i].K || tr.T.Cmp(want[i].T) != 0 {
			t.Fatalf("transfer %d is %v, want %v", i, tr, want[i])
		}
	}
	// The matrix D = T_2 T_1 of the chapter.
	d := Product(trs, 4)
	rows := [][]*big.Rat{
		{R(1, 2), R(1, 6), R(0, 1), R(1, 3)},
		{R(1, 4), R(3, 4), R(0, 1), R(0, 1)},
		{R(0, 1), R(0, 1), R(1, 1), R(0, 1)},
		{R(1, 4), R(1, 12), R(0, 1), R(2, 3)},
	}
	for i := range rows {
		if !Vec(d[i]).Equal(rows[i]) {
			t.Fatalf("row %d of D is %v", i, d[i])
		}
	}
	if !DoublyStochastic(d) || !MulVec(d, y).Equal(x) {
		t.Fatal("D is not doubly stochastic or Dy is not x")
	}
}

func TestOrder(t *testing.T) {
	if !Majorized(Ints(1, 1, 1), Ints(3, 0, 0)) || !Majorized(Ints(0, 3, 0), Ints(3, 0, 0)) {
		t.Fatal("wrong order on simple lists")
	}
	// (4, 1, 1) and (3, 3, 0) are not comparable.
	if Majorized(Ints(4, 1, 1), Ints(3, 3, 0)) || Majorized(Ints(3, 3, 0), Ints(4, 1, 1)) {
		t.Fatal("expected incomparable lists")
	}
	// (3, 2, 1) is weakly majorized by (5, 2, 0), with a smaller total.
	if !WeaklyMajorized(Ints(3, 2, 1), Ints(5, 2, 0)) || Majorized(Ints(3, 2, 1), Ints(5, 2, 0)) {
		t.Fatal("wrong weak order")
	}
}

func randomVec(r *rand.Rand, n int) Vec {
	v := make(Vec, n)
	for i := range v {
		v[i] = R(int64(r.Intn(21)-10), int64(1+r.Intn(4)))
	}
	return v
}

// randomDS returns a random doubly stochastic n by n matrix, a combination of
// a few random permutation matrices with random rational weights.
func randomDS(r *rand.Rand, n int) Matrix {
	k := 1 + r.Intn(2*n)
	w := make([]int64, k)
	var tot int64
	for i := range w {
		w[i] = int64(1 + r.Intn(9))
		tot += w[i]
	}
	var terms []Term
	for i := range w {
		terms = append(terms, Term{Weight: R(w[i], tot), Perm: r.Perm(n)})
	}
	return Combine(terms, n)
}

// For x = Dy with D doubly stochastic, x is majorized by y, and the transfers
// of both parts of the lemma lead from y to x within their bounds.
func TestTransfersRandom(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(6)
		y := randomVec(r, n)
		x := MulVec(randomDS(r, n), y)
		if !Majorized(x, y) {
			t.Fatalf("Dy is not majorized by y: %v %v", x, y)
		}
		down, err := TransfersDown(Down(x), Down(y))
		if err != nil {
			t.Fatal(err)
		}
		if n > 0 && len(down) > n-1 {
			t.Fatalf("part 1 used %d > n - 1 steps", len(down))
		}
		cur := Down(y)
		for _, tr := range down {
			next := tr.Apply(cur)
			if !decreasing(next) || !Majorized(Down(x), next) || !Majorized(next, cur) {
				t.Fatal("a step of part 1 breaks the lemma")
			}
			cur = next
		}
		trs, err := Transfers(x, y)
		if err != nil {
			t.Fatal(err)
		}
		if len(trs) > 2*n-2 && n > 1 {
			t.Fatalf("part 2 used %d > 2n - 2 steps", len(trs))
		}
		if !MulVec(Product(trs, n), y).Equal(x) {
			t.Fatal("the product of the transfers does not send y to x")
		}
	}
	if _, err := Transfers(Ints(3, 0, 0), Ints(1, 1, 1)); err != ErrNotMajorized {
		t.Fatal("expected ErrNotMajorized")
	}
}

// The matrix of the example of Section 3.4, and random 4 by 4 matrices. The
// test prints the largest number of terms for n = 4, for the comparison with
// the bound (n - 1)^2 + 1 = 10 of the exercise.
func TestBirkhoff(t *testing.T) {
	d := Matrix{
		{R(1, 2), R(1, 4), R(1, 4)},
		{R(1, 2), R(1, 2), R(0, 1)},
		{R(0, 1), R(1, 4), R(3, 4)},
	}
	terms, err := Birkhoff(d)
	if err != nil {
		t.Fatal(err)
	}
	back := Combine(terms, 3)
	for i := range d {
		if !Vec(back[i]).Equal(d[i]) {
			t.Fatal("the terms do not add up to D")
		}
	}
	r := rand.New(rand.NewSource(2))
	most := 0
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(5)
		m := randomDS(r, n)
		terms, err := Birkhoff(m)
		if err != nil {
			t.Fatal(err)
		}
		z := 0
		for i := range m {
			for j := range m[i] {
				if m[i][j].Sign() > 0 {
					z++
				}
			}
		}
		if len(terms) > z-n+1 {
			t.Fatalf("%d terms, more than z - n + 1 = %d", len(terms), z-n+1)
		}
		back := Combine(terms, n)
		for i := range m {
			if !Vec(back[i]).Equal(m[i]) {
				t.Fatal("the terms do not add up to the matrix")
			}
		}
		if n == 4 && len(terms) > most {
			most = len(terms)
		}
	}
	t.Logf("largest number of terms for n = 4: %d", most)
	if _, err := Birkhoff(Matrix{{R(1, 1), R(1, 1)}, {R(0, 1), R(0, 1)}}); err != ErrNotDoublyStochastic {
		t.Fatal("expected ErrNotDoublyStochastic")
	}
}
