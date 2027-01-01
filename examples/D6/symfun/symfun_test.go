package symfun

import (
	"math/big"
	"testing"
)

func r(a, b int64) *big.Rat { return big.NewRat(a, b) }

// The opening: the power sums of the roots of x^3 - x - 1.
func TestOpening(t *testing.T) {
	want := []int64{3, 0, 2, 3, 2, 5, 5, 7, 10, 12, 17}
	p := RootPowerSums([]int64{0, -1, -1}, 30)
	for k, w := range want {
		if p[k].Int64() != w {
			t.Errorf("p_%d = %v, want %d", k, p[k], w)
		}
	}
	for k := 1; k <= 30; k++ {
		if g := Perrin(int64(k), nil); g.Cmp(p[k]) != 0 {
			t.Errorf("trace gives p_%d = %v, Newton gives %v", k, g, p[k])
		}
	}
}

func isPrime(n int64) bool {
	if n < 2 {
		return false
	}
	for d := int64(2); d*d <= n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return true
}

// For k up to 1000, k divides p_k exactly when k = 1 or k is prime; and
// 271441 = 521^2 divides its p.
func TestPerrinTest(t *testing.T) {
	for k := int64(1); k <= 1000; k++ {
		zero := Perrin(k, big.NewInt(k)).Sign() == 0
		if zero != (k == 1 || isPrime(k)) {
			t.Errorf("k = %d: k divides p_k is %v", k, zero)
		}
	}
	n := big.NewInt(271441)
	exact := Perrin(271441, nil)
	if new(big.Int).Mod(exact, n).Sign() != 0 || Perrin(271441, n).Sign() != 0 {
		t.Errorf("271441 does not divide its p")
	}
	if len(exact.String()) < 30000 {
		t.Errorf("p_271441 has only %d digits", len(exact.String()))
	}
}

// E(-t) H(t) = 1 up to degree 12, and the monomial coordinates of e_n, h_n.
func TestEH(t *testing.T) {
	for n := 1; n <= 12; n++ {
		var s Func
		for i := 0; i <= n; i++ {
			s = s.Add(E(i).Mul(H(n - i)).Scale(r(int64(1-2*(i%2)), 1)))
		}
		if !s.IsZero() {
			t.Errorf("degree %d: E(-t)H(t) has a nonzero coefficient", n)
		}
	}
	for n := 1; n <= 8; n++ {
		for _, l := range Partitions(n) {
			c := H(n).MonomialCoeff(l)
			d := E(n).MonomialCoeff(l)
			wantE := r(0, 1)
			if len(l) == n {
				wantE = r(1, 1)
			}
			if c.Cmp(r(1, 1)) != 0 || d.Cmp(wantE) != 0 {
				t.Errorf("%v: h_n gives %v, e_n gives %v", l, c, d)
			}
		}
	}
}

// The coefficient M of m_μ in e_λ is 0 unless μ ≤ λ', and 1 at μ = λ'.
func TestZeroOne(t *testing.T) {
	for n := 1; n <= 7; n++ {
		for _, l := range Partitions(n) {
			el := Product(E, l)
			lc := l.Conjugate()
			for _, m := range Partitions(n) {
				c := el.MonomialCoeff(m)
				if !c.IsInt() || c.Sign() < 0 {
					t.Errorf("e_%v: coefficient %v at %v", l, c, m)
				}
				if !lc.Dominates(m) && c.Sign() != 0 {
					t.Errorf("e_%v has m_%v", l, m)
				}
			}
			if el.MonomialCoeff(lc).Cmp(r(1, 1)) != 0 {
				t.Errorf("e_%v: coefficient at the conjugate is not 1", l)
			}
		}
	}
	e21 := Product(E, Partition{2, 1})
	if e21.MonomialCoeff(Partition{2, 1}).Cmp(r(1, 1)) != 0 || e21.MonomialCoeff(Partition{1, 1, 1}).Cmp(r(3, 1)) != 0 {
		t.Errorf("e_21 is not m_21 + 3 m_111")
	}
}

// Newton's identities, ω and the power-sum expansions.
func TestNewtonOmega(t *testing.T) {
	for n := 1; n <= 10; n++ {
		var a, b Func
		for k := 1; k <= n; k++ {
			a = a.Add(P(k).Mul(H(n - k)))
			b = b.Add(P(k).Mul(E(n - k)).Scale(r(int64(1-2*((k-1)%2)), 1)))
		}
		if !a.Equal(H(n).Scale(r(int64(n), 1))) || !b.Equal(E(n).Scale(r(int64(n), 1))) {
			t.Errorf("Newton fails at n = %d", n)
		}
		if !E(n).Omega().Equal(H(n)) || !H(n).Omega().Omega().Equal(H(n)) {
			t.Errorf("omega fails at n = %d", n)
		}
	}
	p4 := Product(E, Partition{1, 1, 1, 1}).Sub(Product(E, Partition{2, 1, 1}).Scale(r(4, 1))).
		Add(Product(E, Partition{2, 2}).Scale(r(2, 1))).Add(Product(E, Partition{3, 1}).Scale(r(4, 1))).
		Sub(E(4).Scale(r(4, 1)))
	if !p4.Equal(P(4)) {
		t.Errorf("p_4 in the e's is wrong")
	}
}

