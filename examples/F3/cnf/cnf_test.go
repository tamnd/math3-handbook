package cnf

import (
	"math/big"
	"math/rand"
	"testing"
)

var (
	one   = Nat(1)
	two   = Nat(2)
	omega = Omega()
)

func random(r *rand.Rand, depth int) Ord {
	if depth == 0 || r.Intn(3) == 0 {
		return Nat(uint64(r.Intn(4)))
	}
	// pick decreasing exponents from a small pool
	var exps []Ord
	for i := 0; i < 3; i++ {
		exps = append(exps, random(r, depth-1))
	}
	var o Ord
	for len(exps) > 0 {
		best := 0
		for i := range exps {
			if Compare(exps[i], exps[best]) > 0 {
				best = i
			}
		}
		e := exps[best]
		exps = append(exps[:best], exps[best+1:]...)
		if len(o) > 0 && Compare(o[len(o)-1].Exp, e) == 0 {
			continue
		}
		o = append(o, Term{Exp: e, Coef: uint64(1 + r.Intn(3))})
	}
	return o
}

func TestSmallFacts(t *testing.T) {
	if Compare(Add(one, omega), omega) != 0 {
		t.Errorf("1 + ω = %v, want ω", Add(one, omega))
	}
	if Compare(Add(omega, one), omega) <= 0 {
		t.Errorf("ω + 1 = %v is not above ω", Add(omega, one))
	}
	if Compare(Mul(two, omega), omega) != 0 {
		t.Errorf("2·ω = %v, want ω", Mul(two, omega))
	}
	if got := Mul(omega, two).String(); got != "ω·2" {
		t.Errorf("ω·2 prints as %q", got)
	}
	// (ω+1)·2 = ω·2 + 1, not ω·2 + 2
	if got := Mul(Add(omega, one), two).String(); got != "ω·2 + 1" {
		t.Errorf("(ω+1)·2 = %s", got)
	}
	// (ω+1)² = ω² + ω + 1
	if got := PowNat(Add(omega, one), 2).String(); got != "ω^2 + ω + 1" {
		t.Errorf("(ω+1)^2 = %s", got)
	}
	x := Add(Add(Mul(OmegaPow(Add(omega, one)), two), OmegaPow(Nat(3))), Nat(5))
	if got := x.String(); got != "ω^(ω + 1)·2 + ω^3 + 5" {
		t.Errorf("got %s", got)
	}
	if !omega.IsLimit() || !Add(omega, one).IsSucc() || Nat(0).IsLimit() {
		t.Error("wrong kind")
	}
}

func TestOrderIsTotal(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 2000; i++ {
		a, b, c := random(r, 3), random(r, 3), random(r, 3)
		if !a.Valid() || !b.Valid() {
			t.Fatalf("invalid %v %v", a, b)
		}
		if Compare(a, b) != -Compare(b, a) {
			t.Fatalf("not antisymmetric: %v %v", a, b)
		}
		if (Compare(a, b) == 0) != (a.String() == b.String()) {
			t.Fatalf("equal but different: %v %v", a, b)
		}
		if Compare(a, b) < 0 && Compare(b, c) < 0 && Compare(a, c) >= 0 {
			t.Fatalf("not transitive: %v %v %v", a, b, c)
		}
	}
}

func TestLaws(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for i := 0; i < 2000; i++ {
		a, b, c := random(r, 3), random(r, 3), random(r, 3)
		if Compare(Add(Add(a, b), c), Add(a, Add(b, c))) != 0 {
			t.Fatalf("+ not associative: %v, %v, %v", a, b, c)
		}
		if Compare(Mul(Mul(a, b), c), Mul(a, Mul(b, c))) != 0 {
			t.Fatalf("· not associative: %v, %v, %v", a, b, c)
		}
		if Compare(Mul(a, Add(b, c)), Add(Mul(a, b), Mul(a, c))) != 0 {
			t.Fatalf("not left distributive: %v, %v, %v", a, b, c)
		}
		if s := Add(a, b); !s.Valid() || Compare(s, a) < 0 || (!b.IsZero() && Compare(s, a) <= 0) {
			t.Fatalf("a + b = %v is not above a = %v", s, a)
		}
		if !Mul(a, b).Valid() {
			t.Fatalf("invalid product of %v and %v", a, b)
		}
	}
}

func TestHereditary(t *testing.T) {
	for n := int64(1); n < 300; n++ {
		for b := int64(2); b < 6; b++ {
			h := Hereditary(big.NewInt(n), b)
			if !h.Valid() || Eval(h, big.NewInt(b)).Int64() != n {
				t.Fatalf("hereditary base %d of %d: %v", b, n, h)
			}
		}
	}
	if got := Hereditary(big.NewInt(35), 2).String(); got != "ω^(ω^ω + 1) + ω + 1" {
		t.Errorf("35 in hereditary base 2: %s", got)
	}
}

func TestGoodstein(t *testing.T) {
	seq := Goodstein(3, 100)
	want := []int64{3, 3, 3, 2, 1, 0}
	if len(seq) != len(want) {
		t.Fatalf("Goodstein(3) = %v", seq)
	}
	for i := range want {
		if seq[i].Int64() != want[i] {
			t.Fatalf("Goodstein(3) = %v", seq)
		}
	}
	seq = Goodstein(4, 6)
	want = []int64{4, 26, 41, 60, 83, 109}
	for i := range want {
		if seq[i].Int64() != want[i] {
			t.Fatalf("Goodstein(4) = %v", seq)
		}
	}
	// the ordinals fall
	for _, n := range []int64{3, 4, 5} {
		seq := Goodstein(n, 40)
		for i := 1; i < len(seq); i++ {
			prev := Hereditary(seq[i-1], int64(i+1))
			cur := Hereditary(seq[i], int64(i+2))
			if Compare(cur, prev) >= 0 {
				t.Fatalf("n=%d step %d: %v then %v", n, i, prev, cur)
			}
		}
	}
}
