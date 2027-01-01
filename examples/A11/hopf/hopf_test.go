package hopf

import (
	"fmt"
	"math/big"
	"testing"
)

var primes = []int64{2, 3, 5}

func ipow(b, e int) int {
	r := 1
	for ; e > 0; e-- {
		r *= b
	}
	return r
}

// examples returns the group schemes of Section 1.2 over F, with the expected dimensions of Lie(G) and of O(G).
type example[E any] struct {
	H          *Hopf[E]
	lie, krull int
}

func examples[E any](F Field[E]) []example[E] {
	p := int(F.Char())
	ex := []example[E]{
		{Ga(F), 1, 1},
		{Gm(F), 1, 1},
		{GL(F, 1), 1, 1},
		{GL(F, 2), 4, 4},
		{SL(F, 2), 3, 3},
		{SL(F, 3), 8, 8},
		{Sp(F, 1), 3, 3},
		{Sp(F, 2), 10, 10},
	}
	for _, n := range []int{2, 3, 4, 6} {
		lie := 0
		if p > 0 && n%p == 0 {
			lie = 1
		}
		ex = append(ex, example[E]{Mu(F, n), lie, 0})
	}
	if p != 2 {
		id2 := [][]int64{{1, 0}, {0, 1}}
		id3 := [][]int64{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}
		hyp := [][]int64{{0, 1}, {1, 0}}
		ex = append(ex,
			example[E]{Orthogonal(F, id2, id2, 1, false), 1, 1},
			example[E]{Orthogonal(F, id2, id2, 1, true), 1, 1},
			example[E]{Orthogonal(F, hyp, hyp, 1, true), 1, 1},
			example[E]{Orthogonal(F, id3, id3, 1, false), 3, 3},
			example[E]{Orthogonal(F, id3, id3, 1, true), 3, 3},
		)
	}
	if p > 0 {
		ex = append(ex, example[E]{AlphaP(F), 1, 0}, example[E]{ConstantZp(F), 0, 0})
	}
	return ex
}

func checkExamples[E any](t *testing.T, F Field[E]) {
	for _, x := range examples(F) {
		name := fmt.Sprintf("%s over char %d", x.H.Name, F.Char())
		if err := x.H.Check(); err != nil {
			t.Errorf("%s: %v", name, err)
		}
		if got := x.H.LieDim(); got != x.lie {
			t.Errorf("%s: dim Lie = %d, want %d", name, got, x.lie)
		}
		if got := x.H.KrullDim(); got != x.krull {
			t.Errorf("%s: Krull dimension %d, want %d", name, got, x.krull)
		}
	}
}

func TestExamplesFp(t *testing.T) {
	for _, p := range primes {
		checkExamples[int64](t, NewFp(p))
	}
}

func TestExamplesQ(t *testing.T) {
	checkExamples[*big.Rat](t, Rat{})
}

// The orthogonal group by g^T g = 1 is not smooth over F_2: its Lie algebra is too large.
func TestOrthogonalCharTwo(t *testing.T) {
	F := NewFp(2)
	id2 := [][]int64{{1, 0}, {0, 1}}
	H := formGroup[int64](F, "O_2", id2, id2, false, false)
	if err := H.Check(); err != nil {
		t.Fatal(err)
	}
	if H.LieDim() != 3 || H.KrullDim() != 1 {
		t.Errorf("O_2 over F_2: dim Lie = %d, Krull dimension %d", H.LieDim(), H.KrullDim())
	}
}

func TestSL2Antipode(t *testing.T) {
	F := NewFp(5)
	H := SL[int64](F, 2)
	R := H.R
	// a = x_0, b = x_1, c = x_2, d = x_3: S(a) = d, S(b) = -b, S(c) = -c, S(d) = a.
	want := []Poly[int64]{R.Var(3), R.Neg(R.Var(1)), R.Neg(R.Var(2)), R.Var(0)}
	for i := range want {
		if len(R.Sub(H.Antipode[i], want[i])) != 0 {
			t.Errorf("S(x_%d) is wrong", i)
		}
	}
}

func TestPointCounts(t *testing.T) {
	for _, p := range primes {
		F := NewFp(p)
		q := int(p)
		if n := len(Points(GL[int64](F, 2))); n != (q*q-1)*(q*q-q) {
			t.Errorf("|GL_2(F_%d)| = %d", p, n)
		}
		if n := len(Points(SL[int64](F, 2))); n != q*(q*q-1) {
			t.Errorf("|SL_2(F_%d)| = %d", p, n)
		}
		if n := len(Points(Mu[int64](F, q))); n != 1 {
			t.Errorf("|mu_p(F_%d)| = %d", p, n)
		}
	}
}