// The exponential and the principal specializations.
func TestSpecializations(t *testing.T) {
	fact := big.NewInt(1)
	for n := 0; n <= 8; n++ {
		if n > 0 {
			fact.Mul(fact, big.NewInt(int64(n)))
		}
		want := new(big.Rat).SetFrac(big.NewInt(1), fact)
		for _, f := range []Func{H(n), E(n)} {
			ex := f.Ex()
			if len(ex) != n+1 || ex[n].Cmp(want) != 0 {
				t.Errorf("ex fails at n = %d", n)
			}
		}
	}
	// Gaussian binomials by the q-Pascal rule.
	gauss := func(n, k int) []*big.Rat {
		var g func(n, k int) []*big.Rat
		g = func(n, k int) []*big.Rat {
			if k < 0 || k > n {
				return []*big.Rat{}
			}
			if k == 0 || k == n {
				return []*big.Rat{r(1, 1)}
			}
			a, b := g(n-1, k-1), g(n-1, k)
			out := make([]*big.Rat, max(len(a), len(b)+k))
			for i := range out {
				out[i] = new(big.Rat)
			}
			for i, c := range a {
				out[i].Add(out[i], c)
			}
			for i, c := range b {
				out[i+k].Add(out[i+k], c)
			}
			return out
		}
		return g(n, k)
	}
	same := func(a, b []*big.Rat) bool {
		for len(b) > 0 && b[len(b)-1].Sign() == 0 {
			b = b[:len(b)-1]
		}
		if len(a) != len(b) {
			return false
		}
		for i := range a {
			if a[i].Cmp(b[i]) != 0 {
				return false
			}
		}
		return true
	}
	for n := 1; n <= 6; n++ {
		for k := 0; k <= 7; k++ {
			shift := make([]*big.Rat, k*(k-1)/2)
			for i := range shift {
				shift[i] = new(big.Rat)
			}
			wantE := append(shift, gauss(n, k)...)
			if len(gauss(n, k)) == 0 {
				wantE = nil
			}
			if !same(E(k).Principal(n), wantE) || !same(H(k).Principal(n), gauss(n+k-1, k)) {
				t.Errorf("principal specialization fails at n = %d, k = %d", n, k)
			}
		}
	}
}

// The plethysm h2[h2], associativity, sums, signs and integrality.
func TestPlethysm(t *testing.T) {
	hh := H(2).Pleth(H(2))
	want := map[string]int64{"(4)": 1, "(3,1)": 1, "(2,2)": 2, "(2,1,1)": 2, "(1,1,1,1)": 3}
	ls, cs := hh.Monomial()
	if len(ls) != len(want) {
		t.Errorf("h2[h2] has %d terms", len(ls))
	}
	for i, l := range ls {
		if cs[i].Cmp(r(want[l.String()], 1)) != 0 {
			t.Errorf("h2[h2]: %v has %v", l, cs[i])
		}
	}
	if !H(2).Pleth(P(1).Scale(r(-1, 1))).Equal(E(2)) {
		t.Errorf("h2[-p1] is not e2")
	}
	three := Const(r(3, 1))
	fs := []Func{E(2), H(2), P(2).Sub(three), P(1).Add(three)}
	for _, f := range fs {
		for _, g := range fs {
			for _, h := range fs {
				if !f.Pleth(g).Pleth(h).Equal(f.Pleth(g.Pleth(h))) {
					t.Errorf("plethysm is not associative")
				}
			}
		}
	}
	gs := append(fs, Product(H, Partition{2, 1}).Sub(E(3).Scale(r(2, 1))))
	for _, f := range gs {
		for _, g := range gs {
			if !f.Pleth(g).IsIntegral() {
				t.Errorf("f[g] is not integral")
			}
		}
	}
	g1, g2 := E(2).Add(three), P(1).Scale(r(-2, 1))
	for n := 0; n <= 5; n++ {
		var s Func
		for i := 0; i <= n; i++ {
			s = s.Add(H(i).Pleth(g1).Mul(H(n - i).Pleth(g2)))
		}
		if !H(n).Pleth(g1.Add(g2)).Equal(s) {
			t.Errorf("h_n of a sum fails at n = %d", n)
		}
		sign := r(int64(1-2*(n%2)), 1)
		for _, f := range []Func{H(n), E(n), M(Partitions(n)[len(Partitions(n))/2])} {
			if !f.Pleth(g1.Scale(r(-1, 1))).Equal(f.Omega().Pleth(g1).Scale(sign)) {
				t.Errorf("f[-g] fails at n = %d", n)
			}
		}
	}
	if !H(3).Pleth(Const(r(4, 1))).Equal(Const(r(20, 1))) {
		t.Errorf("h3[4] is not 20")
	}
}
