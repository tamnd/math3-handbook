package macdonald

import (
	"fmt"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A20/cartan"
	"github.com/tamnd/math3-handbook/examples/A20/character"
)

var (
	a11 = [][]int{{2, -2}, {-2, 2}} // affine sl2, indices 0 and 1
	a22 = [][]int{{2, -4}, {-1, 2}} // A_2^(2) in the numbering of Kac
)

// specialize maps u^a v^b to q^{xa + yb} and keeps the powers up to q^N.
func specialize(s Bi, x, y, n int) Series {
	out := make(Series, n+1)
	for a := range s {
		for b, c := range s[a] {
			if e := x*a + y*b; e <= n {
				out[e] = add(out[e], c)
			}
		}
	}
	return out
}

func TestTriple(t *testing.T) {
	const n = 60
	p := TripleProduct(n)
	if !p.Equal(TripleSum(n)) {
		t.Fatal("triple product: the two sides differ")
	}
	// u = q, v = q^2 gives Euler's identity; u = v = q gives Gauss's. Both need a, b <= 60 only.
	if got := specialize(p, 1, 2, n); !got.Equal(Pentagonal(n)) {
		t.Errorf("u = q, v = q^2: %v", got)
	}
	if got := specialize(p, 1, 1, n); !got.Equal(GaussSum(n)) {
		t.Errorf("u = v = q: %v", got)
	}
	// The orbit of ρ for affine sl2: ρ - w_j ρ = T_j α_0 + T_{j-1} α_1 with the sign (-1)^j.
	terms := character.Orbit(a11, []int{1, 1}, n)
	want := map[[2]int]int64{}
	for j := -n; j <= n; j++ {
		if j*j <= n {
			want[[2]int{j * (j + 1) / 2, j * (j - 1) / 2}] = sign(j)
		}
	}
	if len(terms) != len(want) {
		t.Fatalf("orbit: %d terms, want %d", len(terms), len(want))
	}
	for _, x := range terms {
		if s, ok := want[[2]int{x.Beta[0], x.Beta[1]}]; !ok || s != x.Sign() {
			t.Errorf("orbit term %v with sign %d", x.Beta[:2], x.Sign())
		}
	}
}

func TestJacobi(t *testing.T) {
	const n = 60
	q := TripleQuotient(n)
	if !q.Equal(QuotientSum(n)) {
		t.Fatal("the quotient by 1 - v: the two sides differ")
	}
	cube := Euler(n).Pow(3)
	if !q.AtOne().Equal(cube) || !cube.Equal(JacobiSum(n)) {
		t.Errorf("Jacobi: φ^3 = %v", cube[:12])
	}
}

func TestClassical(t *testing.T) {
	const n = 60
	if !Euler(n).Equal(Pentagonal(n)) {
		t.Error("Euler's pentagonal number theorem")
	}
	g := GaussSum(n)
	if !g.Equal(GaussProduct(n)) || !g.Equal(ThetaProduct(n, -1)) {
		t.Error("Gauss's identity")
	}
	if !ThetaSum(n).Equal(ThetaProduct(n, 1)) {
		t.Error("u = v = -q")
	}
	p := Partitions(n)
	if !Series(p).Mul(Euler(n)).Equal(One(n)) || p[60] != 966467 {
		t.Errorf("partitions: p(60) = %d", p[60])
	}
}

func TestQuintuple(t *testing.T) {
	const n = 60
	if !QuintupleProduct(n).Equal(QuintupleSum(n)) {
		t.Fatal("quintuple product: the two sides differ")
	}
	// ρ - wρ = m α_0 + b(m) δ with δ = 2α_0 + α_1, so the coordinates are (m + 2b(m), b(m)).
	const h = 60
	terms := character.Orbit(a22, []int{1, 1}, h)
	count := 0
	for m := -h; m <= h; m++ {
		if b, _, ok := QuintupleExponent(m); ok && m+3*b <= h {
			count++
		}
	}
	if len(terms) != count {
		t.Fatalf("orbit: %d terms, want %d", len(terms), count)
	}
	for _, x := range terms {
		m := x.Beta[0] - 2*x.Beta[1]
		b, s, ok := QuintupleExponent(m)
		if !ok || b != x.Beta[1] || s != x.Sign() {
			t.Errorf("orbit term %v with sign %d", x.Beta[:2], x.Sign())
		}
	}
}

