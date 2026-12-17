package symmetric

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/poly"
)

func r(a int64) *big.Rat { return big.NewRat(a, 1) }

var es = []string{"e1", "e2", "e3"}

func TestCubes(t *testing.T) {
	out, steps, err := Reduce(PowerSum(3, 3))
	if err != nil {
		t.Fatal(err)
	}
	if got, want := out.String(es...), "e1^3 - 3 e1 e2 + 3 e3"; got != want {
		t.Errorf("x^3 + y^3 + z^3 = %s, want %s", got, want)
	}
	if len(steps) != 3 {
		t.Errorf("%d steps, want 3", len(steps))
	}
	// the leading monomials of the steps: x^3, x^2 y, x y z
	want := [][]int{{3, 0, 0}, {2, 1, 0}, {1, 1, 1}}
	for i, s := range steps {
		if key(s.Lead) != key(want[i]) {
			t.Errorf("step %d removes x^%v, want %v", i, s.Lead, want[i])
		}
	}
}

func TestSquares(t *testing.T) {
	out, _, err := Reduce(PowerSum(3, 2))
	if err != nil {
		t.Fatal(err)
	}
	if got, want := out.String(es...), "e1^2 - 2 e2"; got != want {
		t.Errorf("x^2 + y^2 + z^2 = %s, want %s", got, want)
	}
}

func TestDiscriminant(t *testing.T) {
	// (x - y)^2 (x - z)^2 (y - z)^2 for a monic cubic with e1 = 0 is
	// -4 e2^3 - 27 e3^2: for x^3 + a x + b, e2 = a and e3 = -b.
	x := Monomial(r(1), []int{1, 0, 0})
	y := Monomial(r(1), []int{0, 1, 0})
	z := Monomial(r(1), []int{0, 0, 1})
	m1 := r(-1)
	d := Mul(Mul(Add(x, m1, y), Add(x, m1, z)), Add(y, m1, z))
	out, _, err := Reduce(Mul(d, d))
	if err != nil {
		t.Fatal(err)
	}
	want := "-4 e1^3 e3 + e1^2 e2^2 + 18 e1 e2 e3 - 4 e2^3 - 27 e3^2"
	if got := out.String(es...); got != want {
		t.Errorf("discriminant = %s, want %s", got, want)
	}
}

func TestNotSymmetric(t *testing.T) {
	p := Monomial(r(1), []int{2, 1, 0})
	if _, _, err := Reduce(p); err != ErrNotSymmetric {
		t.Errorf("x^2 y: err = %v, want ErrNotSymmetric", err)
	}
}

func TestNewton(t *testing.T) {
	// the roots 1, 2, 3: e = 6, 11, 6 and p_k = 1 + 2^k + 3^k
	e := []*big.Rat{nil, r(6), r(11), r(6)}
	p := PowerSums(e, 5)
	want := []int64{6, 14, 36, 98, 276}
	for i, w := range want {
		if p[i].Cmp(r(w)) != 0 {
			t.Errorf("p_%d = %s, want %d", i+1, p[i].RatString(), w)
		}
	}
	back := Elementaries(append([]*big.Rat{nil}, p[:3]...))
	for i, w := range []int64{6, 11, 6} {
		if back[i].Cmp(r(w)) != 0 {
			t.Errorf("e_%d = %s, want %d", i+1, back[i].RatString(), w)
		}
	}
}

func TestNewtonSymbolic(t *testing.T) {
	// p_4 in four variables, reduced, gives Newton's p_4 in e_1 ... e_4
	out, _, err := Reduce(PowerSum(4, 4))
	if err != nil {
		t.Fatal(err)
	}
	want := "e1^4 - 4 e1^2 e2 + 4 e1 e3 + 2 e2^2 - 4 e4"
	if got := out.String("e1", "e2", "e3", "e4"); got != want {
		t.Errorf("p_4 = %s, want %s", got, want)
	}
}

func TestResultantRational(t *testing.T) {
	f := poly.New(2, -3, 1) // (x - 1)(x - 2)
	g := poly.New(1, 0, 1)  // x^2 + 1: g(1) g(2) = 2 * 5
	if got := Resultant(f, g); got.Cmp(r(10)) != 0 {
		t.Errorf("Res = %s, want 10", got.RatString())
	}
	if got := Resultant(poly.New(-2, 0, 1), poly.New(-3, 0, 1)); got.Cmp(r(1)) != 0 {
		t.Errorf("Res(x^2 - 2, x^2 - 3) = %s, want 1", got.RatString())
	}
	if got := Resultant(f, poly.New(-1, 1)); got.Sign() != 0 {
		t.Errorf("Res with the common root 1 = %s, want 0", got.RatString())
	}
}

func TestResultantSum(t *testing.T) {
	// Res_x(x^2 - 2, (y - x)^3 - 3), with (y - x)^3 - 3 =
	// -x^3 + 3y x^2 - 3y^2 x + y^3 - 3
	f := poly.New(-2, 0, 1)
	g := Bivariate{poly.New(-3, 0, 0, 1), poly.New(0, 0, -3), poly.New(0, 3), poly.New(-1)}
	got, err := ResultantY(f, g)
	if err != nil {
		t.Fatal(err)
	}
	want := poly.New(1, -36, 12, -6, -6, 0, 1)
	if !poly.Equal(got, want) {
		t.Errorf("resultant = %v, want %v", got, want)
	}
}

func TestSymmetricCheck(t *testing.T) {
	if !IsSymmetric(Elementary(4, 2)) {
		t.Error("e_2 in four variables is not symmetric")
	}
	if Elementary(4, 2).String("a", "b", "c", "d") != "a b + a c + a d + b c + b d + c d" {
		t.Errorf("e_2 = %s", Elementary(4, 2).String("a", "b", "c", "d"))
	}
}
