package weyl

import (
	"math/big"
	"testing"
)

func r(a, b int64) *big.Rat { return big.NewRat(a, b) }

func TestRelations(t *testing.T) {
	for _, p := range []int64{0, 2, 3, 5} {
		n := 3
		for i := 1; i <= n; i++ {
			for j := 1; j <= n; j++ {
				want := Const(n, p, 0)
				if i == j {
					want = Const(n, p, 1)
				}
				if !Equal(Bracket(D(n, p, i), X(n, p, j)), want) {
					t.Errorf("p=%d: [d%d, x%d] is not %v", p, i, j, want)
				}
				if !Bracket(X(n, p, i), X(n, p, j)).IsZero() || !Bracket(D(n, p, i), D(n, p, j)).IsZero() {
					t.Errorf("p=%d: x or d with indices %d, %d do not commute", p, i, j)
				}
			}
		}
	}
}

// The formula d^a x^b = sum_j j! C(a,j) C(b,j) x^(b-j) d^(a-j), checked against products of generators.
func TestDPowXPow(t *testing.T) {
	x, d := X(1, 0, 1), D(1, 0, 1)
	for a := 0; a <= 6; a++ {
		for b := 0; b <= 6; b++ {
			got := Mul(Pow(d, a), Pow(x, b))
			want := Zero(1, 0)
			for j, c := range DPowXPow(a, b) {
				want = Add(want, Term(0, new(big.Rat).SetInt(c), []int{b - j}, []int{a - j}))
			}
			if !Equal(got, want) {
				t.Errorf("d^%d x^%d = %v, formula gives %v", a, b, got, want)
			}
		}
	}
}

func TestNormalForms(t *testing.T) {
	x, d := X(1, 0, 1), D(1, 0, 1)
	tm := func(c int64, a, b int) Elem { return Term(0, r(c, 1), []int{a}, []int{b}) }
	cases := []struct {
		name      string
		got, want Elem
	}{
		{"d x", Mul(d, x), Add(tm(1, 1, 1), tm(1, 0, 0))},
		{"d^2 x^2", Mul(Pow(d, 2), Pow(x, 2)), Add(Add(tm(1, 2, 2), tm(4, 1, 1)), tm(2, 0, 0))},
		{"(x d)^3", Pow(Mul(x, d), 3), Add(Add(tm(1, 3, 3), tm(3, 2, 2)), tm(1, 1, 1))},
		{"d^3 x", Mul(Pow(d, 3), x), Add(tm(1, 1, 3), tm(3, 0, 2))},
		{"(x d)(x d - 1)", Mul(Mul(x, d), Sub(Mul(x, d), Const(1, 0, 1))), tm(1, 2, 2)},
	}
	for _, c := range cases {
		if !Equal(c.got, c.want) {
			t.Errorf("%s = %v, want %v", c.name, c.got, c.want)
		}
	}
	t.Logf("d^2 x^2 = %v; (x d)^3 = %v; d^3 x = %v", cases[1].got, cases[2].got, cases[3].got)
}

// The descent of Section 1.4: from x^2 d + x to the constant 2 by brackets with d and with x.
func TestDescent(t *testing.T) {
	x, d := X(1, 0, 1), D(1, 0, 1)
	p0 := Add(Mul(Pow(x, 2), d), x)
	p1 := Bracket(d, p0)
	p2 := Bracket(d, p1)
	p3 := Bracket(p2, x)
	if !Equal(p1, Add(Scale(r(2, 1), Mul(x, d)), Const(1, 0, 1))) || !Equal(p2, Scale(r(2, 1), d)) ||
		!Equal(p3, Const(1, 0, 2)) {
		t.Errorf("descent: %v, %v, %v", p1, p2, p3)
	}
	t.Logf("descent: %v -> %v -> %v -> %v", p0, p1, p2, p3)
}

func TestSymbols(t *testing.T) {
	x, d := X(1, 0, 1), D(1, 0, 1)
	e := Add(Mul(x, Pow(d, 2)), Mul(Pow(x, 3), d))
	if e.Order() != 2 || e.BernsteinDegree() != 4 {
		t.Errorf("order %d, Bernstein degree %d", e.Order(), e.BernsteinDegree())
	}
	if !Equal(e.Symbol(false), Mul(x, Pow(d, 2))) || !Equal(e.Symbol(true), Mul(Pow(x, 3), d)) {
		t.Errorf("symbols %v and %v", e.Symbol(false), e.Symbol(true))
	}
}

