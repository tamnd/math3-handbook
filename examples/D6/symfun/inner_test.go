package symfun

import (
	"math/big"
	"testing"
)

func delta(a, b Partition) *big.Rat {
	if a.String() == b.String() {
		return r(1, 1)
	}
	return r(0, 1)
}

// The h_λ and the m_μ are dual bases up to degree 8, and the p_λ are
// orthogonal with the norms z_λ.
func TestDuality(t *testing.T) {
	for n := 0; n <= 8; n++ {
		ps := Partitions(n)
		for _, l := range ps {
			for _, m := range ps {
				if g := Inner(Product(H, l), M(m)); g.Cmp(delta(l, m)) != 0 {
					t.Errorf("<h%v, m%v> = %v", l, m, g)
				}
				want := new(big.Rat).Mul(delta(l, m), new(big.Rat).SetInt(Z(l)))
				if g := Inner(PL(l), PL(m)); g.Cmp(want) != 0 {
					t.Errorf("<p%v, p%v> = %v", l, m, g)
				}
			}
		}
	}
}

// <h_λ, h_μ> counts tables, <e_λ, h_μ> counts 0-1 matrices, the form is
// symmetric and ω is an isometry.
func TestTables(t *testing.T) {
	if g := Tables(Partition{2, 2}, Partition{2, 1, 1}, false); g.Int64() != 4 {
		t.Errorf("tables (2,2) (2,1,1): %v", g)
	}
	if g := Tables(Partition{3, 3, 3}, Partition{3, 3, 3}, false); g.Int64() != 55 {
		t.Errorf("tables (3,3,3): %v", g)
	}
	for n := 1; n <= 6; n++ {
		ps := Partitions(n)
		for _, l := range ps {
			for _, m := range ps {
				hl, hm := Product(H, l), Product(H, m)
				if g := Inner(hl, hm); g.Cmp(new(big.Rat).SetInt(Tables(l, m, false))) != 0 {
					t.Errorf("<h%v, h%v> = %v", l, m, g)
				}
				if g := Inner(Product(E, l), hm); g.Cmp(new(big.Rat).SetInt(Tables(l, m, true))) != 0 {
					t.Errorf("<e%v, h%v> = %v", l, m, g)
				}
				if Inner(M(l), hm).Cmp(Inner(hm, M(l))) != 0 {
					t.Errorf("not symmetric at %v %v", l, m)
				}
				if Inner(hl.Omega(), M(m).Omega()).Cmp(delta(l, m)) != 0 {
					t.Errorf("<e%v, f%v> is not δ", l, m)
				}
			}
		}
	}
}

// p_2^⊥ h_4 = h_2, e_1^⊥ h_n = h_{n-1}, h_2^⊥ e_n = 0, and the product rule
// of h_k^⊥ and e_k^⊥.
func TestSkew(t *testing.T) {
	if !Skew(P(2), H(4)).Equal(H(2)) {
		t.Errorf("p2perp h4 = %v", Skew(P(2), H(4)))
	}
	for n := 2; n <= 7; n++ {
		if !Skew(E(1), H(n)).Equal(H(n - 1)) {
			t.Errorf("e1perp h%d", n)
		}
		if !Skew(H(2), E(n)).IsZero() {
			t.Errorf("h2perp e%d", n)
		}
	}
	if !Skew(H(1), M(Partition{2, 1})).Equal(M(Partition{2})) || !Skew(H(2), M(Partition{2, 1})).Equal(M(Partition{1})) {
		t.Errorf("skewing m21")
	}
	f := M(Partition{2, 1}).Add(P(3).Scale(r(1, 2)))
	g := H(2).Mul(E(1)).Sub(M(Partition{1, 1, 1}))
	for _, u := range []func(int) Func{H, E} {
		for k := 0; k <= 6; k++ {
			var rhs Func
			for i := 0; i <= k; i++ {
				rhs = rhs.Add(Skew(u(i), f).Mul(Skew(u(k-i), g)))
			}
			if !Skew(u(k), f.Mul(g)).Equal(rhs) {
				t.Errorf("product rule fails for k = %d", k)
			}
		}
	}
	// ω(f^⊥ g) = (ωf)^⊥ (ωg), and <f^⊥ g, k> = <g, f k>.
	k := M(Partition{1, 1})
	if !Skew(f, g).Omega().Equal(Skew(f.Omega(), g.Omega())) {
		t.Errorf("omega and skewing")
	}
	if Inner(Skew(P(1), g), k).Cmp(Inner(g, P(1).Mul(k))) != 0 {
		t.Errorf("adjoint")
	}
}
