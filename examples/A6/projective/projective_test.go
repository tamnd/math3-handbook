package projective

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

func rats(a [][]int64) [][]*big.Rat {
	r := make([][]*big.Rat, len(a))
	for i := range a {
		r[i] = make([]*big.Rat, len(a[i]))
		for j := range a[i] {
			r[i][j] = big.NewRat(a[i][j], 1)
		}
	}
	return r
}

func TestIdempotentQ(t *testing.T) {
	cases := []struct {
		name  string
		e     [][]int64
		trace int64
		rank  int
	}{
		{"projection on the first axis", [][]int64{{1, 0}, {0, 0}}, 1, 1},
		{"projection along (1, -1)", [][]int64{{1, 1}, {0, 0}}, 1, 1},
		{"identity", [][]int64{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, 3, 3},
		{"rank 2 in Q^3", [][]int64{{1, 0, 2}, {0, 1, 3}, {0, 0, 0}}, 2, 2},
	}
	for _, c := range cases {
		got, err := CheckQ(rats(c.e))
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if got.Trace.Cmp(big.NewRat(c.trace, 1)) != 0 || got.Rank != c.rank {
			t.Errorf("%s: trace %v rank %d, want %d and %d", c.name, got.Trace, got.Rank, c.trace, c.rank)
		}
	}
	if _, err := CheckQ(rats([][]int64{{1, 1}, {1, 1}})); err != ErrNotIdempotent {
		t.Errorf("the matrix of ones was accepted")
	}
}

// e = (b_i a_j) for a = (2, 1 + sqrt(-5)) and b = (-1, (1 - sqrt(-5))/2), with
// a_1 b_1 + a_2 b_2 = 1. Its image is isomorphic to I = (2, 1 + sqrt(-5)).
var ideal = [][]Z5{{{-2, 0}, {-1, -1}}, {{1, -1}, {3, 0}}}

func TestIdeal(t *testing.T) {
	R := Sqrt5{}
	got, err := CheckZ5(ideal)
	if err != nil {
		t.Fatal(err)
	}
	if got.Trace != R.One() || got.Rank != 1 {
		t.Errorf("trace %s rank %d, want 1 and 1", R.String(got.Trace), got.Rank)
	}
	// 1 - e is idempotent of rank 1 too, so R^2 = im e + im (1 - e)
	f := [][]Z5{{R.Sub(R.One(), ideal[0][0]), R.Neg(ideal[0][1])},
		{R.Neg(ideal[1][0]), R.Sub(R.One(), ideal[1][1])}}
	got, err = CheckZ5(f)
	if err != nil || got.Rank != 1 {
		t.Errorf("1 - e: %v, rank %d", err, got.Rank)
	}
	// the first row of e is -(2, 1 + sqrt(-5)), the generators of I
	if ideal[0][0] != R.Neg(Z5{2, 0}) || ideal[0][1] != R.Neg(Z5{1, 1}) {
		t.Errorf("the first row of e is not -(2, 1 + sqrt(-5))")
	}
	// the generators have norms 4 and 6, and no element has norm 2, so I is
	// not principal: a generator would have a norm dividing 4 and 6, and the
	// norm 1 would make I the whole ring, which does not contain 1 (the
	// elements of I have a + b even)
	if R.Norm(Z5{2, 0}) != 4 || R.Norm(Z5{1, 1}) != 6 {
		t.Errorf("wrong norms")
	}
	for a := int64(-2); a <= 2; a++ {
		for b := int64(-1); b <= 1; b++ {
			if R.Norm(Z5{a, b}) == 2 {
				t.Errorf("%s has norm 2", R.String(Z5{a, b}))
			}
		}
	}
	if _, err := CheckZ5([][]Z5{{{1, 1}}}); err != ErrNotIdempotent {
		t.Errorf("1 + sqrt(-5) was accepted as an idempotent")
	}
}

func TestResolution(t *testing.T) {
	Z := smith.Int{}
	cases := []struct {
		name string
		a    [][]int64
		rank int
		det  int64
	}{
		{"Z/2 + Z/4 from (2 4; 6 8)", [][]int64{{2, 4}, {6, 8}}, 2, 8},
		{"Z/2 from (2 4)", [][]int64{{2, 4}}, 1, 2},
		{"0 from (2 3)", [][]int64{{2, 3}}, 1, 1},
	}
	for _, c := range cases {
		d1, err := Resolution[*big.Int](Z, smith.Ints(c.a))
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if len(d1[0]) != c.rank {
			t.Errorf("%s: %d columns, want %d", c.name, len(d1[0]), c.rank)
			continue
		}
		// the images of d1 and a are equal, so the square d1 has |det| equal
		// to the order of the cokernel
		if len(d1) == c.rank {
			if got := new(big.Int).Abs(smith.Det[*big.Int](Z, d1)); got.Cmp(big.NewInt(c.det)) != 0 {
				t.Errorf("%s: |det d1| = %v, want %d", c.name, got, c.det)
			}
		}
	}
	// over Q[x]: (x^2 x^3) presents Q[x]/(x^2), resolved by x^2
	Q := smith.QX{}
	d1, err := Resolution[smith.Poly](Q, [][]smith.Poly{{smith.P(0, 0, 1), smith.P(0, 0, 0, 1)}})
	if err != nil {
		t.Fatal(err)
	}
	if len(d1[0]) != 1 || !Q.Equal(Q.Mul(Q.Normal(d1[0][0]), d1[0][0]), smith.P(0, 0, 1)) {
		t.Errorf("Q[x]/(x^2): d1 = %v", d1)
	}
}

// The ideal Q = (3, 1 + sqrt(-5)) with a = (3, 1 + sqrt(-5)) and
// b = (1, (-1 + sqrt(-5))/3) gives e = (b_i a_j), which is 1 minus the matrix
// of the ideal I = (2, 1 + sqrt(-5)) above.
func TestIdealThree(t *testing.T) {
	R := Sqrt5{}
	e := [][]Z5{{{3, 0}, {1, 1}}, {{-1, 1}, {-2, 0}}}
	got, err := CheckZ5(e)
	if err != nil || got.Trace != R.One() || got.Rank != 1 {
		t.Fatalf("e: %v, trace %s, rank %d", err, R.String(got.Trace), got.Rank)
	}
	for i := range e {
		for j := range e[i] {
			want := R.Neg(ideal[i][j])
			if i == j {
				want = R.Add(R.One(), want)
			}
			if e[i][j] != want {
				t.Errorf("e[%d][%d] = %s, want %s", i, j, R.String(e[i][j]), R.String(want))
			}
		}
	}
	// a_1 b_1 + a_2 b_2 = 3 + (1 + sqrt(-5))(-1 + sqrt(-5))/3 = 3 - 2 = 1
	if p := R.Mul(Z5{1, 1}, Z5{-1, 1}); p != R.Int(-6) {
		t.Errorf("(1 + sqrt(-5))(-1 + sqrt(-5)) = %s", R.String(p))
	}
}
