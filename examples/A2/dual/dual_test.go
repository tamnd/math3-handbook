package dual

import (
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/field"
)

func r(a, b int64) *big.Rat { return big.NewRat(a, b) }

func rats(xs ...int64) []*big.Rat {
	v := make([]*big.Rat, len(xs))
	for i, x := range xs {
		v[i] = r(x, 1)
	}
	return v
}

// The skew basis b_1 = (2, 1), b_2 = (1, 1) of Q^2 has the dual basis
// phi_1 = (1, -1), phi_2 = (-1, 2), the rows of the inverse of [[2, 1], [1, 1]].
func TestDualBasisSkew(t *testing.T) {
	q := field.Q{}
	phi, err := DualBasis[*big.Rat](q, [][]*big.Rat{rats(2, 1), rats(1, 1)})
	if err != nil {
		t.Fatal(err)
	}
	want := [][]*big.Rat{rats(1, -1), rats(-1, 2)}
	for i := range want {
		for j := range want[i] {
			if phi[i][j].Cmp(want[i][j]) != 0 {
				t.Fatalf("phi = %v, want %v", phi, want)
			}
		}
	}
}

// For random bases of F_7^4 and of Q^3, phi_i(b_j) is 1 when i = j and 0 otherwise.
func TestDualBasisRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	f7, _ := field.NewFp(7)
	found := 0
	for trial := 0; trial < 200; trial++ {
		b := make([][]int64, 4)
		for i := range b {
			b[i] = make([]int64, 4)
			for j := range b[i] {
				b[i][j] = rng.Int63n(7)
			}
		}
		phi, err := DualBasis[int64](f7, b)
		if field.Rank[int64](f7, b) < 4 {
			if err == nil {
				t.Fatalf("no error for the singular %v", b)
			}
			continue
		}
		found++
		for i := range phi {
			for j := range b {
				want := int64(0)
				if i == j {
					want = 1
				}
				if got := Apply[int64](f7, phi[i], b[j]); got != want {
					t.Fatalf("phi_%d(b_%d) = %d", i, j, got)
				}
			}
		}
	}
	if found < 100 {
		t.Fatalf("only %d bases among 200 random matrices", found)
	}
	q := field.Q{}
	b := [][]*big.Rat{rats(1, 2, 0), rats(0, 1, 3), rats(1, 0, 1)}
	phi, err := DualBasis[*big.Rat](q, b)
	if err != nil {
		t.Fatal(err)
	}
	for i := range phi {
		for j := range b {
			want := r(0, 1)
			if i == j {
				want = r(1, 1)
			}
			if Apply[*big.Rat](q, phi[i], b[j]).Cmp(want) != 0 {
				t.Fatalf("phi_%d(b_%d) wrong", i, j)
			}
		}
	}
}

// The Lagrange polynomials for the nodes 0, 1, 2, 3 are 1 at their own node and 0 at the others.
func TestLagrangeBasis(t *testing.T) {
	q := field.Q{}
	nodes := rats(0, 1, 2, 3)
	l := LagrangeBasis[*big.Rat](q, nodes)
	for i := range l {
		if len(l[i]) != 4 {
			t.Fatalf("l_%d has %d coefficients", i, len(l[i]))
		}
		for k, x := range nodes {
			want := r(0, 1)
			if i == k {
				want = r(1, 1)
			}
			if Eval[*big.Rat](q, l[i], x).Cmp(want) != 0 {
				t.Fatalf("l_%d(%v) wrong", i, x)
			}
		}
	}
	// l_0 = -(x - 1)(x - 2)(x - 3)/6 = 1 - 11x/6 + x^2 - x^3/6.
	want := []*big.Rat{r(1, 1), r(-11, 6), r(1, 1), r(-1, 6)}
	for j := range want {
		if l[0][j].Cmp(want[j]) != 0 {
			t.Fatalf("l_0 = %v", l[0])
		}
	}
}

// Simpson's rule: the nodes 0, 1/2, 1 on [0, 1] give the weights 1/6, 2/3, 1/6, and the rule is exact for
// x^3 but not for x^4.
func TestSimpson(t *testing.T) {
	q := field.Q{}
	nodes := []*big.Rat{r(0, 1), r(1, 2), r(1, 1)}
	w := QuadratureWeights[*big.Rat](q, nodes, r(0, 1), r(1, 1))
	want := []*big.Rat{r(1, 6), r(2, 3), r(1, 6)}
	for i := range want {
		if w[i].Cmp(want[i]) != 0 {
			t.Fatalf("weights %v, want %v", w, want)
		}
	}
	rule := func(p []*big.Rat) *big.Rat {
		s := new(big.Rat)
		for i, x := range nodes {
			s.Add(s, new(big.Rat).Mul(w[i], Eval[*big.Rat](q, p, x)))
		}
		return s
	}
	for deg := 0; deg <= 4; deg++ {
		p := make([]*big.Rat, deg+1)
		for j := range p {
			p[j] = r(0, 1)
		}
		p[deg] = r(1, 1) // x^deg
		exact := r(1, int64(deg+1))
		got := rule(p)
		if deg <= 3 && got.Cmp(exact) != 0 {
			t.Fatalf("rule(x^%d) = %v, want %v", deg, got, exact)
		}
		if deg == 4 && got.Cmp(r(5, 24)) != 0 {
			t.Fatalf("rule(x^4) = %v, want 5/24", got)
		}
	}
}
