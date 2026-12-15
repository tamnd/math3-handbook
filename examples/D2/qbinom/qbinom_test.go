package qbinom

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D2/poly"
)

func TestSmall(t *testing.T) {
	if got := QFactorial(3); !poly.Equal(got, poly.New(1, 2, 2, 1)) {
		t.Errorf("[3]_q! = %v", got)
	}
	if got := Gaussian(4, 2); !poly.Equal(got, poly.New(1, 1, 2, 1, 1)) {
		t.Errorf("[4 2]_q = %v", got)
	}
	// fig:qan-coefficients
	want := poly.New(1, 1, 2, 3, 5, 5, 7, 7, 8, 7, 7, 5, 5, 3, 2, 1, 1)
	if got := Gaussian(8, 4); !poly.Equal(got, want) {
		t.Errorf("[8 4]_q = %v", got)
	}
}

// prop:qan-polynomial, thm:qan-inversions-of-words, prop:qan-symmetry and
// the second q-Pascal rule of thm:qan-pascal, for n <= 12.
func TestGaussian(t *testing.T) {
	for n := 0; n <= 12; n++ {
		for k := 0; k <= n; k++ {
			g := Gaussian(n, k)
			q, r := GaussianQuotient(n, k)
			if !poly.Equal(g, q) || r.Deg() >= 0 {
				t.Fatalf("[%d %d]: recurrence %v, quotient %v rem %v", n, k, g, q, r)
			}
			if !poly.Equal(g, WordInversions(n, k)) {
				t.Fatalf("[%d %d]: inversions of words differ", n, k)
			}
			if !poly.Equal(g, Gaussian(n, n-k)) {
				t.Fatalf("[%d %d]: not symmetric", n, k)
			}
			if n >= 1 && k >= 1 && k < n {
				s := poly.Add(poly.Mul(poly.Monomial(1, n-k), Gaussian(n-1, k-1)), Gaussian(n-1, k))
				if !poly.Equal(g, s) {
					t.Fatalf("[%d %d]: second rule fails", n, k)
				}
			}
			for i := 0; 2*i <= k*(n-k); i++ { // unimodal and palindromic
				if g.Coeff(i).Cmp(g.Coeff(k*(n-k)-i)) != 0 ||
					(i > 0 && g.Coeff(i).Cmp(g.Coeff(i-1)) < 0) {
					t.Fatalf("[%d %d]: not unimodal", n, k)
				}
			}
		}
	}
}

// thm:qan-subspace-count for p = 2, 3 and n <= 4.
func TestSubspaces(t *testing.T) {
	for _, p := range []int{2, 3} {
		for n := 1; n <= 4; n++ {
			for k := 0; k <= n; k++ {
				want := Gaussian(n, k).Eval(big.NewInt(int64(p)))
				if got := CountSubspaces(p, n, k); want.Cmp(big.NewInt(int64(got))) != 0 {
					t.Errorf("p = %d, n = %d, k = %d: %d subspaces, formula %v", p, n, k, got, want)
				}
			}
		}
	}
}

// thm:qan-gl-order for small p and n.
func TestGL(t *testing.T) {
	for _, c := range [][2]int{{2, 1}, {2, 2}, {2, 3}, {2, 4}, {3, 1}, {3, 2}, {3, 3}, {5, 2}} {
		p, n := c[0], c[1]
		if got := CountGL(p, n); GLOrder(p, n).Cmp(big.NewInt(int64(got))) != 0 {
			t.Errorf("|GL_%d(F_%d)| = %d, formula %v", n, p, got, GLOrder(p, n))
		}
	}
}

// thm:qan-maximal-chains and the q-multinomial: [n]_q! is the product of
// [1]_q, ..., [n]_q, and QMultinomial(1, ..., 1) agrees with it.
func TestMultinomial(t *testing.T) {
	for n := 1; n <= 8; n++ {
		ones := make([]int, n)
		for i := range ones {
			ones[i] = 1
		}
		if !poly.Equal(QMultinomial(ones...), QFactorial(n)) {
			t.Errorf("n = %d: multinomial of ones", n)
		}
	}
	q, _ := poly.DivMonic(QFactorial(7), poly.Prod(QFactorial(2), QFactorial(3), QFactorial(2)))
	if !poly.Equal(QMultinomial(2, 3, 2), q) {
		t.Errorf("[7; 2, 3, 2]_q")
	}
}
