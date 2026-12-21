package algebras

import (
	"math/big"
	"reflect"
	"sort"
	"testing"
)

// The numbers printed in "How to use this book", "The algebras of this book", "Answers to the test" and
// "Where to go next".

func r(n int64) *big.Rat { return big.NewRat(n, 1) }

func ints(m Matrix) [][]int64 {
	out := make([][]int64, len(m))
	for i := range m {
		out[i] = make([]int64, len(m[i]))
		for j := range m[i] {
			if !m[i][j].IsInt() {
				panic("not an integer")
			}
			out[i][j] = m[i][j].Num().Int64()
		}
	}
	return out
}

func TestAffine2(t *testing.T) {
	l := Affine2()
	x, y := l.Basis[0], l.Basis[1]
	if !Equal(Bracket(x, y), y) {
		t.Errorf("[x, y] = %v, want y", Bracket(x, y))
	}
	if got := ints(l.Ad(x)); !reflect.DeepEqual(got, [][]int64{{0, 0}, {0, 1}}) {
		t.Errorf("ad x = %v, want diag(0, 1)", got)
	}
	if got := ints(l.Killing()); !reflect.DeepEqual(got, [][]int64{{1, 0}, {0, 0}}) {
		t.Errorf("Killing form = %v", got)
	}
	if l.CenterDim() != 0 || l.DerivedDim() != 1 {
		t.Errorf("center %d, derived %d, want 0 and 1", l.CenterDim(), l.DerivedDim())
	}
	if _, ok := (Algebra{[]Matrix{y}}).Coords(Bracket(x, y)); !ok {
		t.Errorf("the derived algebra is not the line of y")
	}
	if Det(l.Killing()).Sign() != 0 {
		t.Errorf("the Killing form is not degenerate")
	}
	// solvable and not nilpotent: [L, [L, L]] is again the line of y
	if !Equal(Bracket(x, Bracket(x, y)), y) {
		t.Errorf("[x, [x, y]] is not y")
	}
}

func TestB2(t *testing.T) {
	l := B2()
	e11, e22, e12 := l.Basis[0], l.Basis[1], l.Basis[2]
	if !Equal(Bracket(e11, e12), e12) || !Equal(Bracket(e22, e12), Add(Zero(2, 2), e12, -1)) || !IsZero(Bracket(e11, e22)) {
		t.Errorf("the brackets of b_2 are wrong")
	}
	if l.CenterDim() != 1 || l.DerivedDim() != 1 {
		t.Errorf("center %d, derived %d, want 1 and 1", l.CenterDim(), l.DerivedDim())
	}
	if !IsZero(Bracket(Identity(2), e12)) || !IsZero(Bracket(Identity(2), e11)) {
		t.Errorf("the identity is not central")
	}
	if got := ints(l.Killing()); !reflect.DeepEqual(got, [][]int64{{1, -1, 0}, {-1, 1, 0}, {0, 0, 0}}) {
		t.Errorf("Killing form = %v", got)
	}
	// kappa(x, y) = (x11 - x22)(y11 - y22) on the basis
	for i, a := range l.Basis {
		for j, b := range l.Basis {
			want := new(big.Rat).Mul(new(big.Rat).Sub(a[0][0], a[1][1]), new(big.Rat).Sub(b[0][0], b[1][1]))
			if l.Killing()[i][j].Cmp(want) != 0 {
				t.Errorf("kappa(b_%d, b_%d) = %v, want %v", i, j, l.Killing()[i][j], want)
			}
		}
	}
	if !l.IsIdeal([]Matrix{e11, e12}) {
		t.Errorf("the span of E_11 and E_12 is not an ideal")
	}
	if _, ok := (Algebra{[]Matrix{e11, e12}}).Coords(Identity(2)); ok {
		t.Errorf("the identity lies in the span of E_11 and E_12")
	}
	if l.DerivationDim() != 4 || l.InnerDerivationDim() != 2 {
		t.Errorf("derivations %d, inner %d", l.DerivationDim(), l.InnerDerivationDim())
	}
}

