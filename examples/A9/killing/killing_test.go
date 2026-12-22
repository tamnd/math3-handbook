package killing

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
)

func gram(l algebras.Algebra) algebras.Matrix { return Gram(StructureConstants(l)) }

func rat(n int64) *big.Rat { return big.NewRat(n, 1) }

func TestDeterminants(t *testing.T) {
	for _, c := range []struct {
		name string
		l    algebras.Algebra
		det  int64
	}{
		{"sl_2", algebras.SL2(), -128},
		{"sl_3", algebras.SL(3), -5038848},
		{"so_3", algebras.SO3(), -8},
		{"so_4", SOStandard(4), 4096},
	} {
		k := gram(c.l)
		if d := algebras.Det(k); d.Cmp(rat(c.det)) != 0 {
			t.Errorf("%s: det = %s, want %d", c.name, d.RatString(), c.det)
		}
		if !algebras.Equal(k, c.l.Killing()) {
			t.Errorf("%s: the two computations of the Gram matrix differ", c.name)
		}
	}
}

func TestSmallGramMatrices(t *testing.T) {
	for _, c := range []struct {
		name string
		l    algebras.Algebra
		want [][]int64
	}{
		{"sl_2", algebras.SL2(), [][]int64{{0, 0, 4}, {0, 8, 0}, {4, 0, 0}}},
		{"b_2", algebras.B2(), [][]int64{{1, -1, 0}, {-1, 1, 0}, {0, 0, 0}}},
		{"Heisenberg", algebras.Heisenberg(), [][]int64{{0, 0, 0}, {0, 0, 0}, {0, 0, 0}}},
		{"so_3", algebras.SO3(), [][]int64{{-2, 0, 0}, {0, -2, 0}, {0, 0, -2}}},
		{"gl_2", algebras.GL(2), [][]int64{{2, 0, 0, -2}, {0, 0, 4, 0}, {0, 4, 0, 0}, {-2, 0, 0, 2}}},
		{"[x, y] = y", algebras.Affine2(), [][]int64{{1, 0}, {0, 0}}},
		{"affine", Affine(), [][]int64{{0, 0, 5, 0, 0}, {0, 10, 0, 0, 0}, {5, 0, 0, 0, 0}, {0, 0, 0, 0, 0}, {0, 0, 0, 0, 0}}},
	} {
		if k := gram(c.l); !algebras.Equal(k, algebras.FromInts(c.want)) {
			t.Errorf("%s: the Gram matrix is wrong", c.name)
		}
	}
}

func TestSL3Gram(t *testing.T) {
	l := algebras.SL(3)
	k, tr := gram(l), l.TraceGram()
	nonzero := 0
	for i := range k {
		for j := range k {
			if k[i][j].Cmp(new(big.Rat).Mul(rat(6), tr[i][j])) != 0 {
				t.Errorf("entry %d, %d is not 6 tr(xy)", i, j)
			}
			if k[i][j].Sign() != 0 {
				nonzero++
			}
		}
	}
	if nonzero != 10 {
		t.Errorf("%d nonzero entries, want 10", nonzero)
	}
}

func TestRadicals(t *testing.T) {
	for _, c := range []struct {
		name string
		l    algebras.Algebra
		dim  int
	}{
		{"b_2", algebras.B2(), 2},
		{"Heisenberg", algebras.Heisenberg(), 3},
		{"gl_2", algebras.GL(2), 1},
		{"sl_3", algebras.SL(3), 0},
		{"affine", Affine(), 2},
	} {
		if r := Radical(gram(c.l)); len(r) != c.dim {
			t.Errorf("%s: the radical has dimension %d, want %d", c.name, len(r), c.dim)
		}
	}
	// On gl_2 the radical is the line of the identity E_11 + E_22.
	r := Radical(gram(algebras.GL(2)))[0]
	if r[1].Sign() != 0 || r[2].Sign() != 0 || r[0].Sign() == 0 || r[0].Cmp(r[3]) != 0 {
		t.Error("gl_2: the radical is not the line of the identity")
	}
}

