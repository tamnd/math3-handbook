package dioph

import (
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

func ints(v []*big.Int) []int64 {
	out := make([]int64, len(v))
	for i, z := range v {
		out[i] = z.Int64()
	}
	return out
}

func TestPell(t *testing.T) {
	for a := int64(2); a <= 20; a++ {
		if err := CheckPell(a, 50); err != nil {
			t.Fatal(err)
		}
	}
	x, y := Pell(2, 6)
	if !slices.Equal(ints(x), []int64{1, 2, 7, 26, 97, 362, 1351}) ||
		!slices.Equal(ints(y), []int64{0, 1, 4, 15, 56, 209, 780}) {
		t.Errorf("Pell(2): %v %v", x, y)
	}
	// a = 2: the steps of the unit 2 + √3 on x^2 - 3y^2 = 1, and y_n for the growth figure
	_, y4 := Pell(4, 6)
	if y4[5].Int64() != 3905 {
		t.Errorf("y_5(4) = %v", y4[5])
	}
	_, y10 := Pell(10, 20)
	t.Logf("y_20(10) has %d digits, (2a)^19 = 20^19", len(y10[20].String()))
	// residues of x_n(2) modulo 26 = x_3(2): the step-down figure
	if !slices.Equal(Residues(2, 26, 12), []int64{1, 2, 7, 0, 19, 24, 25, 24, 19, 0, 7, 2}) {
		t.Errorf("residues modulo 26: %v", Residues(2, 26, 12))
	}
	x12, _ := Pell(2, 12)
	if !slices.Equal(StepDown(x12, 3, 2), []int{2, 10}) || !slices.Equal(StepDown(x12, 3, 3), []int{3, 9}) {
		t.Errorf("step-down modulo 26: %v", StepDown(x12, 3, 2))
	}
	// a = 3 and a = 8 agree modulo 5: the same residues, of period 6
	r3 := Residues(3, 5, 24)
	if !slices.Equal(r3, Residues(8, 5, 24)) || !slices.Equal(r3[:6], []int64{1, 3, 2, 4, 2, 3}) || !slices.Equal(r3[:18], r3[6:]) {
		t.Errorf("x_n(3) mod 5: %v", r3)
	}
	// x_n(2) modulo x_2(2) = 7: period 8 = 4 * 2
	r2 := Residues(2, 7, 24)
	if !slices.Equal(r2[:8], []int64{1, 2, 0, 5, 6, 5, 0, 2}) || !slices.Equal(r2[:16], r2[8:]) {
		t.Errorf("x_n(2) mod 7: %v", r2)
	}
}

func TestShift(t *testing.T) {
	for a := int64(2); a <= 10; a++ {
		for c := int64(1); c <= 10; c++ {
			xa, ya := Pell(a, 20)
			xb, yb := Pell(a+c, 20)
			for k := 0; k <= 20; k++ {
				if !congruent(xa[k], xb[k], bi(c)) || !congruent(ya[k], yb[k], bi(c)) {
					t.Fatalf("a=%d c=%d k=%d: not congruent", a, c, k)
				}
				if xb[k].Cmp(xa[k]) < 0 || yb[k].Cmp(ya[k]) < 0 {
					t.Fatalf("a=%d c=%d k=%d: not monotone in a", a, c, k)
				}
			}
		}
	}
}

func TestPellWitness(t *testing.T) {
	for a := int64(2); a <= 5; a++ {
		for k := 1; k <= 3; k++ {
			w := PellWitness(a, k)
			if !w.Holds() {
				t.Fatalf("a=%d k=%d: the system fails", a, k)
			}
			if a == 2 && k == 2 {
				if w.Y.Int64() != 4 || w.X.Int64() != 7 || w.N != 16 {
					t.Errorf("a=2 k=2: %v %v %d", w.X, w.Y, w.N)
				}
				t.Logf("a=2 k=2: u = %v (%d digits), v = %v, b = %v (%d digits), s has %d digits",
					w.U, len(w.U.String()), w.V, w.B, len(w.B.String()), len(w.S.String()))
			}
		}
	}
	// a changed k breaks the system
	w := PellWitness(2, 2)
	w.K = 1
	w.E = sub(w.Y, bi(1))
	if w.Holds() {
		t.Error("k = 1 should fail")
	}
}

func TestPow(t *testing.T) {
	for n := int64(1); n <= 8; n++ {
		for k := 1; k <= 8; k++ {
			w := PowWitness(n, k)
			if !w.Holds() || w.M.Cmp(pow(bi(n), k)) != 0 {
				t.Fatalf("n=%d k=%d: the system fails", n, k)
			}
			// m is the remainder of x - y (a - n) modulo M
			if mod(sub(w.X, mul(w.Y, sub(w.A, bi(n)))), w.Mm).Cmp(w.M) != 0 {
				t.Fatalf("n=%d k=%d: remainder", n, k)
			}
		}
	}
	w := PowWitness(2, 3)
	if w.Z.Int64() != 204 || w.A.Int64() != 209 || w.Mm.Int64() != 831 || w.X.Int64() != 36516689 || w.Y.Int64() != 174723 || w.G.Int64() != 420 {
		t.Errorf("2^3: z=%v a=%v M=%v", w.Z, w.A, w.Mm)
	}
	t.Logf("2^3: x=%v y=%v f=%v g=%v h=%v", w.X, w.Y, w.F, w.G, w.H)
}

func TestBinomialFactorialProduct(t *testing.T) {
	for n := 0; n <= 20; n++ {
		for k := 0; k <= n+2; k++ {
			if Binomial(n, k).Cmp(new(big.Int).Binomial(int64(n), int64(k))) != 0 {
				t.Fatalf("C(%d, %d)", n, k)
			}
		}
	}
	for x := 0; x <= 12; x++ {
		if Factorial(x).Cmp(new(big.Int).MulRange(1, int64(x))) != 0 {
			t.Fatalf("%d!", x)
		}
	}
	for a := int64(0); a <= 6; a++ {
		for b := int64(1); b <= 6; b++ {
			for y := 0; y <= 6; y++ {
				want := bi(1)
				for k := 1; k <= y; k++ {
					want = mul(want, bi(a+b*int64(k)))
				}
				if Product(a, b, y).Cmp(want) != 0 {
					t.Fatalf("product a=%d b=%d y=%d", a, b, y)
				}
			}
		}
	}
	if Binomial(4, 2).Int64() != 6 {
		t.Error("C(4, 2)")
	}
}

func TestPack(t *testing.T) {
	p := Pack(6, []int64{1, 4, 9})
	if !slices.Equal(ints(p.Moduli), []int64{7, 13, 19}) || p.C.Int64() != 288 || p.E.Int64() != 1681 {
		t.Fatalf("toy packing: %v %v %v", p.Moduli, p.C, p.E)
	}
	m := add(bi(1), mul(p.C, bi(6)))
	if m.Int64() != 1729 || !congruent(p.E, mul(p.C, p.C), m) {
		t.Error("1 + 6c = 1729 and e ≡ c^2")
	}
	for k, mk := range p.Moduli {
		if mod(p.C, mk).Int64() != int64(k+1) {
			t.Errorf("c mod %v", mk)
		}
	}
	// t = Q! with Q = y: every prime p of 1 + kt has c ≡ k and e ≡ w_k mod p
	for y := 1; y <= 5; y++ {
		tt := new(big.Int).MulRange(1, int64(y)).Int64()
		w := make([]int64, y)
		for k := range w {
			w[k] = int64((7*k + 3) % (y + 2))
		}
		p := Pack(tt, w)
		for k, mk := range p.Moduli {
			v := mk.Int64()
			for q := int64(2); q <= v; q++ {
				if v%q == 0 && big.NewInt(q).ProbablyPrime(10) {
					if mod(p.C, bi(q)).Int64() != int64(k+1)%q || mod(p.E, bi(q)).Int64() != w[k]%q {
						t.Fatalf("y=%d k=%d prime %d", y, k+1, q)
					}
				}
			}
		}
	}
}

func TestSearch(t *testing.T) {
	var comp, non []int
	for a := 0; a <= 30; a++ {
		r := 0
		for r*r < a {
			r++
		}
		if r*r != a {
			non = append(non, a)
		}
		for d := 2; d < a; d++ {
			if a%d == 0 {
				comp = append(comp, a)
				break
			}
		}
	}
	if got := Search(Composites, 30); !slices.Equal(got, comp) {
		t.Errorf("composites: %v", got)
	}
	if got := Search(NonSquares, 30); !slices.Equal(got, non) {
		t.Errorf("non-squares: %v", got)
	}
	t.Logf("composites up to 30: %d, non-squares up to 30: %d", len(comp), len(non))
}

func TestLucas(t *testing.T) {
	for a := int64(0); a <= 64; a++ {
		for b := int64(0); b <= 64; b++ {
			if Masked(bi(a), bi(b)) != MaskedLucas(a, b) {
				t.Fatalf("Lucas at %d, %d", a, b)
			}
		}
	}
}

func TestRegister(t *testing.T) {
	if !Normal(EvenNormal) {
		t.Fatal("EvenNormal is not in normal form")
	}
	for x := 0; x <= 12; x++ {
		a, ok := Arithmetize(EvenNormal, 1000, x)
		if ok != (x%2 == 0) {
			t.Fatalf("x=%d: halts %v", x, ok)
		}
		if !ok {
			continue
		}
		if bad := a.Check(EvenNormal, x); len(bad) > 0 {
			t.Fatalf("x=%d: %v", x, bad)
		}
		tr := regm.Trace(EvenNormal, 1000, x)
		for i, c := range a.Decode() {
			if !c.Equal(tr[i]) {
				t.Fatalf("x=%d: decode step %d: %v != %v", x, i, c, tr[i])
			}
		}
		if a.S != 3*x/2+1 {
			t.Errorf("x=%d: s = %d", x, a.S)
		}
	}
	a, _ := Arithmetize(EvenNormal, 1000, 4)
	if a.S != 7 || a.K != 5 || a.B.Int64() != 32 {
		t.Errorf("x=4: s=%d K=%d", a.S, a.K)
	}
	if !slices.Equal(a.Digits(a.R[1]), []int{4, 3, 2, 2, 1, 0, 0, 0}) {
		t.Errorf("R_1 digits: %v", a.Digits(a.R[1]))
	}
	if a.R[1].Int64() != 1116260 || !slices.Equal(a.Digits(a.Z[1]), []int{1, 1, 1, 1, 1, 0, 0, 0}) ||
		!slices.Equal(a.Digits(a.M[1]), []int{1, 0, 0, 1, 0, 0, 0, 0}) ||
		!slices.Equal(a.Digits(a.X[1]), []int{0, 1, 1, 0, 1, 0, 1, 0}) {
		t.Errorf("x=4: R_1 = %v, Z_1, M_1, X_1 = %v %v %v", a.R[1], a.Digits(a.Z[1]), a.Digits(a.M[1]), a.Digits(a.X[1]))
	}
	t.Logf("x=4: R_1 = %v, I = %v, L_1 = %v, L_4 = %v", a.R[1], a.I, a.L[1], a.L[4])
	for i := 1; i <= 4; i++ {
		t.Logf("L_%d digits %v", i, a.Digits(a.L[i]))
	}
	for _, i := range []int{1, 2, 3} {
		t.Logf("M_%d digits %v X_%d digits %v", i, a.Digits(a.M[i]), i, a.Digits(a.X[i]))
	}
	t.Logf("Z_1 digits %v Z_2 digits %v", a.Digits(a.Z[1]), a.Digits(a.Z[2]))
	// a changed digit breaks a condition
	b := *a
	b.R = slices.Clone(a.R)
	b.R[1] = add(a.R[1], pow(a.B, 3))
	if len(b.Check(EvenNormal, 4)) == 0 {
		t.Error("a wrong digit of R_1 passes")
	}
	t.Logf("wrong digit: %v", b.Check(EvenNormal, 4))
	// the programs of Chapter 1, in normal form
	for _, tc := range []struct {
		p  regm.Program
		in []int
	}{
		{regm.Add, []int{2, 3}}, {regm.Mult, []int{2, 3}}, {regm.HaltsIfEven, []int{6}},
		{regm.Div, []int{7, 2}}, {regm.Max, []int{3, 5}},
	} {
		q := Normalize(tc.p, len(tc.in))
		a, ok := Arithmetize(q, 10000, tc.in...)
		if !ok || !Normal(q) {
			t.Fatalf("%v on %v: no halt", tc.p, tc.in)
		}
		if bad := a.Check(q, tc.in...); len(bad) > 0 {
			t.Fatalf("%v on %v: %v", tc.p, tc.in, bad)
		}
	}
}

// TestRegisterCarry checks that the bound x_j < B/2 in condition (1) of
// prop:mrdp-register is needed. EvenNormal never halts on the odd input 17,
// yet with B = 16 the numbers of the false run
// (1; 1), (2; 1), (3; 0), (1; 0), (4; 0) meet (2) to (9): in (9) the digit
// x_1 = 17 carries 1 into place 1.
func TestRegisterCarry(t *testing.T) {
	if _, ok := Arithmetize(EvenNormal, 1000, 17); ok {
		t.Fatal("EvenNormal halts on 17")
	}
	var tr []regm.Config
	for _, c := range [][2]int{{1, 1}, {2, 1}, {3, 0}, {1, 0}, {4, 0}} {
		tr = append(tr, regm.Config{L: c[0], R: []int{0, c[1], 0}})
	}
	a := FromRun(EvenNormal, tr, 4)
	if a.S != 4 || a.B.Int64() != 16 {
		t.Fatalf("s = %d, B = %v", a.S, a.B)
	}
	bad := a.Check(EvenNormal, 17)
	if !slices.Equal(bad, []string{"(1) x_1 < B/2"}) {
		t.Errorf("x = 17, B = 16: failing conditions %v, want only the bound on x_1", bad)
	}
}

// TestRegisterSmall checks the numbers of exr:mrdp-register-small: the
// program dec(1, 2) on the input 3.
func TestRegisterSmall(t *testing.T) {
	p := regm.Program{regm.D(1, 2)}
	a, ok := Arithmetize(p, 100, 3)
	if !ok || !Normal(p) {
		t.Fatal("dec(1, 2) does not reach line 2")
	}
	got := []int64{int64(a.S), int64(a.K), a.I.Int64(), a.R[1].Int64(), a.Z[1].Int64(),
		a.L[1].Int64(), a.L[2].Int64(), a.M[1].Int64(), a.X[1].Int64()}
	if !slices.Equal(got, []int64{1, 4, 17, 35, 17, 1, 16, 1, 16}) {
		t.Errorf("s, K, I, R_1, Z_1, L_1, L_2, M_1, X_1 = %v", got)
	}
	if bad := a.Check(p, 3); len(bad) > 0 {
		t.Errorf("conditions fail: %v", bad)
	}
}