func TestHeisenberg(t *testing.T) {
	l := Heisenberg()
	x, y, z := l.Basis[0], l.Basis[1], l.Basis[2]
	if !Equal(Bracket(x, y), z) || !IsZero(Bracket(x, z)) || !IsZero(Bracket(y, z)) {
		t.Errorf("the brackets of n_3 are wrong")
	}
	if l.CenterDim() != 1 || l.DerivedDim() != 1 {
		t.Errorf("center %d, derived %d", l.CenterDim(), l.DerivedDim())
	}
	if !IsZero(l.Killing()) {
		t.Errorf("the Killing form is not 0")
	}
	if l.DerivationDim() != 6 || l.InnerDerivationDim() != 2 {
		t.Errorf("derivations %d, inner %d, want 6 and 2", l.DerivationDim(), l.InnerDerivationDim())
	}
}

func TestSO3(t *testing.T) {
	l := SO3()
	for i := 0; i < 3; i++ {
		a, b, c := l.Basis[i], l.Basis[(i+1)%3], l.Basis[(i+2)%3]
		if !Equal(Bracket(a, b), c) {
			t.Errorf("[L_%d, L_%d] is not L_%d", i+1, (i+1)%3+1, (i+2)%3+1)
		}
		if !Equal(Add(Transpose(a), a, 1), Zero(3, 3)) {
			t.Errorf("L_%d is not skew-symmetric", i+1)
		}
	}
	if l.CenterDim() != 0 || l.DerivedDim() != 3 {
		t.Errorf("center %d, derived %d", l.CenterDim(), l.DerivedDim())
	}
	if got := ints(l.Killing()); !reflect.DeepEqual(got, [][]int64{{-2, 0, 0}, {0, -2, 0}, {0, 0, -2}}) {
		t.Errorf("Killing form = %v, want -2 I", got)
	}
	if Det(l.Killing()).Cmp(r(-8)) != 0 {
		t.Errorf("det = %v, want -8", Det(l.Killing()))
	}
	if l.DerivationDim() != 3 {
		t.Errorf("derivations %d", l.DerivationDim())
	}
}

func TestSL2(t *testing.T) {
	l := SL2()
	e, h, f := l.Basis[0], l.Basis[1], l.Basis[2]
	if !Equal(Bracket(h, e), Add(e, e, 1)) || !Equal(Bracket(h, f), Add(Zero(2, 2), f, -2)) || !Equal(Bracket(e, f), h) {
		t.Errorf("the brackets of sl_2 are wrong")
	}
	if l.CenterDim() != 0 || l.DerivedDim() != 3 {
		t.Errorf("center %d, derived %d", l.CenterDim(), l.DerivedDim())
	}
	k := l.Killing()
	if got := ints(k); !reflect.DeepEqual(got, [][]int64{{0, 0, 4}, {0, 8, 0}, {4, 0, 0}}) {
		t.Errorf("Killing form = %v", got)
	}
	if Det(k).Cmp(r(-128)) != 0 {
		t.Errorf("det = %v, want -128", Det(k))
	}
	if c, ok := l.KillingOverTrace(); !ok || c.Cmp(r(4)) != 0 {
		t.Errorf("kappa / tr = %v", c)
	}
	if l.DerivationDim() != 3 {
		t.Errorf("derivations %d", l.DerivationDim())
	}
	// e is the matrix of question 2, and ad e is nilpotent
	if !IsZero(Mul(e, e)) {
		t.Errorf("e^2 is not 0")
	}
	ad := l.Ad(e)
	if !IsZero(Mul(Mul(ad, ad), ad)) {
		t.Errorf("ad e is not nilpotent")
	}
}

// The module V(m): sl_2 on the polynomials of degree m, with e = x d/dy, h = x d/dx - y d/dy, f = y d/dx.
func TestModulesV(t *testing.T) {
	for m := 0; m <= 6; m++ {
		// basis x^(m-i) y^i, i = 0..m
		n := m + 1
		e, h, f := Zero(n, n), Zero(n, n), Zero(n, n)
		for i := 0; i <= m; i++ {
			h[i][i].SetInt64(int64(m - 2*i))
			if i > 0 {
				e[i-1][i].SetInt64(int64(i)) // x d/dy sends x^(m-i) y^i to i x^(m-i+1) y^(i-1)
			}
			if i < m {
				f[i+1][i].SetInt64(int64(m - i)) // y d/dx
			}
		}
		if !Equal(Bracket(h, e), Add(e, e, 1)) || !Equal(Bracket(h, f), Add(Zero(n, n), f, -2)) || !Equal(Bracket(e, f), h) {
			t.Errorf("V(%d) is not a module", m)
		}
		for i := 0; i <= m; i++ {
			if h[i][i].Cmp(r(int64(m-2*i))) != 0 {
				t.Errorf("V(%d): eigenvalue %v", m, h[i][i])
			}
		}
	}
}

