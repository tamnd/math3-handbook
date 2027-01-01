package hwmodule

import (
	"fmt"
	"math/big"
	"testing"
)

// The affine matrix A_1^(1) with the indices 0 and 1, so Λ_0 has the values (1, 0)
// and δ = α_0 + α_1. Also A_2^(1), and A_2^(2) with the index 0 first as in Chapter 1.
var (
	a11 = [][]int64{{2, -2}, {-2, 2}}
	a21 = [][]int64{{2, -1, -1}, {-1, 2, -1}, {-1, -1, 2}}
	a22 = [][]int64{{2, -4}, {-1, 2}}
)

func mustNew(t *testing.T, a [][]int64, lam []int64, box []int) *Module {
	t.Helper()
	m, err := New(a, lam, box)
	if err != nil {
		t.Fatal(err)
	}
	return m
}

// The string Λ_0 - nδ of L(Λ_0) of A_1^(1): 1, 1, 2, 3, 5, 7, 11, 15.
func TestStringA11(t *testing.T) {
	m := mustNew(t, a11, []int64{1, 0}, []int{7, 7})
	want := []int{1, 1, 2, 3, 5, 7, 11, 15}
	for n, w := range want {
		if got := m.Dim(n, n); got != w {
			t.Errorf("dim at Λ_0 - %dδ = %d, want %d", n, got, w)
		}
	}
	// The first weights by hand: f_1 v = 0, f_0 v ≠ 0, f_0^2 v = 0, and f_1^3 f_0 v = 0.
	for _, c := range []struct{ a, b, d int }{{0, 1, 0}, {1, 0, 1}, {2, 0, 0}, {1, 1, 1}, {1, 2, 1}, {1, 3, 0}} {
		if got := m.Dim(c.a, c.b); got != c.d {
			t.Errorf("dim at (%d, %d) = %d, want %d", c.a, c.b, got, c.d)
		}
	}
}

// The string Λ_0 - nδ of L(Λ_0) of A_2^(1): 1, 2, 5, 10.
func TestStringA21(t *testing.T) {
	m := mustNew(t, a21, []int64{1, 0, 0}, []int{3, 3, 3})
	for n, w := range []int{1, 2, 5, 10} {
		if got := m.Dim(n, n, n); got != w {
			t.Errorf("dim at Λ_0 - %dδ = %d, want %d", n, got, w)
		}
	}
}

// The dimensions agree at λ and r_i λ whenever both lie in the box.
func checkInvariance(t *testing.T, name string, m *Module) int {
	n := len(m.box)
	count := 0
	for _, b := range m.Weights() {
		for i := 0; i < n; i++ {
			c := make([]int, n)
			copy(c, b)
			c[i] += int(m.Pair(b, i))
			if d := m.Dim(c...); d >= 0 {
				count++
				if d != m.Dim(b...) {
					t.Errorf("%s: dim %v = %d but dim %v = %d", name, b, m.Dim(b...), c, d)
				}
			}
		}
	}
	return count
}

func TestWeylInvariance(t *testing.T) {
	cases := []struct {
		name string
		a    [][]int64
		lam  []int64
		box  []int
	}{
		{"A11 Λ0", a11, []int64{1, 0}, []int{5, 5}},
		{"A11 2Λ0+Λ1", a11, []int64{2, 1}, []int{4, 4}},
		{"A21 Λ0+Λ1", a21, []int64{1, 1, 0}, []int{2, 2, 2}},
		{"A22 Λ0", a22, []int64{1, 0}, []int{5, 3}},
		{"A22 Λ1", a22, []int64{0, 1}, []int{4, 4}},
		{"hyperbolic", [][]int64{{2, -3}, {-3, 2}}, []int64{1, 1}, []int{3, 3}},
	}
	for _, c := range cases {
		if k := checkInvariance(t, c.name, mustNew(t, c.a, c.lam, c.box)); k == 0 {
			t.Errorf("%s: no pair checked", c.name)
		}
	}
}

// All Gram matrices are positive definite for Λ = m_0Λ_0 + m_1Λ_1 of level at most 3.
func TestGramPositive(t *testing.T) {
	for m0 := int64(0); m0 <= 3; m0++ {
		for m1 := int64(0); m0+m1 <= 3; m1++ {
			m := mustNew(t, a11, []int64{m0, m1}, []int{4, 4})
			for _, b := range m.Weights() {
				if !PositiveDefinite(m.Gram(b)) {
					t.Errorf("Λ = (%d, %d): Gram at %v is not positive definite", m0, m1, b)
				}
			}
		}
	}
	// A non-symmetric matrix: the form of L(Λ_0) of A_2^(2).
	m := mustNew(t, a22, []int64{1, 0}, []int{5, 3})
	for _, b := range m.Weights() {
		if !PositiveDefinite(m.Gram(b)) {
			t.Errorf("A22: Gram at %v is not positive definite", b)
		}
	}
}