func TestConstants(t *testing.T) {
	check := func(name string, l algebras.Algebra, want int64) {
		if c, ok := l.KillingOverTrace(); !ok || c.Cmp(rat(want)) != 0 {
			t.Errorf("%s: the constant is not %d", name, want)
		}
	}
	for n := 2; n <= 4; n++ {
		check("sl", algebras.SL(n), int64(2*n))
	}
	for n := 3; n <= 6; n++ {
		check("so", SOStandard(n), int64(n-2))
	}
	for n := 1; n <= 3; n++ {
		check("sp", algebras.SP(n), int64(2*n+2))
	}
}

func TestSignatures(t *testing.T) {
	sl2 := StructureConstants(algebras.SL2())
	for _, c := range []struct {
		name              string
		k                 algebras.Matrix
		plus, minus, zero int
	}{
		{"sl_2(R)", Gram(sl2), 2, 1, 0},
		{"so_3", gram(algebras.SO3()), 0, 3, 0},
		{"sl_2(C) over R", Gram(Realify(sl2)), 3, 3, 0},
		{"so_4", gram(SOStandard(4)), 0, 6, 0},
		{"sl_3(R)", gram(algebras.SL(3)), 5, 3, 0},
		{"so_5", gram(SOStandard(5)), 0, 10, 0},
		{"b_2", gram(algebras.B2()), 1, 0, 2},
		{"gl_2", gram(algebras.GL(2)), 2, 1, 1},
	} {
		p, m, z := Signature(c.k)
		if p != c.plus || m != c.minus || z != c.zero {
			t.Errorf("%s: signature (%d, %d, %d), want (%d, %d, %d)", c.name, p, m, z, c.plus, c.minus, c.zero)
		}
	}
}

func TestSO4Ideals(t *testing.T) {
	// X_i = (P_i + Q_i) / 2 and Y_i = (P_i - Q_i) / 2 span two ideals that are orthogonal for the Killing form.
	m := func(a, b int) algebras.Matrix { // M_ab = E_ba - E_ab
		return algebras.Add(algebras.Unit(4, b, a), algebras.Unit(4, a, b), -1)
	}
	p := []algebras.Matrix{m(2, 3), m(3, 1), m(1, 2)}
	q := []algebras.Matrix{m(1, 4), m(2, 4), m(3, 4)}
	var x, y []algebras.Matrix
	for i := range 3 {
		x = append(x, algebras.Add(p[i], q[i], 1)) // 2 X_i
		y = append(y, algebras.Add(p[i], q[i], -1))
	}
	l := SOStandard(4)
	if !l.IsIdeal(x) || !l.IsIdeal(y) {
		t.Fatal("the two spans are not ideals")
	}
	k := gram(algebras.Algebra{Basis: append(append([]algebras.Matrix{}, x...), y...)})
	for i := range k {
		for j := range k {
			want := int64(0)
			if i == j {
				want = -8 // so kappa(X_i, X_i) = -2
			}
			if k[i][j].Cmp(rat(want)) != 0 {
				t.Errorf("entry %d, %d is %s", i, j, k[i][j].RatString())
			}
		}
	}
}

func TestDerivations(t *testing.T) {
	for _, c := range []struct {
		name       string
		l          algebras.Algebra
		der, inner int
	}{
		{"sl_2", algebras.SL2(), 3, 3},
		{"sl_3", algebras.SL(3), 8, 8},
		{"Heisenberg", algebras.Heisenberg(), 6, 2},
		{"[x, y] = y", algebras.Affine2(), 2, 2},
	} {
		if d, i := c.l.DerivationDim(), c.l.InnerDerivationDim(); d != c.der || i != c.inner {
			t.Errorf("%s: %d derivations and %d inner, want %d and %d", c.name, d, i, c.der, c.inner)
		}
	}
}