func TestGLandSL(t *testing.T) {
	for n := 2; n <= 3; n++ {
		l := GL(n)
		if l.Dim() != n*n || l.CenterDim() != 1 || l.DerivedDim() != n*n-1 {
			t.Errorf("gl_%d: dim %d, center %d, derived %d", n, l.Dim(), l.CenterDim(), l.DerivedDim())
		}
		if !IsZero(Bracket(Identity(n), Unit(n, 1, 2))) {
			t.Errorf("gl_%d: the identity is not central", n)
		}
		k := l.Killing()
		for i, a := range l.Basis {
			for j, b := range l.Basis {
				want := new(big.Rat).Sub(new(big.Rat).Mul(r(int64(2*n)), Trace(Mul(a, b))), new(big.Rat).Mul(r(2), new(big.Rat).Mul(Trace(a), Trace(b))))
				if k[i][j].Cmp(want) != 0 {
					t.Errorf("gl_%d: kappa = %v, want %v", n, k[i][j], want)
				}
			}
		}
		// kappa(I, y) = 0
		for _, b := range l.Basis {
			ad := l.Ad(Identity(n))
			if Trace(Mul(ad, l.Ad(b))).Sign() != 0 {
				t.Errorf("gl_%d: kappa(I, y) is not 0", n)
			}
		}
		// the derived algebra is sl_n: every bracket has trace 0
		for _, a := range l.Basis {
			for _, b := range l.Basis {
				if Trace(Bracket(a, b)).Sign() != 0 {
					t.Errorf("gl_%d: a bracket has trace not 0", n)
				}
			}
		}
	}
	for n := 2; n <= 4; n++ {
		l := SL(n)
		c, ok := l.KillingOverTrace()
		if l.Dim() != n*n-1 || !ok || c.Cmp(r(int64(2*n))) != 0 {
			t.Errorf("sl_%d: dim %d, kappa / tr %v", n, l.Dim(), c)
		}
	}
}

func TestSL3(t *testing.T) {
	l := SL(3)
	if l.Dim() != 8 || l.CenterDim() != 0 || l.DerivedDim() != 8 {
		t.Errorf("sl_3: dim %d, center %d, derived %d", l.Dim(), l.CenterDim(), l.DerivedDim())
	}
	if c, ok := l.KillingOverTrace(); !ok || c.Cmp(r(6)) != 0 {
		t.Errorf("sl_3: kappa / tr = %v", c)
	}
	d := Det(l.Killing())
	if d.Cmp(r(-5038848)) != 0 {
		t.Errorf("sl_3: det = %v, want -5038848", d)
	}
	p := int64(1)
	for i := 0; i < 8; i++ {
		p *= 6
	}
	if -3*p != -5038848 {
		t.Errorf("-3 * 6^8 = %d", -3*p)
	}
	if l.DerivationDim() != 8 || l.InnerDerivationDim() != 8 {
		t.Errorf("sl_3: derivations %d, inner %d", l.DerivationDim(), l.InnerDerivationDim())
	}
	roots, rank, dims := l.Roots()
	if rank != 2 || len(roots) != 6 {
		t.Errorf("sl_3: rank %d, %d roots", rank, len(roots))
	}
	for _, k := range dims {
		if k != 1 {
			t.Errorf("sl_3: a root space of dimension %d", k)
		}
	}
}

func TestClassical(t *testing.T) {
	for n := 3; n <= 6; n++ {
		l := SO(n)
		c, ok := l.KillingOverTrace()
		if l.Dim() != n*(n-1)/2 || l.CenterDim() != 0 || !ok || c.Cmp(r(int64(n-2))) != 0 {
			t.Errorf("so_%d: dim %d, center %d, kappa / tr %v", n, l.Dim(), l.CenterDim(), c)
		}
	}
	for n := 1; n <= 3; n++ {
		l := SP(n)
		c, ok := l.KillingOverTrace()
		if l.Dim() != n*(2*n+1) || l.CenterDim() != 0 || !ok || c.Cmp(r(int64(2*n+2))) != 0 {
			t.Errorf("sp_%d: dim %d, center %d, kappa / tr %v", 2*n, l.Dim(), l.CenterDim(), c)
		}
	}
}