func TestFrobeniusKernels(t *testing.T) {
	type cas struct {
		p    int64
		n, r int
	}
	cases := []cas{{2, 1, 1}, {3, 1, 1}, {5, 1, 1}, {2, 1, 2}, {3, 1, 2}, {2, 1, 3},
		{2, 2, 1}, {3, 2, 1}, {5, 2, 1}, {2, 2, 2}}
	for _, c := range cases {
		F := NewFp(c.p)
		G := GL[int64](F, c.n)
		K := G.FrobeniusKernel(c.r)
		dim, ok := K.Dim(1 << 20)
		want := ipow(int(c.p), c.r*c.n*c.n)
		if !ok || dim != want {
			t.Errorf("GL_%d over F_%d, r = %d: dim %d, want p^(r n^2) = %d", c.n, c.p, c.r, dim, want)
		}
		if K.LieDim() != G.LieDim() || K.KrullDim() != 0 {
			t.Errorf("GL_%d over F_%d, r = %d: dim Lie %d, Krull %d", c.n, c.p, c.r, K.LieDim(), K.KrullDim())
		}
		if c.n*c.n+1 <= 5 && c.p <= 3 {
			if pts := Points(K); len(pts) != 1 {
				t.Errorf("GL_%d over F_%d, r = %d: %d points", c.n, c.p, c.r, len(pts))
			}
		}
	}
	for _, p := range primes {
		F := NewFp(p)
		G := SL[int64](F, 2)
		K := G.FrobeniusKernel(1)
		if err := K.Check(); err != nil {
			t.Error(err)
		}
		dim, _ := K.Dim(1 << 20)
		if dim != ipow(int(p), 3) || K.LieDim() != 3 || len(Points(K)) != 1 {
			t.Errorf("SL_2 over F_%d: kernel of F has dim %d, Lie %d", p, dim, K.LieDim())
		}
	}
	if err := GL[int64](NewFp(3), 2).FrobeniusKernel(1).Check(); err != nil {
		t.Error(err)
	}
}

// The Compute exercise: the first Frobenius kernel of SL_2 over F_3 has an algebra of dimension 27.
func TestSL2KernelF3(t *testing.T) {
	K := SL[int64](NewFp(3), 2).FrobeniusKernel(1)
	dim, ok := K.Dim(1000)
	if !ok || dim != 27 {
		t.Fatalf("dim %d", dim)
	}
	// With y = x - 1 the relations are y_ij^3 = 0 and the determinant; the basis has 27 monomials of degree at most 6.
	basis, _ := K.R.StandardMonomials(K.GB, 1000)
	top := 0
	for _, e := range basis {
		top = max(top, e[0]+e[1]+e[2]+e[3])
	}
	if top > 6 {
		t.Errorf("a basis monomial has degree %d", top)
	}
}

// The group scheme x^p = y^p = 0 in G_a^2.
func TestAlphaPSquared(t *testing.T) {
	for _, p := range primes {
		F := NewFp(p)
		R, R2 := Ring[int64]{F, 2}, Ring[int64]{F, 4}
		delta := []Poly[int64]{R2.Add(R2.Var(0), R2.Var(2)), R2.Add(R2.Var(1), R2.Var(3))}
		G := New("G_a^2", R, nil, delta, []int64{0, 0}, []Poly[int64]{R.Neg(R.Var(0)), R.Neg(R.Var(1))})
		K := G.FrobeniusKernel(1)
		dim, _ := K.Dim(100)
		if err := K.Check(); err != nil || dim != int(p*p) || K.LieDim() != 2 || len(Points(K)) != 1 {
			t.Errorf("p = %d: dim %d, Lie %d, error %v", p, dim, K.LieDim(), err)
		}
	}
}

func TestOrderP(t *testing.T) {
	for _, p := range primes {
		F := NewFp(p)
		q := int(p)
		type want struct {
			H                     *Hopf[int64]
			reduced               bool
			gl, prim, points, lie int
		}
		for _, w := range []want{
			{Mu[int64](F, q), false, q, 0, 1, 1},
			{AlphaP[int64](F), false, 1, 1, 1, 1},
			{ConstantZp[int64](F), true, 1, 1, q, 0},
		} {
			T, err := w.H.Table(100)
			if err != nil {
				t.Fatal(err)
			}
			if err := T.Check(); err != nil {
				t.Errorf("%s over F_%d: %v", w.H.Name, p, err)
			}
			D := T.Dual()
			if err := D.Check(); err != nil {
				t.Errorf("dual of %s over F_%d: %v", w.H.Name, p, err)
			}
			got := want{w.H, Reduced(T), len(GroupLikes(T)), T.PrimitiveDim(), len(GroupLikes(D)), D.PrimitiveDim()}
			if T.Dim != q || got != w {
				t.Errorf("%s over F_%d: dim %d, reduced %v, grouplikes %d, primitives %d, points %d, Lie %d",
					w.H.Name, p, T.Dim, got.reduced, got.gl, got.prim, got.points, got.lie)
			}
			if w.H.LieDim() != w.lie || len(Points(w.H)) != w.points {
				t.Errorf("%s over F_%d: Lie or points disagree with the dual", w.H.Name, p)
			}
		}
	}
}