// L(0) is trivial, and L(-Λ_0) has an indefinite Gram matrix.
func TestNotDominant(t *testing.T) {
	if w := mustNew(t, a11, []int64{0, 0}, []int{3, 3}).Weights(); len(w) != 1 {
		t.Errorf("L(0) has %d weights", len(w))
	}
	m := mustNew(t, a11, []int64{-1, 0}, []int{3, 3})
	if g := m.Gram([]int{1, 0}); g[0][0].Cmp(big.NewRat(-1, 1)) != 0 {
		t.Errorf("H(f_0 v, f_0 v) = %v, want -1", g[0][0])
	}
	found := false
	for _, b := range m.Weights() {
		pos, neg := false, false
		for _, p := range Pivots(m.Gram(b)) {
			pos = pos || p.Sign() > 0
			neg = neg || p.Sign() < 0
		}
		g := m.Gram(b)
		for i := range g {
			pos = pos || g[i][i].Sign() > 0
			neg = neg || g[i][i].Sign() < 0
		}
		if pos && neg && !found {
			found = true
			t.Logf("L(-Λ_0): indefinite at %v, words %v, Gram %v", b, m.Words(b), g)
		}
	}
	if !found {
		t.Error("no indefinite Gram matrix found for L(-Λ_0)")
	}
	for _, b := range [][]int{{1, 0}, {1, 1}, {2, 0}, {2, 1}, {2, 2}} {
		t.Logf("L(-Λ_0) at %v: dim %d, words %v, Gram %v", b, m.Dim(b...), m.Words(b), m.Gram(b))
	}
}

// The tensor square of L(Λ_0) of A_1^(1).
func TestTensorSquare(t *testing.T) {
	s, err := Decompose(a11, []int64{1, 0}, []int64{1, 0}, []int{4, 7})
	if err != nil {
		t.Fatal(err)
	}
	got := map[string]int{}
	for _, x := range s {
		got[fmt.Sprint(x.Gamma)] = x.Mult
	}
	// L(2Λ_0 - nδ) sits at γ = (n, n), and L(2Λ_1 - nδ) at γ = (n, n - 1).
	want := map[string]int{
		"[0 0]": 1, "[2 2]": 1, "[3 3]": 1, "[4 4]": 2,
		"[1 0]": 1, "[2 1]": 1, "[3 2]": 1, "[4 3]": 1,
	}
	for k, v := range want {
		if got[k] != v {
			t.Errorf("multiplicity at %s = %d, want %d", k, got[k], v)
		}
	}
	for k, v := range got {
		if want[k] != v {
			t.Errorf("extra summand at %s with multiplicity %d", k, v)
		}
	}
}

// The Gram determinants of L(Λ_0) of A_1^(1) in the degrees 0 to 5, on the basis that New chooses.
func TestGramDeterminants(t *testing.T) {
	m := mustNew(t, a11, []int64{1, 0}, []int{5, 8})
	for _, b := range m.Weights() {
		g := m.Gram(b)
		d := Det(g)
		if d.Sign() <= 0 {
			t.Errorf("det at %v = %v", b, d)
		}
		if b[0]-b[1] >= -1 && b[0]-b[1] <= 1 || b[0] <= 2 {
			t.Logf("degree %d, β %v, dim %d, det %v, words %v", b[0], b, len(g), d.RatString(), m.Words(b))
		}
	}
	g := m.Gram([]int{2, 2})
	t.Logf("Gram at Λ_0 - 2δ: %v, words %v", g, m.Words([]int{2, 2}))
	for _, lam := range [][]int64{{2, 0}, {1, 1}} {
		l := mustNew(t, a11, lam, []int{3, 3})
		for n := 0; n <= 3; n++ {
			t.Logf("L(%v): string at nδ, n = %d: dim %d", lam, n, l.Dim(n, n))
		}
		for _, b := range l.Weights() {
			if b[0] <= 2 {
				t.Logf("L(%v) at %v: dim %d", lam, b, l.Dim(b...))
			}
		}
	}
}

// The tables of Section 6.9: the weights Λ_0 + mα_1 - nδ of L(Λ_0) for n ≤ 4, and the strings
// below the dominant maximal weights of L(2Λ_0) and L(Λ_0 + Λ_1) for n ≤ 5.
func TestLevelTables(t *testing.T) {
	l0 := mustNew(t, a11, []int64{1, 0}, []int{4, 6})
	rows := [][]int{{0, 0, 1, 0, 0}, {0, 1, 1, 1, 0}, {0, 1, 2, 1, 0}, {0, 2, 3, 2, 0}, {1, 3, 5, 3, 1}}
	for n, row := range rows {
		for k, w := range row {
			m := k - 2 // the weight Λ_0 + mα_1 - nδ is the degree (n, n - m)
			if got := l0.Dim(n, n-m); n-m >= 0 && got != w {
				t.Errorf("L(Λ_0): dim at m = %d, n = %d is %d, want %d", m, n, got, w)
			}
		}
	}
	l2 := mustNew(t, a11, []int64{2, 0}, []int{6, 6})
	l11 := mustNew(t, a11, []int64{1, 1}, []int{5, 5})
	strings := []struct {
		name string
		m    *Module
		da   int
		want []int
	}{
		{"2Λ_0 - nδ", l2, 0, []int{1, 1, 3, 5, 10, 16}},
		{"2Λ_1 - δ - nδ", l2, 1, []int{1, 2, 4, 7, 13, 21}},
		{"Λ_0 + Λ_1 - nδ", l11, 0, []int{1, 2, 4, 8, 14, 24}},
	}
	for _, s := range strings {
		for n, w := range s.want {
			if got := s.m.Dim(n+s.da, n); got != w {
				t.Errorf("%s: dim at n = %d is %d, want %d", s.name, n, got, w)
			}
		}
	}
	// The Gram matrix of L(Λ_0 + Λ_1) at the degree (1, 1).
	g := l11.Gram([]int{1, 1})
	if d := Det(g); d.Cmp(big.NewRat(8, 1)) != 0 {
		t.Errorf("L(Λ_0 + Λ_1): det at (1, 1) is %v, want 8", d)
	}
}