// rootSet writes the roots as sorted integer pairs.
func rootSet(roots [][]*big.Rat) [][2]int64 {
	var out [][2]int64
	for _, v := range roots {
		out = append(out, [2]int64{v[0].Num().Int64(), v[1].Num().Int64()})
	}
	sort.Slice(out, func(a, b int) bool {
		if out[a][0] != out[b][0] {
			return out[a][0] < out[b][0]
		}
		return out[a][1] < out[b][1]
	})
	return out
}

func TestSO4SO5SP4(t *testing.T) {
	so4 := SO(4)
	roots, rank, _ := so4.Roots()
	if so4.Dim() != 6 || so4.CenterDim() != 0 || so4.DerivedDim() != 6 || rank != 2 {
		t.Errorf("so_4: dim %d, center %d, derived %d, rank %d", so4.Dim(), so4.CenterDim(), so4.DerivedDim(), rank)
	}
	if c, ok := so4.KillingOverTrace(); !ok || c.Cmp(r(2)) != 0 {
		t.Errorf("so_4: kappa / tr = %v", c)
	}
	if got := rootSet(roots); !reflect.DeepEqual(got, [][2]int64{{-1, -1}, {-1, 1}, {1, -1}, {1, 1}}) {
		t.Errorf("so_4 roots: %v", got)
	}
	// two orthogonal pairs: eps_1 - eps_2 and eps_1 + eps_2 have dot product 0
	if (1*1 + (-1)*1) != 0 {
		t.Errorf("the pairs are not orthogonal")
	}
	sp4 := SP(2)
	roots, rank, _ = sp4.Roots()
	if sp4.Dim() != 10 || rank != 2 || len(roots) != 8 || sp4.CenterDim() != 0 || sp4.DerivedDim() != 10 {
		t.Errorf("sp_4: dim %d, rank %d, %d roots", sp4.Dim(), rank, len(roots))
	}
	if c, ok := sp4.KillingOverTrace(); !ok || c.Cmp(r(6)) != 0 {
		t.Errorf("sp_4: kappa / tr = %v", c)
	}
	if got := rootSet(roots); !reflect.DeepEqual(got, [][2]int64{{-2, 0}, {-1, -1}, {-1, 1}, {0, -2}, {0, 2}, {1, -1}, {1, 1}, {2, 0}}) {
		t.Errorf("sp_4 roots: %v", got)
	}
	so5 := SO(5)
	roots, rank, _ = so5.Roots()
	if so5.Dim() != 10 || rank != 2 || len(roots) != 8 || so5.CenterDim() != 0 || so5.DerivedDim() != 10 {
		t.Errorf("so_5: dim %d, rank %d, %d roots", so5.Dim(), rank, len(roots))
	}
	if c, ok := so5.KillingOverTrace(); !ok || c.Cmp(r(3)) != 0 {
		t.Errorf("so_5: kappa / tr = %v", c)
	}
	if got := rootSet(roots); !reflect.DeepEqual(got, [][2]int64{{-1, -1}, {-1, 0}, {-1, 1}, {0, -1}, {0, 1}, {1, -1}, {1, 0}, {1, 1}}) {
		t.Errorf("so_5 roots: %v", got)
	}
	// A turn by 45 degrees and a scale carry the roots of so_5 to those of sp_4: (a, b) -> (a + b, a - b).
	var turned [][]*big.Rat
	for _, v := range roots {
		turned = append(turned, []*big.Rat{new(big.Rat).Add(v[0], v[1]), new(big.Rat).Sub(v[0], v[1])})
	}
	sp4roots, _, _ := sp4.Roots()
	if !reflect.DeepEqual(rootSet(turned), rootSet(sp4roots)) {
		t.Errorf("the turned roots of so_5 are %v", rootSet(turned))
	}
}