func TestCartierDuality(t *testing.T) {
	for _, p := range primes {
		F := NewFp(p)
		q := int(p)
		mu, alpha, zp := Mu[int64](F, q), AlphaP[int64](F), ConstantZp[int64](F)
		Tmu, _ := mu.Table(100)
		Ta, _ := alpha.Table(100)
		Tz, _ := zp.Table(100)
		// In O(Z/p)* the evaluation at 1 sends every x^k to 1. It generates a copy of O(mu_p).
		ev1 := make([]int64, q)
		for k := range ev1 {
			ev1[k] = 1
		}
		if err := IsoFromGenerator(mu, Tz.Dual(), ev1); err != nil {
			t.Errorf("(Z/p)^D and mu_p, p = %d: %v", p, err)
		}
		// In O(alpha_p)* the functional y with y(x) = 1 and y(x^k) = 0 for k != 1 generates a copy of O(alpha_p).
		y := make([]int64, q)
		y[1] = 1
		if err := IsoFromGenerator(alpha, Ta.Dual(), y); err != nil {
			t.Errorf("alpha_p^D and alpha_p, p = %d: %v", p, err)
		}
		// In O(mu_p)* the functional z with z(x^k) = k generates a copy of O(Z/p).
		z := make([]int64, q)
		for k := range z {
			z[k] = int64(k)
		}
		if err := IsoFromGenerator(zp, Tmu.Dual(), z); err != nil {
			t.Errorf("mu_p^D and Z/p, p = %d: %v", p, err)
		}
		// The two maps that do not exist: mu_p is not alpha_p^D, and alpha_p is not (Z/p)^D.
		if IsoFromGenerator(mu, Ta.Dual(), y) == nil || IsoFromGenerator(alpha, Tz.Dual(), ev1) == nil {
			t.Errorf("p = %d: a false isomorphism passed", p)
		}
		// The double dual is the algebra itself, entry by entry.
		for _, T := range []*Table[int64]{Tmu, Ta, Tz} {
			DD := T.Dual().Dual()
			for i := 0; i < T.Dim; i++ {
				for j := 0; j < T.Dim; j++ {
					if !equal[int64](F, DD.Mul[i][j], T.Mul[i][j]) {
						t.Errorf("p = %d: double dual differs", p)
					}
				}
			}
		}
	}
}

func TestConstantS3(t *testing.T) {
	// S_3 as permutations of {0, 1, 2}, numbered by the list below.
	perms := [][3]int{{0, 1, 2}, {1, 0, 2}, {0, 2, 1}, {2, 1, 0}, {1, 2, 0}, {2, 0, 1}}
	idx := map[[3]int]int{}
	for i, s := range perms {
		idx[s] = i
	}
	mul := make([][]int, 6)
	for a, s := range perms {
		for _, u := range perms {
			var c [3]int
			for i := range c {
				c[i] = s[u[i]]
			}
			mul[a] = append(mul[a], idx[c])
		}
	}
	for _, p := range primes {
		T := ConstantGroup[int64](NewFp(p), mul)
		if err := T.Check(); err != nil {
			t.Fatal(err)
		}
		D := T.Dual()
		if !Reduced(T) || len(GroupLikes(D)) != 6 || D.PrimitiveDim() != 0 {
			t.Errorf("S_3 over F_%d: wrong invariants", p)
		}
	}
	T := ConstantGroup[*big.Rat](Rat{}, mul)
	if err := T.Check(); err != nil {
		t.Fatal(err)
	}
}

// Wrong data must fail the check.
func TestCheckFails(t *testing.T) {
	F := NewFp(5)
	R, R2 := Ring[int64]{F, 1}, Ring[int64]{F, 2}
	bad := []*Hopf[int64]{
		New("S = id on G_a", R, nil, []Poly[int64]{R2.Add(R2.Var(0), R2.Var(1))}, []int64{0}, []Poly[int64]{R.Var(0)}),
		New("ε = 1 on G_a", R, nil, []Poly[int64]{R2.Add(R2.Var(0), R2.Var(1))}, []int64{1}, []Poly[int64]{R.Neg(R.Var(0))}),
		New("x^2 = 1 with x primitive", R, []Poly[int64]{R.Sub(R.Pow(R.Var(0), 2), R.Int(1))},
			[]Poly[int64]{R2.Add(R2.Var(0), R2.Var(1))}, []int64{1}, []Poly[int64]{R.Var(0)}),
		New("Δx = x ⊗ x + x ⊗ 1", R, nil, []Poly[int64]{R2.Add(R2.Mul(R2.Var(0), R2.Var(1)), R2.Var(0))},
			[]int64{0}, []Poly[int64]{R.Neg(R.Var(0))}),
	}
	for _, H := range bad {
		if H.Check() == nil {
			t.Errorf("%s passed the check", H.Name)
		}
	}
	G := GL[int64](F, 2)
	G.Antipode[1], G.Antipode[2] = G.Antipode[2], G.Antipode[1]
	if G.Check() == nil {
		t.Errorf("GL_2 with a transposed antipode passed the check")
	}
}