func TestBernsteinDimension(t *testing.T) {
	if CountBernstein(2, 2) != 15 {
		t.Errorf("dim B_2 for n = 2 is %d", CountBernstein(2, 2))
	}
	for n := 1; n <= 3; n++ {
		for m := 0; m <= 5; m++ {
			if got, want := CountBernstein(n, m), binom(m+2*n, 2*n).Int64(); int64(got) != want {
				t.Errorf("n=%d m=%d: %d monomials, binomial %d", n, m, got, want)
			}
		}
	}
}

// In characteristic p the elements x^p and d^p are central, and d^p acts as 0 on k[x].
func TestCharacteristicP(t *testing.T) {
	for _, p := range []int64{2, 3, 5, 7} {
		x, d := X(1, p, 1), D(1, p, 1)
		xp, dp := Pow(x, int(p)), Pow(d, int(p))
		for _, g := range []Elem{x, d} {
			if !Bracket(xp, g).IsZero() || !Bracket(dp, g).IsZero() {
				t.Errorf("p=%d: x^p or d^p is not central", p)
			}
		}
		for k := 0; k < 20; k++ {
			if !Apply(dp, NewPoly(p, r(1, 1), []int{k})).IsZero() {
				t.Errorf("p=%d: d^p x^%d is not 0", p, k)
			}
		}
		// d^(p-1) is not 0 as an operator: it sends x^(p-1) to (p-1)!, which is -1 mod p
		if c := Apply(Pow(d, int(p-1)), NewPoly(p, r(1, 1), []int{int(p - 1)})).Coeff([]int{0}); c.Cmp(r(p-1, 1)) != 0 {
			t.Errorf("p=%d: d^(p-1) x^(p-1) = %v", p, c)
		}
	}
	// in characteristic 0, d^5 is not 0: it sends x^5 to 120
	if c := Apply(Pow(D(1, 0, 1), 5), NewPoly(0, r(1, 1), []int{5})).Coeff([]int{0}); c.Cmp(r(120, 1)) != 0 {
		t.Errorf("d^5 x^5 = %v", c)
	}
}

// The left ideal of Section 1.7: d^2 and x d - 1 kill x.
func TestAnnihilator(t *testing.T) {
	x, d := X(1, 0, 1), D(1, 0, 1)
	px := NewPoly(0, r(1, 1), []int{1})
	if !Apply(Pow(d, 2), px).IsZero() || !Apply(Sub(Mul(x, d), Const(1, 0, 1)), px).IsZero() {
		t.Errorf("d^2 or x d - 1 does not kill x")
	}
	// x d - 1 does not kill 1 and d^2 does not kill x^2
	if Apply(Sub(Mul(x, d), Const(1, 0, 1)), NewPoly(0, r(1, 1), []int{0})).IsZero() {
		t.Errorf("x d - 1 kills 1")
	}
	if Apply(Pow(d, 2), NewPoly(0, r(1, 1), []int{2})).IsZero() {
		t.Errorf("d^2 kills x^2")
	}
}

// The maps of Exercises 7 and 8 respect the relation: [-x, d] = 1 and [d + f(x), x] = 1.
func TestAutomorphisms(t *testing.T) {
	for _, p := range []int64{0, 3} {
		x, d := X(1, p, 1), D(1, p, 1)
		if !Equal(Bracket(d, x), Const(1, p, 1)) || !Equal(Bracket(Scale(r(-1, 1), x), d), Const(1, p, 1)) {
			t.Errorf("p=%d: the rotation does not respect the relation", p)
		}
		f := Add(Pow(x, 3), Scale(r(2, 1), x))
		if !Equal(Bracket(Add(d, f), x), Const(1, p, 1)) {
			t.Errorf("p=%d: d + f(x) does not respect the relation", p)
		}
	}
}