func TestRank2(t *testing.T) {
	cases := []struct {
		name    string
		c       Cartan
		det     int64
		roots   int
		pos     [][]int
		highest []int
		weyl    int64
		lengths []int64
	}{
		{"A2", CartanA2, 3, 6, [][]int{{0, 1}, {1, 0}, {1, 1}}, []int{1, 1}, 6, []int64{1, 1}},
		{"B2", CartanB2, 2, 8, [][]int{{0, 1}, {1, 0}, {1, 1}, {1, 2}}, []int{1, 2}, 8, []int64{2, 1}},
		{"G2", CartanG2, 1, 12, [][]int{{0, 1}, {1, 0}, {1, 1}, {2, 1}, {3, 1}, {3, 2}}, []int{3, 2}, 12, []int64{1, 3}},
		{"A1xA1", CartanA1A1, 4, 4, [][]int{{0, 1}, {1, 0}}, []int{1, 0}, 4, nil},
	}
	for _, c := range cases {
		if c.c.Det().Cmp(r(c.det)) != 0 {
			t.Errorf("%s: det %v", c.name, c.c.Det())
		}
		if len(c.c.Roots()) != c.roots {
			t.Errorf("%s: %d roots", c.name, len(c.c.Roots()))
		}
		if got := c.c.PositiveRoots(); !reflect.DeepEqual(got, c.pos) {
			t.Errorf("%s: positive roots %v", c.name, got)
		}
		if c.name != "A1xA1" && !reflect.DeepEqual(c.c.HighestRoot(), c.highest) {
			t.Errorf("%s: highest root %v", c.name, c.c.HighestRoot())
		}
		if c.c.WeylOrder().Int64() != c.weyl || int64(len(c.c.WeylGroup())) != c.weyl {
			t.Errorf("%s: Weyl group %v and %d", c.name, c.c.WeylOrder(), len(c.c.WeylGroup()))
		}
		if c.lengths != nil {
			for i, d := range c.c.SquaredLengths() {
				if d.Cmp(r(c.lengths[i])) != 0 {
					t.Errorf("%s: (alpha_%d, alpha_%d) = %v", c.name, i+1, i+1, d)
				}
			}
		}
		if c.c.Det().Sign() == 0 {
			t.Errorf("%s: singular", c.name)
		}
	}
	// The Weyl groups of rank 2 are dihedral: s_1 s_2 has order |W| / 2.
	for _, c := range cases[:3] {
		w := c.c.WeylGroup()
		g1, g2 := w[1], w[2] // the generators come first after the identity
		p := mulInt(g1, g2)
		k := 1
		q := p
		for !isIdentity(q) {
			q = mulInt(p, q)
			k++
		}
		if int64(2*k) != c.weyl {
			t.Errorf("%s: s_1 s_2 has order %d", c.name, k)
		}
	}
	// G_2: dimension 2 + 12 = 14
	if 2+len(CartanG2.Roots()) != 14 {
		t.Errorf("dim G_2 is not 14")
	}
}

func isIdentity(m [][]int) bool {
	for i := range m {
		for j := range m[i] {
			if (i == j && m[i][j] != 1) || (i != j && m[i][j] != 0) {
				return false
			}
		}
	}
	return true
}

func TestExceptional(t *testing.T) {
	cases := []struct {
		name  string
		c     Cartan
		roots int
		dim   int
		weyl  int64
	}{
		{"F4", CartanF4, 48, 52, 1152},
		{"E6", CartanE6, 72, 78, 51840},
		{"E7", CartanE7, 126, 133, 2903040},
		{"E8", CartanE8, 240, 248, 696729600},
	}
	for _, c := range cases {
		n := len(c.c.Roots())
		if n != c.roots || len(c.c)+n != c.dim {
			t.Errorf("%s: %d roots, dimension %d", c.name, n, len(c.c)+n)
		}
		if c.c.WeylOrder().Int64() != c.weyl {
			t.Errorf("%s: Weyl group of order %v", c.name, c.c.WeylOrder())
		}
	}
	if CartanE8.Det().Cmp(r(1)) != 0 {
		t.Errorf("det E_8 = %v", CartanE8.Det())
	}
	if got := CartanE8.HighestRoot(); !reflect.DeepEqual(got, []int{2, 3, 4, 6, 5, 4, 3, 2}) {
		t.Errorf("highest root of E_8: %v", got)
	}
}

