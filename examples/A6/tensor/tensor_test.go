package tensor

import (
	"fmt"
	"math"
	"testing"

	a2 "github.com/tamnd/math3-handbook/examples/A2/tensor"
	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

func groups(a, b []int64) string {
	return fmt.Sprint(TensorGroups(a, b))
}

func TestCyclic(t *testing.T) {
	for m := int64(1); m <= 30; m++ {
		for n := int64(1); n <= 30; n++ {
			d := TensorGroups([]int64{m}, []int64{n})
			if Order(d).Int64() != gcd(m, n) {
				t.Errorf("Z/%d (x) Z/%d: %v", m, n, d)
			}
		}
	}
	if g := groups([]int64{4}, []int64{6}); g != "[2]" {
		t.Errorf("Z/4 (x) Z/6 = %s", g)
	}
}

func TestGroups(t *testing.T) {
	cases := []struct {
		a, b []int64
		want string
	}{
		{[]int64{2, 12}, []int64{6, 18}, "[2 2 6 6]"},
		{[]int64{4, 4}, []int64{2, 8}, "[2 2 4 4]"},
		{[]int64{3, 9}, []int64{9}, "[3 9]"},
		{[]int64{5}, []int64{7}, "[]"},
		// Sections 5.3 and 5.4: the worked example, chk:tnsm-over-z and the presentation example.
		{[]int64{2, 12}, []int64{4, 18}, "[2 2 2 12]"},
		{[]int64{6}, []int64{15}, "[3]"},
		{[]int64{2, 4}, []int64{6}, "[2 2]"},
		{[]int64{2, 10}, []int64{2}, "[2 2]"},
		{[]int64{2, 10}, []int64{5}, "[5]"},
		{[]int64{4}, []int64{9}, "[]"},
	}
	for _, c := range cases {
		if g := groups(c.a, c.b); g != c.want {
			t.Errorf("%v (x) %v = %s, want %s", c.a, c.b, g, c.want)
		}
	}
}

func TestFieldFactors(t *testing.T) {
	cases := []struct {
		name string
		f, g []int64
		want string
	}{
		{"Q(sqrt 2) (x) Q(sqrt 2)", []int64{-2, 0, 1}, []int64{-2, 0, 1}, "[2 2]"},
		{"Q(i) (x) Q(i)", []int64{1, 0, 1}, []int64{1, 0, 1}, "[2 2]"},
		{"Q(sqrt 2) (x) Q(sqrt 3)", []int64{-2, 0, 1}, []int64{-3, 0, 1}, "[4]"},
		{"Q(cbrt 2) (x) Q(cbrt 2)", []int64{-2, 0, 0, 1}, []int64{-2, 0, 0, 1}, "[3 6]"},
		{"Q(2^(1/4)) (x) Q(2^(1/4))", []int64{-2, 0, 0, 0, 1}, []int64{-2, 0, 0, 0, 1}, "[4 4 8]"},
		{"Q(zeta_5) (x) Q(zeta_5)", []int64{1, 1, 1, 1, 1}, []int64{1, 1, 1, 1, 1}, "[4 4 4 4]"},
	}
	for _, c := range cases {
		fs, s, err := FieldFactors(c.f, c.g)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if d := fmt.Sprint(Degrees(fs)); d != c.want {
			t.Errorf("%s: degrees %s, want %s", c.name, d, c.want)
		}
		t.Logf("%s: s = %d, factors %v", c.name, s, fs)
	}
}

func polyString(p smith.Poly) string { return smith.QX{}.String(p) }

// The polynomials h of Section 5.7, exactly.
func TestNorm(t *testing.T) {
	cases := []struct {
		f, g []int64
		s    int64
		want []int64 // constant term first
	}{
		{[]int64{-2, 0, 1}, []int64{-2, 0, 1}, 1, []int64{0, 0, -8, 0, 1}},
		{[]int64{-2, 0, 1}, []int64{-2, 0, 1}, 2, []int64{36, 0, -20, 0, 1}},
		{[]int64{-2, 0, 0, 1}, []int64{-2, 0, 0, 1}, 2, []int64{-5832, 0, 0, 108, 0, 0, -54, 0, 0, 1}},
		{[]int64{-2, 0, 1}, []int64{-3, 0, 1}, 1, []int64{1, 0, -10, 0, 1}},
	}
	for _, c := range cases {
		h := Norm(c.f, c.g, c.s)
		if !(smith.QX{}).Equal(h, smith.P(c.want...)) {
			t.Errorf("Norm(%v, %v, %d) = %s", c.f, c.g, c.s, polyString(h))
		}
	}
	// For f = g = x^3 - 2, s = 1 gives (t^3 - 16)(t^3 + 2)^2, which has repeated roots.
	h := Norm([]int64{-2, 0, 0, 1}, []int64{-2, 0, 0, 1}, 1)
	want := qx.Mul(smith.P(-16, 0, 0, 1), qx.Mul(smith.P(2, 0, 0, 1), smith.P(2, 0, 0, 1)))
	if !qx.Equal(h, want) {
		t.Errorf("x^3 - 2, s = 1: %s", polyString(h))
	}
}

func TestFactorsExact(t *testing.T) {
	cases := []struct {
		f    []int64
		want []smith.Poly
	}{
		{[]int64{-2, 0, 0, 1}, []smith.Poly{smith.P(-54, 0, 0, 1), smith.P(108, 0, 0, 0, 0, 0, 1)}},
		{[]int64{-2, 0, 0, 0, 1}, []smith.Poly{smith.P(-162, 0, 0, 0, 1), smith.P(-2, 0, 0, 0, 1), smith.P(2500, 0, 0, 0, 28, 0, 0, 0, 1)}},
	}
	for _, c := range cases {
		fs, s, err := FieldFactors(c.f, c.f)
		if err != nil || s != 2 || len(fs) != len(c.want) {
			t.Fatalf("%v: s = %d, %v, %v", c.f, s, fs, err)
		}
		for _, w := range c.want {
			found := false
			for _, p := range fs {
				if qx.Equal(p, w) {
					found = true
				}
			}
			if !found {
				t.Errorf("%v: factor %s missing", c.f, polyString(w))
			}
		}
	}
}

func TestCC(t *testing.T) {
	one := CC{1, 0, 0, 0}
	e := CC{0.5, 0, 0, 0.5}  // (1 (x) 1 + i (x) i) / 2
	f := CC{0.5, 0, 0, -0.5} // (1 (x) 1 - i (x) i) / 2
	near := func(u, v CC) bool {
		for k := range u {
			if math.Abs(u[k]-v[k]) > 1e-12 {
				return false
			}
		}
		return true
	}
	if !near(MulCC(e, e), e) || !near(MulCC(f, f), f) || !near(MulCC(e, f), CC{}) {
		t.Errorf("idempotents: e^2 = %v, f^2 = %v, ef = %v", MulCC(e, e), MulCC(f, f), MulCC(e, f))
	}
	var s CC
	for k := range s {
		s[k] = e[k] + f[k]
	}
	if !near(s, one) {
		t.Errorf("e + f = %v", s)
	}
	// (i (x) 1)(1 (x) 1 + i (x) i) = i (x) 1 - 1 (x) i, so i (x) 1 and 1 (x) i
	// are opposite on e and agree on f: e goes to the factor where
	// a (x) b acts as a conj(b), and f to the factor where it acts as ab.
	i1, j1 := CC{0, 1, 0, 0}, CC{0, 0, 1, 0}
	if !near(MulCC(i1, f), MulCC(j1, f)) {
		t.Errorf("(i (x) 1) f != (1 (x) i) f")
	}
	neg := MulCC(j1, e)
	for k := range neg {
		neg[k] = -neg[k]
	}
	if !near(MulCC(i1, e), neg) {
		t.Errorf("(i (x) 1) e != -(1 (x) i) e")
	}
}

func TestZiModP(t *testing.T) {
	want := map[int64]int{2: 1, 3: 0, 5: 2, 7: 0, 13: 2}
	for p, n := range want {
		if r := SquareRootsOfMinusOne(p); len(r) != n {
			t.Errorf("p = %d: roots %v", p, r)
		}
	}
	// For p = 2, x^2 + 1 = (x + 1)^2, so x + 1 is nilpotent in F_2[x]/(x^2 + 1).
	if r := SquareRootsOfMinusOne(2); r[0] != 1 {
		t.Errorf("p = 2: %v", r)
	}
}

// The Kronecker product sends E_ij (x) E_kl to the matrix unit at
// ((i, k), (j, l)), and it is multiplicative: (A (x) B)(C (x) D) = AC (x) BD.
func TestMatrixAlgebras(t *testing.T) {
	m, n := 2, 3
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			for k := 0; k < n; k++ {
				for l := 0; l < n; l++ {
					K := a2.Kron(MatrixUnit(m, i, j), MatrixUnit(n, k, l))
					U := MatrixUnit(m*n, i*n+k, j*n+l)
					for r := range K {
						for c := range K[r] {
							if K[r][c] != U[r][c] {
								t.Fatalf("E_%d%d (x) E_%d%d", i, j, k, l)
							}
						}
					}
				}
			}
		}
	}
	A := a2.Matrix{{1, 2}, {3, 4}}
	B := a2.Matrix{{0, 1}, {1, 1}}
	C := a2.Matrix{{2, 0}, {1, 1}}
	D := a2.Matrix{{1, -1}, {0, 2}}
	lhs, _ := a2.Mul(a2.Kron(A, B), a2.Kron(C, D))
	ac, _ := a2.Mul(A, C)
	bd, _ := a2.Mul(B, D)
	rhs := a2.Kron(ac, bd)
	for r := range lhs {
		for c := range lhs[r] {
			if lhs[r][c] != rhs[r][c] {
				t.Fatalf("mixed product fails at (%d, %d)", r, c)
			}
		}
	}
}