func affineCases() []*Finite {
	return []*Finite{NewFinite("A_2", cartan.A(2)), NewFinite("B_2", cartan.B(2)), NewFinite("G_2", cartan.G2()),
		NewFinite("A_3", cartan.A(3))}
}

func TestMacdonald(t *testing.T) {
	deg := map[string]int{"A_2": 12, "B_2": 8, "G_2": 6, "A_3": 5}
	for _, f := range affineCases() {
		n := deg[f.Name]
		l, r := f.AffineSide(n), f.SumSide(n)
		for k := range l {
			if !l[k].Equal(r[k]) {
				t.Errorf("%s, q^%d: %v against %v", f.Name, k, l[k], r[k])
			}
		}
	}
	f := NewFinite("A_2", cartan.A(2))
	l := f.AffineSide(3)
	adj := Poly{{}: -2}
	for _, r := range f.Pos {
		a := f.weight(r)
		adj.addAt(a, -1)
		adj.addAt(Weight{-a[0], -a[1]}, -1)
	}
	if !l[1].Equal(adj) || len(l[3]) != 0 || l[2].AtOne() != 20 {
		t.Errorf("sl3: q^1 %v, q^2 at 1 %d, q^3 %v", l[1], l[2].AtOne(), l[3])
	}
}

func TestSL3Terms(t *testing.T) {
	f := NewFinite("A_2", cartan.A(2))
	got := ""
	for _, x := range f.Terms(9) {
		got += fmt.Sprintf("%d:%v:%v ", x.N, x.Beta[:2], x.D)
	}
	want := "0:[0 0]:1 1:[-1 -1]:-8 2:[-1 0]:10 2:[0 -1]:10 4:[0 1]:-35 4:[1 0]:-35 5:[1 1]:64 " +
		"6:[-2 -1]:28 6:[-1 -2]:28 8:[-2 -2]:-125 9:[-1 1]:-80 9:[1 -1]:-80 "
	if got != want {
		t.Errorf("terms:\n%s\nwant\n%s", got, want)
	}
}

func TestEta(t *testing.T) {
	const n = 20
	for rank := 1; rank <= 4; rank++ {
		for _, x := range cartan.FiniteList(rank) {
			f := NewFinite(x.Name, x.M)
			if got, want := f.EtaSum(n), Euler(n).Pow(f.Dim); !got.Equal(want) {
				t.Errorf("%s: %v, want %v", x.Name, got, want)
			}
		}
	}
	f := NewFinite("A_2", cartan.A(2))
	if got := fmt.Sprint(f.EtaSum(6)); got != "[1 -8 20 0 -70 64 56]" {
		t.Errorf("φ^8 = %s", got)
	}
}

func TestStrange(t *testing.T) {
	hd := map[string]int64{"E_6": 12, "E_7": 18, "E_8": 30, "F_4": 9, "G_2": 4}
	rho := map[string]*big.Rat{"E_6": big.NewRat(78, 1), "E_7": big.NewRat(399, 2), "E_8": big.NewRat(620, 1),
		"F_4": big.NewRat(39, 1), "G_2": big.NewRat(14, 3)}
	for rank := 1; rank <= 8; rank++ {
		l := int64(rank)
		hd[fmt.Sprint("A_", rank)] = l + 1
		rho[fmt.Sprint("A_", rank)] = big.NewRat(l*(l+1)*(l+2), 12)
		hd[fmt.Sprint("B_", rank)] = 2*l - 1
		rho[fmt.Sprint("B_", rank)] = big.NewRat(l*(2*l+1)*(2*l-1), 12)
		hd[fmt.Sprint("C_", rank)] = l + 1
		rho[fmt.Sprint("C_", rank)] = big.NewRat(l*(2*l+1)*(l+1), 12)
		hd[fmt.Sprint("D_", rank)] = 2*l - 2
		rho[fmt.Sprint("D_", rank)] = big.NewRat(l*(2*l-1)*(l-1), 6)
		for _, x := range cartan.FiniteList(rank) {
			f := NewFinite(x.Name, x.M)
			lhs, rhs := f.Strange()
			if lhs.Cmp(rhs) != 0 || lhs.Cmp(rho[x.Name]) != 0 || f.HDual != hd[x.Name] || !f.TraceForm() {
				t.Errorf("%s: |ρ|^2 = %v, h^∨ dim/12 = %v, h^∨ = %d", x.Name, lhs, rhs, f.HDual)
			}
		}
	}
}