func TestSL3Module22(t *testing.T) {
	lambda := []int{2, 2}
	if d := CartanA2.WeylDimension(lambda); d.Cmp(r(27)) != 0 {
		t.Errorf("dim L(2, 2) = %v, want 27", d)
	}
	// lambda = 2 omega_1 + 2 omega_2 = 2 alpha_1 + 2 alpha_2, so weight 0 is lambda - 2 alpha_1 - 2 alpha_2.
	if m := CartanA2.Multiplicity(lambda, []int{2, 2}); m != 3 {
		t.Errorf("multiplicity of weight 0 = %d, want 3", m)
	}
	if m := CartanA2.Multiplicity(lambda, []int{0, 0}); m != 1 {
		t.Errorf("multiplicity of the highest weight = %d", m)
	}
	total := 0
	for a := 0; a <= 4; a++ {
		for b := 0; b <= 4; b++ {
			total += CartanA2.Multiplicity(lambda, []int{a, b})
		}
	}
	if total != 27 {
		t.Errorf("the weight multiplicities add up to %d", total)
	}
	// the dimension formula against Kostant on other weights
	for a := 0; a <= 2; a++ {
		for b := 0; b <= 2; b++ {
			lam := []int{a, b}
			sum := 0
			for x := 0; x <= 2*(a+b); x++ {
				for y := 0; y <= 2*(a+b); y++ {
					sum += CartanA2.Multiplicity(lam, []int{x, y})
				}
			}
			if CartanA2.WeylDimension(lam).Cmp(r(int64(sum))) != 0 {
				t.Errorf("L(%d, %d): Weyl %v, Kostant %d", a, b, CartanA2.WeylDimension(lam), sum)
			}
		}
	}
}

// Where to go next: the smallest affine Cartan matrix is singular, the hydrogen level n has dimension n^2, and the
// quiver with one arrow has the positive roots of A_2 as dimension vectors.
func TestWhereNext(t *testing.T) {
	if CartanAffineA1.Det().Sign() != 0 {
		t.Errorf("the affine Cartan matrix has det %v", CartanAffineA1.Det())
	}
	// By the Clebsch-Gordan formula, V(n-1) x V(n-1) is the sum of V(2k) for k = 0, ..., n-1.
	for n := 1; n <= 6; n++ {
		sum := 0
		for k := 0; k < n; k++ {
			sum += 2*k + 1
		}
		if sum != n*n {
			t.Errorf("dim V(%d) x V(%d) = %d, want %d", n-1, n-1, sum, n*n)
		}
	}
	if got := CartanA2.PositiveRoots(); !reflect.DeepEqual(got, [][]int{{0, 1}, {1, 0}, {1, 1}}) {
		t.Errorf("positive roots of A_2: %v", got)
	}
}

