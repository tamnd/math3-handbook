package lie

import (
	"fmt"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A11/hopf"
)

// checkClassical compares the dimensions of the kernel of the differential at 1 of the equations of SL_n, O(q_n)
// and Sp_2m with the table of Section 2.5. For O(q_n) over F_2 with n odd the kernel is one larger than dim SO_n.
func checkClassical[E any](t *testing.T, F hopf.Field[E]) {
	p := F.Char()
	for n := 2; n <= 6; n++ {
		if got, want := SL[E](n).LieDim(F), n*n-1; got != want {
			t.Errorf("SL_%d over char %d: %d, want %d", n, p, got, want)
		}
		want := n * (n - 1) / 2
		if p == 2 && n%2 == 1 {
			want++
		}
		if got := Orthogonal[E](SplitForm(n)).LieDim(F); got != want {
			t.Errorf("O(q_%d) over char %d: %d, want %d", n, p, got, want)
		}
		r := 0
		if p == 2 && n%2 == 1 {
			r = 1
		}
		if got := Radical(F, SplitForm(n)); got != r {
			t.Errorf("radical of q_%d over char %d: %d, want %d", n, p, got, r)
		}
	}
	for m := 1; m <= 3; m++ {
		if got, want := Sp[E](m).LieDim(F), m*(2*m+1); got != want {
			t.Errorf("Sp_%d over char %d: %d, want %d", 2*m, p, got, want)
		}
	}
}

func TestClassicalQ(t *testing.T) { checkClassical[*big.Rat](t, hopf.Rat{}) }

func TestClassicalFp(t *testing.T) {
	for _, p := range []int64{2, 3, 5} {
		checkClassical[int64](t, hopf.NewFp(p))
	}
}

// The table of Section 2.5, printed with go test -v.
func TestPrintClassical(t *testing.T) {
	F := hopf.Rat{}
	for n := 2; n <= 6; n++ {
		t.Logf("n=%d  SL_n %d  SO_n %d", n, SL[*big.Rat](n).LieDim(F), Orthogonal[*big.Rat](SplitForm(n)).LieDim(F))
	}
	for m := 1; m <= 3; m++ {
		t.Logf("Sp_%d %d", 2*m, Sp[*big.Rat](m).LieDim(F))
	}
	F2 := hopf.NewFp(2)
	for n := 2; n <= 6; n++ {
		t.Logf("over F_2: O(q_%d) %d, radical %d", n, Orthogonal[int64](SplitForm(n)).LieDim(F2), Radical[int64](F2, SplitForm(n)))
	}
}

var partitionCounts = []int{1, 1, 2, 3, 5, 7}

// The orbits of GL_n on the nilpotent matrices: one for each partition, and the centralizer of J_lambda has
// dimension sum of the squares of the parts of the conjugate partition.
func TestNilpotentOrbits(t *testing.T) {
	for n := 1; n <= 5; n++ {
		orbits := NilpotentOrbits(n)
		if len(orbits) != partitionCounts[n] {
			t.Errorf("n=%d: %d orbits, want %d", n, len(orbits), partitionCounts[n])
		}
		for _, o := range orbits {
			if want := SumSquares(Conjugate(o.Lambda)); o.Centralizer != want {
				t.Errorf("n=%d, type %v: centralizer %d, want %d", n, o.Lambda, o.Centralizer, want)
			}
			t.Logf("n=%d type %v centralizer %d orbit %d ranks %v", n, o.Lambda, o.Centralizer, o.Dim, RankPowers(o.Lambda))
		}
		// The regular orbit, type (n), has dimension n^2 - n; the zero orbit has dimension 0.
		if orbits[0].Dim != n*n-n || orbits[len(orbits)-1].Dim != 0 {
			t.Errorf("n=%d: regular orbit %d, zero orbit %d", n, orbits[0].Dim, orbits[len(orbits)-1].Dim)
		}
	}
	// The centralizer dimension does not depend on the characteristic.
	for _, p := range []int64{2, 3, 5} {
		for n := 1; n <= 5; n++ {
			for _, l := range Partitions(n) {
				if got, want := CentralizerDim[int64](hopf.NewFp(p), Jordan(l)), SumSquares(Conjugate(l)); got != want {
					t.Errorf("p=%d type %v: centralizer %d, want %d", p, l, got, want)
				}
			}
		}
	}
}

// The Compute exercise: the orbits of GL_3 on the nilpotent 3 by 3 matrices.
func TestComputeGL3(t *testing.T) {
	want := map[string]int{"[3]": 6, "[2 1]": 4, "[1 1 1]": 0}
	for _, o := range NilpotentOrbits(3) {
		if w := want[fmt.Sprint(o.Lambda)]; o.Dim != w {
			t.Errorf("type %v: dimension %d, want %d", o.Lambda, o.Dim, w)
		}
	}
}

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