func TestAlpoege(t *testing.T) {
	f := Alpoege()
	for i, want := range []int{7, 6, 4} {
		if Degree(f[i]) != want {
			t.Errorf("deg F%d = %d", i+1, Degree(f[i]))
		}
	}
	det := Det3(Jacobian(f))
	if !IsZeroP3(Plus(det, C3(2, 1))) {
		t.Errorf("det J = %v, not -2", det)
	}
	pts := [][3]*big.Rat{{r(0, 1), r(0, 1), r(-1, 4)}, {r(1, 1), r(-3, 2), r(13, 2)}, {r(-1, 1), r(3, 2), r(13, 2)}}
	for _, q := range pts {
		for i, want := range []*big.Rat{r(-1, 4), r(0, 1), r(0, 1)} {
			if got := Eval(f[i], q); got.Cmp(want) != 0 {
				t.Errorf("F%d%v = %v", i+1, q, got)
			}
		}
	}
	// D_i(F_j) = 1 for i = j and 0 otherwise
	k := Dual(f, r(-2, 1))
	var co [3][3]P3 // co[i] is the vector of coefficients of D_i
	for i := 0; i < 3; i++ {
		for l := 0; l < 3; l++ {
			co[i][l] = k[l][i]
		}
	}
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			want := C3(0, 1)
			if i == j {
				want = C3(1, 1)
			}
			if !IsZeroP3(Plus(ApplyDer(co[i], f[j]), Neg(want))) {
				t.Errorf("D_%d(F_%d) is not %v", i+1, j+1, want)
			}
		}
	}
	// [D_i, D_j] = 0: its value on x_l is D_i(K[l][j]) - D_j(K[l][i])
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			for l := 0; l < 3; l++ {
				if !IsZeroP3(Plus(ApplyDer(co[i], co[j][l]), Neg(ApplyDer(co[j], co[i][l])))) {
					t.Errorf("[D_%d, D_%d](x_%d) is not 0", i+1, j+1, l+1)
				}
			}
		}
	}
}

// The Jacobian matrix at the point (0, 0, -1/4), for the hand check of Section 1.8.
func TestJacobianAtPoint(t *testing.T) {
	j := Jacobian(Alpoege())
	q := [3]*big.Rat{r(0, 1), r(0, 1), r(-1, 4)}
	var m [3][3]*big.Rat
	for a := 0; a < 3; a++ {
		for b := 0; b < 3; b++ {
			m[a][b] = Eval(j[a][b], q)
		}
	}
	want := [3][3]*big.Rat{{r(0, 1), r(0, 1), r(1, 1)}, {r(-3, 4), r(1, 1), r(0, 1)}, {r(2, 1), r(0, 1), r(0, 1)}}
	for a := 0; a < 3; a++ {
		for b := 0; b < 3; b++ {
			if m[a][b].Cmp(want[a][b]) != 0 {
				t.Errorf("J[%d][%d] at the point = %v", a, b, m[a][b])
			}
		}
	}
	t.Logf("J(0,0,-1/4) = %v", m)
}

// The identities of the hand check of Section 1.8, with u = 1 + xy and g = 2 - 3xy - x^2 z:
// F3 = x g, x F2 = 4u + 2 - 3 g u^2, x^2 F1 = u^2 + u - g u^3.
func TestAlpoegeIdentities(t *testing.T) {
	f := Alpoege()
	x, y, z := V3(0), V3(1), V3(2)
	u := Plus(C3(1, 1), Times(x, y))
	g := Plus(C3(2, 1), Times(C3(-3, 1), x, y), Neg(Times(x, x, z)))
	checks := []struct {
		name string
		lhs  P3
		rhs  P3
	}{
		{"F3", f[2], Times(x, g)},
		{"x F2", Times(x, f[1]), Plus(Times(C3(4, 1), u), C3(2, 1), Times(C3(-3, 1), g, u, u))},
		{"x^2 F1", Times(x, x, f[0]), Plus(Times(u, u), u, Neg(Times(g, u, u, u)))},
	}
	for _, c := range checks {
		if !IsZeroP3(Plus(c.lhs, Neg(c.rhs))) {
			t.Errorf("the identity for %s fails", c.name)
		}
	}
}