func TestAnswers(t *testing.T) {
	// 1. 2I + N with N^2 = 0 and N commuting with 2I
	a := FromInts([][]int64{{2, 1}, {0, 2}})
	s := Add(Identity(2), Identity(2), 1)
	n := Add(a, s, -1)
	if !IsZero(Mul(n, n)) || !IsZero(Bracket(s, n)) || !Equal(n, Unit(2, 1, 2)) {
		t.Errorf("the Jordan-Chevalley decomposition is wrong")
	}
	// 5. the alternating form x1 y2 - x2 y1 has a matrix of determinant 1
	if Det(FromInts([][]int64{{0, 1}, {-1, 0}})).Cmp(r(1)) != 0 {
		t.Errorf("det of the alternating form")
	}
	// 4. the Killing form of so_3 is -2 I, of signature (0, 3)
	if !Equal(SO3().Killing(), Add(Zero(3, 3), Identity(3), -2)) {
		t.Errorf("Killing form of so_3")
	}
	// 6. dimensions 6, 6 and 6
	if 2*3 != 6 || Monomials(3, 2) != 6 || Binomial(4, 2) != 6 {
		t.Errorf("dimensions %d, %d, %d", 2*3, Monomials(3, 2), Binomial(4, 2))
	}
	// 7. derived series of S_4
	if got := DerivedOrders(4, Symmetric(4)); !reflect.DeepEqual(got, []int{24, 12, 4, 1}) {
		t.Errorf("derived series of S_4: %v", got)
	}
	// 8. lower central series of D_4, center of order 2
	d4, rot, ref := Dihedral(4)
	if got := LowerCentralOrders(4, d4); !reflect.DeepEqual(got, []int{8, 2, 1}) {
		t.Errorf("lower central series of D_4: %v", got)
	}
	if CenterOrder(d4) != 2 {
		t.Errorf("center of D_4 has order %d", CenterOrder(d4))
	}
	c := Compose(Compose(ref, rot), Compose(Inverse(ref), Inverse(rot)))
	if !reflect.DeepEqual(c, Compose(rot, rot)) {
		t.Errorf("s r s^-1 r^-1 is not r^2")
	}
	// 9. S_3 is solvable, its lower central series stops at A_3, and its center is 1
	s3 := Symmetric(3)
	if got := DerivedOrders(3, s3); !reflect.DeepEqual(got, []int{6, 3, 1}) {
		t.Errorf("derived series of S_3: %v", got)
	}
	if got := LowerCentralOrders(3, s3); !reflect.DeepEqual(got, []int{6, 3}) {
		t.Errorf("lower central series of S_3: %v", got)
	}
	if CenterOrder(s3) != 1 {
		t.Errorf("center of S_3 has order %d", CenterOrder(s3))
	}
	t12, c123 := Perm{1, 0, 2}, Perm{1, 2, 0}
	if got := Compose(Compose(t12, c123), Compose(Inverse(t12), Inverse(c123))); Order(got) != 3 {
		t.Errorf("the commutator of (1 2) and (1 2 3) has order %d", Order(got))
	}
	// 10. the cube has 48 symmetries, 24 of them rotations, and 48 = 2^3 3!
	all, rots := CubeSymmetries()
	if all != 48 || rots != 24 || 8*6 != 48 {
		t.Errorf("cube: %d symmetries, %d rotations", all, rots)
	}
	if CartanB3 := (Cartan{{2, -1, 0}, {-1, 2, -2}, {0, -1, 2}}); CartanB3.WeylOrder().Int64() != 48 {
		t.Errorf("W(B_3) has order %v", CartanB3.WeylOrder())
	}
	// 11. D_3 from the reflections a = s and b = s r
	d3, r3, s3r := Dihedral(3)
	aa, bb := s3r, Compose(s3r, r3)
	if Order(aa) != 2 || Order(bb) != 2 || Order(Compose(aa, bb)) != 3 || len(Generate(3, []Perm{aa, bb})) != len(d3) || len(d3) != 6 {
		t.Errorf("the presentation of D_3 by two reflections fails")
	}
	if !reflect.DeepEqual(Compose(aa, bb), r3) {
		t.Errorf("ab is not r")
	}
	// 12. the trace of a commutator is 0, and the trace of I_n is n
	for k := 1; k <= 4; k++ {
		x, y := GL(k).Basis[0], GL(k).Basis[len(GL(k).Basis)-1]
		if Trace(Bracket(x, y)).Sign() != 0 || Trace(Identity(k)).Cmp(r(int64(k))) != 0 {
			t.Errorf("traces in size %d", k)
		}
	}
	// 13. dimensions 1, 3, 6, 10
	var got []int
	for d := 0; d <= 3; d++ {
		if Monomials(3, d) != Binomial(d+2, 2) {
			t.Errorf("degree %d: %d monomials", d, Monomials(3, d))
		}
		got = append(got, Monomials(3, d))
	}
	if !reflect.DeepEqual(got, []int{1, 3, 6, 10}) {
		t.Errorf("S(C^3) in degrees 0 to 3: %v", got)
	}
	// 15. on C[x]/(x^2), with the basis 1, x, the map of x is E_21: its only invariant line is the line of x
	mx := Unit(2, 2, 1)
	inv := 0
	for _, v := range [][2]int64{{1, 0}, {0, 1}, {1, 1}, {1, -1}, {1, 2}} {
		w := [2]int64{0, v[0]} // x (a + b x) = a x
		if w[0]*v[1]-w[1]*v[0] == 0 {
			inv++
		}
	}
	if inv != 1 || !IsZero(Mul(mx, mx)) {
		t.Errorf("C[x]/(x^2) has %d invariant lines among the tested ones", inv)
	}
}