// Ad(diag(a, 1/a)) has the eigenvalues a^2, 1, a^(-2) on e, h, f, and Ad is a homomorphism.
func TestAdSL2(t *testing.T) {
	F := hopf.Rat{}
	for _, a := range []*big.Rat{rat(2, 1), rat(-3, 5), rat(7, 2)} {
		ai := new(big.Rat).Inv(a)
		A := AdSL2[*big.Rat](F, a, rat(0, 1), rat(0, 1), ai)
		a2 := new(big.Rat).Mul(a, a)
		ai2 := new(big.Rat).Mul(ai, ai)
		diag := []*big.Rat{a2, rat(1, 1), ai2}
		for i := 0; i < 3; i++ {
			for j := 0; j < 3; j++ {
				w := rat(0, 1)
				if i == j {
					w = diag[i]
				}
				if A[i][j].Cmp(w) != 0 {
					t.Errorf("a=%v: entry (%d,%d) is %v, want %v", a, i, j, A[i][j], w)
				}
			}
		}
	}
	// g = (2, 3; 1, 2) and h = (1, 1; 0, 1) have determinant 1; Ad(gh) = Ad(g) Ad(h).
	g := AdSL2[*big.Rat](F, rat(2, 1), rat(3, 1), rat(1, 1), rat(2, 1))
	h := AdSL2[*big.Rat](F, rat(1, 1), rat(1, 1), rat(0, 1), rat(1, 1))
	gh := AdSL2[*big.Rat](F, rat(2, 1), rat(5, 1), rat(1, 1), rat(3, 1))
	prod := MatMul[*big.Rat](F, g, h)
	for i := range gh {
		for j := range gh[i] {
			if gh[i][j].Cmp(prod[i][j]) != 0 {
				t.Errorf("Ad(gh) differs from Ad(g)Ad(h) at (%d,%d)", i, j)
			}
		}
	}
	t.Logf("Ad(h) for h = (1,1;0,1): %v", h)
}

// The commutator subgroup of B_n(F_p) is U_n(F_p) for (p, n) = (3, 2), (3, 3), (5, 2), but not over F_2.
func TestDerivedBorel(t *testing.T) {
	cases := []struct {
		p       int64
		n       int
		derived int
	}{{2, 2, 1}, {2, 3, 2}, {3, 2, 3}, {3, 3, 27}, {5, 2, 5}}
	for _, c := range cases {
		d, u := DerivedOrder(c.p, c.n)
		if d != c.derived {
			t.Errorf("B_%d(F_%d): derived group of order %d, want %d", c.n, c.p, d, c.derived)
		}
		t.Logf("B_%d(F_%d): derived group %d, U_n %d", c.n, c.p, d, u)
	}
}

// In U_3 the commutator of x = 1 + a E_12 + b E_13 + c E_23 and x' = 1 + a' E_12 + b' E_13 + c' E_23 is
// 1 + (a c' - a' c) E_13.
func TestCommutatorU3(t *testing.T) {
	F := hopf.Rat{}
	u := func(a, b, c *big.Rat) Mat[*big.Rat] {
		return Mat[*big.Rat]{{rat(1, 1), a, b}, {rat(0, 1), rat(1, 1), c}, {rat(0, 1), rat(0, 1), rat(1, 1)}}
	}
	inv := func(a, b, c *big.Rat) Mat[*big.Rat] {
		// (1 + N)^(-1) = 1 - N + N^2 with N^2 = ac E_13.
		ac := new(big.Rat).Mul(a, c)
		return u(new(big.Rat).Neg(a), new(big.Rat).Sub(ac, b), new(big.Rat).Neg(c))
	}
	vals := [][3]*big.Rat{{rat(1, 1), rat(2, 1), rat(3, 1)}, {rat(-1, 2), rat(5, 1), rat(4, 3)}, {rat(0, 1), rat(1, 7), rat(2, 1)}}
	for _, x := range vals {
		for _, y := range vals {
			c := MatMul[*big.Rat](F, MatMul[*big.Rat](F, u(x[0], x[1], x[2]), u(y[0], y[1], y[2])),
				MatMul[*big.Rat](F, inv(x[0], x[1], x[2]), inv(y[0], y[1], y[2])))
			w := new(big.Rat).Sub(new(big.Rat).Mul(x[0], y[2]), new(big.Rat).Mul(y[0], x[2]))
			want := u(rat(0, 1), w, rat(0, 1))
			for i := range c {
				for j := range c[i] {
					if c[i][j].Cmp(want[i][j]) != 0 {
						t.Errorf("commutator of %v and %v: entry (%d,%d) is %v", x, y, i, j, c[i][j])
					}
				}
			}
		}
	}
}