// TestExercises checks the numbers in the exercises and solutions of the chapter.
func TestExercises(t *testing.T) {
	// exr:tnsm-cyclic-pairs and exr:tnsm-groups-two.
	for _, c := range []struct {
		a, b []int64
		want string
	}{
		{[]int64{8}, []int64{12}, "[4]"},
		{[]int64{9}, []int64{10}, "[]"},
		{[]int64{15}, []int64{25}, "[5]"},
		{[]int64{6, 36}, []int64{4, 24}, "[2 2 12 12]"},
	} {
		if g := groups(c.a, c.b); g != c.want {
			t.Errorf("%v (x) %v = %s, want %s", c.a, c.b, g, c.want)
		}
	}
	if o := Order(TensorGroups([]int64{6, 36}, []int64{4, 24})).Int64(); o != 576 {
		t.Errorf("order %d, want 576", o)
	}
	// exr:tnsm-compute.
	for _, c := range []struct {
		name string
		f, g []int64
		want string
	}{
		{"Q(2^(1/4)) (x) Q(2^(1/4))", []int64{-2, 0, 0, 0, 1}, []int64{-2, 0, 0, 0, 1}, "[4 4 8]"},
		{"Q(zeta_8) (x) Q(zeta_8)", []int64{1, 0, 0, 0, 1}, []int64{1, 0, 0, 0, 1}, "[4 4 4 4]"},
		{"Q(cbrt 2) (x) Q(sqrt -3)", []int64{-2, 0, 0, 1}, []int64{3, 0, 1}, "[6]"},
		{"Q(i) (x) Q(2^(1/4))", []int64{1, 0, 1}, []int64{-2, 0, 0, 0, 1}, "[8]"},
		{"Q(i) (x) Q(sqrt 2)", []int64{1, 0, 1}, []int64{-2, 0, 1}, "[4]"},
	} {
		fs, s, err := FieldFactors(c.f, c.g)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if d := fmt.Sprint(Degrees(fs)); d != c.want {
			t.Errorf("%s: degrees %s, want %s", c.name, d, c.want)
		}
		for _, p := range fs {
			t.Logf("%s: s = %d, factor %s", c.name, s, polyString(p))
		}
	}
}
