package casimir

import (
	"maps"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func dual(t *testing.T, g Matrix) Matrix {
	t.Helper()
	q, err := Dual(g)
	if err != nil {
		t.Fatal(err)
	}
	return q
}

func wantScalar(t *testing.T, name string, c Matrix, want *big.Rat) {
	t.Helper()
	if s, ok := Scalar(c); !ok || s.Cmp(want) != 0 {
		t.Errorf("%s: the Casimir operator is not %s", name, want.RatString())
	}
}

func TestDualBasis(t *testing.T) {
	// For sl_2 and C^2 the dual basis of e, h, f is f, h/2, e.
	q := dual(t, Gram(V(1)))
	want := Matrix{{rat(0, 1), rat(0, 1), rat(1, 1)}, {rat(0, 1), rat(1, 2), rat(0, 1)}, {rat(1, 1), rat(0, 1), rat(0, 1)}}
	if !algebras.Equal(q, want) {
		t.Error("sl_2: the dual basis is wrong")
	}
	// For sl_3 and C^3 the dual vectors of H_1 and H_2 are (2H_1 + H_2)/3 and (H_1 + 2H_2)/3, and E_ij goes to E_ji.
	l := algebras.SL(3)
	q = dual(t, l.TraceGram())
	for i := range l.Basis {
		y := algebras.Zero(3, 3)
		for j, x := range l.Basis {
			scaledAdd(y, x, q[i][j])
		}
		x := l.Basis[i]
		if x[0][0].Sign() == 0 && x[1][1].Sign() == 0 {
			if !algebras.Equal(y, algebras.Transpose(x)) {
				t.Errorf("sl_3: the dual vector of basis vector %d is wrong", i)
			}
			continue
		}
		w := Matrix{{rat(1, 3), rat(0, 1), rat(0, 1)}, {rat(0, 1), rat(1, 3), rat(0, 1)}, {rat(0, 1), rat(0, 1), rat(-2, 3)}}
		if x[0][0].Sign() != 0 {
			w = Matrix{{rat(2, 3), rat(0, 1), rat(0, 1)}, {rat(0, 1), rat(-1, 3), rat(0, 1)}, {rat(0, 1), rat(0, 1), rat(-1, 3)}}
		}
		if !algebras.Equal(y, w) {
			t.Errorf("sl_3: the dual vector of basis vector %d is wrong", i)
		}
	}
	// The trace form of C^2 is degenerate on b_2.
	if _, err := Dual(algebras.B2().TraceGram()); err == nil {
		t.Error("b_2: the trace form should be degenerate")
	}
}

func TestCasimirSL2(t *testing.T) {
	two := dual(t, Gram(V(1)))
	kill := dual(t, Gram(V(2)))
	for m := int64(0); m <= 8; m++ {
		v := V(int(m))
		wantScalar(t, "form of C^2", Casimir(two, v), rat(m*(m+2), 2))
		wantScalar(t, "Killing form", Casimir(kill, v), rat(m*(m+2), 8))
		if m > 0 {
			g := Gram(v)
			wantScalar(t, "form of V(m)", Casimir(dual(t, g), v), rat(3, m+1))
			if g[0][2].Cmp(rat(m*(m+1)*(m+2), 6)) != 0 {
				t.Errorf("m = %d: tr(ef) = %s", m, g[0][2].RatString())
			}
		}
	}
}

func TestCasimirSL3(t *testing.T) {
	l := algebras.SL(3)
	q := dual(t, l.TraceGram())
	c3, ad := Natural(l), Adjoint(l)
	wantScalar(t, "C^3", Casimir(q, c3), rat(8, 3))
	wantScalar(t, "adjoint, form of C^3", Casimir(q, ad), rat(6, 1))
	wantScalar(t, "adjoint, Killing form", Casimir(dual(t, Gram(ad)), ad), rat(1, 1))
	for n := int64(2); n <= 4; n++ {
		s := algebras.SL(int(n))
		wantScalar(t, "C^n", Casimir(dual(t, s.TraceGram()), Natural(s)), rat(n*n-1, n))
	}
	// On the tensor square of C^3 the eigenvalues are 20/3 and 8/3, with eigenspaces of dimension 6 and 3.
	eigen := func(name string, m Module, want map[string]int) {
		c := Casimir(q, m)
		for s, d := range want {
			v, _ := new(big.Rat).SetString(s)
			x := algebras.Zero(len(c), len(c))
			scaledAdd(x, c, rat(1, 1))
			scaledAdd(x, algebras.Identity(len(c)), new(big.Rat).Neg(v))
			if k := len(algebras.NullSpace(x, len(c))); k != d {
				t.Errorf("%s: the eigenspace for %s has dimension %d, want %d", name, s, k, d)
			}
		}
	}
	eigen("C^3 (x) C^3", Tensor(c3, c3), map[string]int{"20/3": 6, "8/3": 3})
	eigen("C^3 (x) dual", Tensor(c3, Dualize(c3)), map[string]int{"0": 1, "6": 8})
}

func TestComplement(t *testing.T) {
	v := Tensor(V(1), V(1))
	w := [][]*big.Rat{{rat(0, 1), rat(1, 1), rat(-1, 1), rat(0, 1)}} // v_0 (x) v_1 - v_1 (x) v_0
	u, err := Complement(v, w)
	if err != nil || len(u) != 3 {
		t.Fatalf("complement: %v, dimension %d", err, len(u))
	}
	for _, x := range u { // the symmetric tensors
		if x[1].Cmp(x[2]) != 0 {
			t.Error("the complement is not the space of symmetric tensors")
		}
	}
	h, err := restrict(v[1], algebras.Transpose(u))
	if err != nil {
		t.Fatal(err)
	}
	if n := Multiplicities(h); !maps.Equal(n, map[int]int{2: 1}) {
		t.Errorf("the complement is %v, want V(2)", n)
	}
	// The line of e_1 in C^2 has no complement for b_2.
	if _, err := Complement(Natural(algebras.B2()), [][]*big.Rat{{rat(1, 1), rat(0, 1)}}); err == nil {
		t.Error("b_2: a complement was found")
	}
	// The line of e_1 is not a submodule for sl_2.
	if _, err := Complement(V(1), [][]*big.Rat{{rat(1, 1), rat(0, 1)}}); err == nil {
		t.Error("sl_2: the line of e_1 was taken for a submodule")
	}
}

func TestMultiplicities(t *testing.T) {
	cube := Tensor(Tensor(V(1), V(1)), V(1))
	if n := Multiplicities(cube[1]); !maps.Equal(n, map[int]int{3: 1, 1: 2}) {
		t.Errorf("V(1)^(x)3: %v", n)
	}
	if n := Multiplicities(Tensor(V(2), V(2))[1]); !maps.Equal(n, map[int]int{4: 1, 2: 1, 0: 1}) {
		t.Errorf("V(2) (x) V(2): %v", n)
	}
	// The adjoint module of sl_3 under the copy of sl_2 in the top left corner.
	h := algebras.SL(3).Ad(algebras.Add(algebras.Unit(3, 1, 1), algebras.Unit(3, 2, 2), -1))
	if n := Multiplicities(h); !maps.Equal(n, map[int]int{2: 1, 1: 2, 0: 1}) {
		t.Errorf("sl_3 under sl_2: %v", n)
	}
}

func TestJordanParts(t *testing.T) {
	// x = s + n of the opening, and the parts of ad x on sl_3.
	x := algebras.FromInts([][]int64{{1, 1, 1}, {0, 1, 0}, {0, 0, -2}})
	s := algebras.FromInts([][]int64{{1, 0, 1}, {0, 1, 0}, {0, 0, -2}})
	n := algebras.Unit(3, 1, 2)
	if !algebras.Equal(algebras.Add(s, n, 1), x) || !algebras.IsZero(algebras.Bracket(s, n)) {
		t.Error("x is not s + n with [s, n] = 0")
	}
	id := algebras.Identity(3)
	if !algebras.IsZero(algebras.Mul(algebras.Add(s, id, -1), algebras.Add(s, id, 2))) {
		t.Error("(s - 1)(s + 2) is not 0")
	}
	l := algebras.SL(3)
	ads, adn := l.Ad(s), l.Ad(n)
	i8 := algebras.Identity(8)
	for a, d := range map[int64]int{0: 4, 3: 2, -3: 2} {
		if k := len(algebras.NullSpace(algebras.Add(ads, i8, -a), 8)); k != d {
			t.Errorf("ad s: the eigenspace of %d has dimension %d, want %d", a, k, d)
		}
	}
	sq := algebras.Mul(adn, adn)
	if algebras.IsZero(sq) || !algebras.IsZero(algebras.Mul(sq, adn)) {
		t.Error("(ad n)^3 = 0 is not sharp")
	}
}