func TestLattice(t *testing.T) {
	want := map[string]int64{"B_2": 2, "G_2": 3, "C_3": 4, "F_4": 4}
	for rank := 1; rank <= 8; rank++ {
		for _, x := range cartan.FiniteList(rank) {
			f := NewFinite(x.Name, x.M)
			idx, ok := f.LatticeIndex()
			w, has := want[x.Name]
			if !has {
				w = 1
				if x.Name[0] == 'B' {
					w = 2
				} else if x.Name[0] == 'C' {
					w = 1 << (rank - 1)
				}
			}
			if !ok || idx != w {
				t.Errorf("%s: index %d, ok %v", x.Name, idx, ok)
			}
		}
	}
}

func TestLevelThree(t *testing.T) {
	const n = 30
	// Λ = 2Λ_0 + Λ_1 gives the parts ≡ ±1 (mod 5), and Λ = 3Λ_0 the parts ≡ ±2 (mod 5).
	for _, c := range []struct {
		lambda []int
		r      int
	}{{[]int{2, 1}, 1}, {[]int{3, 0}, 2}} {
		s := Series(character.Specialize(character.Character(a11, c.lambda, n)))
		for k := 1; 2*k-1 <= n; k++ {
			s.MulBinom(-1, 2*k-1)
		}
		if want := RogersRamanujan(n, c.r); !s.Equal(want) {
			t.Errorf("Λ = %v: %v, want %v", c.lambda, s, want)
		}
	}
	g, h := RogersRamanujan(60, 1), RogersRamanujan(60, 2)
	if fmt.Sprint(g[:10]) != "[1 1 1 1 2 2 3 3 4 5]" || fmt.Sprint(h[:10]) != "[1 0 1 1 1 1 2 2 3 3]" {
		t.Errorf("G = %v, H = %v", g[:10], h[:10])
	}
	if !RogersRamanujanSum(60, 0).Equal(g) || !RogersRamanujanSum(60, 1).Equal(h) {
		t.Error("the sum sides of Rogers-Ramanujan")
	}
}

func TestOverflowPanics(t *testing.T) {
	defer func() {
		if recover() == nil {
			t.Error("mul did not panic")
		}
	}()
	mul(1<<40, 1<<40)
}

func Example() {
	f := NewFinite("A_2", cartan.A(2))
	for _, x := range f.Terms(5) {
		fmt.Println(x.N, x.Beta[:2], x.D)
	}
	// Output:
	// 0 [0 0] 1
	// 1 [-1 -1] -8
	// 2 [-1 0] 10
	// 2 [0 -1] 10
	// 4 [0 1] -35
	// 4 [1 0] -35
	// 5 [1 1] 64
}

func TestDysonTau(t *testing.T) {
	const n = 12
	delta := Euler(n - 1).Pow(24) // τ(k) is the coefficient of q^{k-1} in φ^24
	got := DysonTau(n)
	for k := 1; k <= n; k++ {
		if got[k-1] != delta[k-1] {
			t.Errorf("τ(%d) = %d, want %d", k, got[k-1], delta[k-1])
		}
	}
	if fmt.Sprint(got[:4]) != "[1 -24 252 -1472]" {
		t.Errorf("τ = %v", got[:4])
	}
}
