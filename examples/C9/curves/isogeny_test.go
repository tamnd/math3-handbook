package curves

import "testing"

func bitsOf(s string) []byte {
	m := make([]byte, len(s))
	for i := range s {
		m[i] = s[i] - '0'
	}
	return m
}

func (E IsoCurve) f(x F2) F2 {
	F := E.F
	return F.Add(F.Mul(x, F.Add(F.Mul(x, x), E.A)), E.B)
}

func TestStep(t *testing.T) {
	E := Start(1019)
	if E.J() != (F2{A: 709}) {
		t.Fatalf("j(E0) = %v", E.J())
	}
	for _, s := range []string{"10110010", "0011001011", "111000"} {
		C := E
		for _, b := range bitsOf(s) {
			D := C.Step(1 + int(b))
			for _, r := range D.R {
				if D.f(r) != (F2{}) {
					t.Fatalf("%v is not a root", r)
				}
			}
			if D.R[0] == D.R[1] || D.R[1] == D.R[2] || D.R[0] == D.R[2] {
				t.Fatal("equal roots")
			}
			if D.Step(0).J() != C.J() { // the dual isogeny goes back
				t.Fatal("the step back does not return")
			}
			C = D
		}
	}
}

func TestSupersingularCount(t *testing.T) {
	// The number of supersingular j-invariants is [p/12] + 2 for
	// p = 11 mod 12 and [p/12] + 1 for p = 7 mod 12. The search from
	// y^2 = x^3 - x finds them all, so the graph is connected.
	for _, p := range []int64{83, 103, 107, 127, 131, 179, 227, 1019} {
		want := p/12 + 1
		if p%12 == 11 {
			want++
		}
		js, _, next := Start(p).Graph()
		if int64(len(js)) != want {
			t.Fatalf("p = %d: %d vertices, want %d", p, len(js), want)
		}
		if len(next) != len(js) {
			t.Fatal("a vertex without its steps")
		}
	}
	js, _, _ := Start(1019).Graph()
	inFp := 0
	for _, j := range js {
		if j.B == 0 {
			inFp++
		}
	}
	if inFp != 26 {
		t.Fatalf("%d of the j-invariants lie in F_p", inFp)
	}
}

func TestHash(t *testing.T) {
	E := Start(1019)
	cases := map[string]F2{"": {709, 0}, "0": {138, 0}, "1": {138, 0},
		"10110010": {348, 660}, "011": {731, 514}, "00110": {731, 514}}
	for s, j := range cases {
		if E.Hash(bitsOf(s)) != j {
			t.Fatalf("H(%s) = %v", s, E.Hash(bitsOf(s)))
		}
	}
	// The automorphism [i](x, y) = (-x, iy) of y^2 = x^3 - x maps the walk
	// of 0w to a walk that starts with the step 1 and never goes back: on
	// its curves B and the roots change sign. So H(0w) = H(1w') with w' as
	// long as w. Count how often w' is the complement of w.
	compl, all := 0, 0
	for n := 0; n <= 12; n++ {
		for w := 0; w < 1<<n; w++ {
			C, D := E.Step(1), E.Step(2)
			same := true
			for i := 0; i < n; i++ {
				bit := int(w >> i & 1)
				x0 := C.R[1+bit]
				k := 0
				for D.R[k] != E.F.Neg(x0) {
					k++
				}
				if k == 0 {
					t.Fatal("the image goes back")
				}
				same = same && k == 2-bit
				C, D = C.Step(1+bit), D.Step(k)
				if D.B != E.F.Neg(C.B) || D.A != C.A || D.R[0] != E.F.Neg(C.R[0]) {
					t.Fatal("the image is not the mirror")
				}
			}
			if C.J() != D.J() {
				t.Fatal("different j")
			}
			all++
			if same {
				compl++
			}
		}
	}
	t.Logf("w' is the complement of w for %d of %d strings", compl, all)
}
