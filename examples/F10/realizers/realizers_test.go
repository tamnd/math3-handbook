package realizers

import (
	"math/rand"
	"reflect"
	"testing"
)

func app(t *testing.T, a *Term, bs ...*Term) *Term {
	t.Helper()
	v, ok := App(a, bs...)
	if !ok {
		t.Fatalf("%v applied to %v has no value within the limit", a, bs)
	}
	return v
}

func norm(t *testing.T, a *Term) *Term {
	t.Helper()
	v, ok := Normal(a)
	if !ok {
		t.Fatalf("%v has no normal form within the limit", a)
	}
	return v
}

// The axioms: k a b = a, s a b has a value, s a b c = a c (b c).
func TestAxioms(t *testing.T) {
	els := []*Term{K, S, norm(t, I), norm(t, False), Ap(K, S), Ap(S, K)}
	for _, a := range els {
		for _, b := range els {
			if v := app(t, K, a, b); !Equal(v, a) {
				t.Errorf("k %v %v = %v", a, b, v)
			}
			sab := app(t, S, a, b)
			if !Equal(sab, Ap(S, a, b)) {
				t.Errorf("s %v %v is not in normal form", a, b)
			}
			for _, c := range els {
				l, okl := App(S, a, b, c)
				r, okr := App(Ap(a, c), Ap(b, c))
				if okl != okr || (okl && !Equal(l, r)) {
					t.Errorf("s %v %v %v: %v against %v", a, b, c, l, r)
				}
			}
		}
	}
}

func TestIdentityAndPartiality(t *testing.T) {
	for _, a := range []*Term{K, S, Ap(K, S)} {
		if v := app(t, I, a); !Equal(v, a) {
			t.Errorf("s k k %v = %v", a, v)
		}
	}
	omega := Ap(S, I, I)
	if _, ok := App(omega, omega); ok {
		t.Error("(s i i)(s i i) has a normal form")
	}
	if !Equal(norm(t, True), K) || Equal(norm(t, True), norm(t, False)) {
		t.Error("tt and ff")
	}
}

func TestCompleteness(t *testing.T) {
	// <x y> y x applied to one argument has a value, even if the body
	// would have none; applied to two it computes y x.
	omega := Ap(S, I, I)
	e := Lam(Ap(Var("y"), Var("x")), "x", "y")
	if _, ok := App(e, Ap(omega, omega)); ok {
		t.Error("the argument (s i i)(s i i) has no value, so neither has the application")
	}
	if _, ok := App(e, omega); !ok {
		t.Error("<x y> y x applied to one element must have a value")
	}
	if v := app(t, e, K, Ap(K, S)); !Equal(v, S) {
		t.Errorf("(<x y> y x) k (k s) = %v", v)
	}
	// <x> x x applied to s i i has no value: the body has none.
	if _, ok := App(Lam(Ap(Var("x"), Var("x")), "x"), omega); ok {
		t.Error("<x> x x on s i i")
	}
}

func TestPairsCaseNumerals(t *testing.T) {
	ff := norm(t, False)
	pr := app(t, Pair, K, S)
	if !Equal(app(t, Fst, pr), K) || !Equal(app(t, Snd, pr), S) {
		t.Error("parts of a pair")
	}
	if v := app(t, Swap, pr); !Equal(v, app(t, Pair, S, K)) {
		t.Errorf("swap = %v", v)
	}
	omega := Ap(S, I, I)
	bad := Ap(omega, omega)
	if v := norm(t, Case(True, K, bad)); !Equal(v, K) {
		t.Errorf("case tt = %v", v)
	}
	if v := norm(t, Case(False, bad, S)); !Equal(v, S) {
		t.Errorf("case ff = %v", v)
	}
	for n := 0; n < 6; n++ {
		zt := app(t, Zero, Numeral(n))
		if (n == 0) != Equal(zt, K) || (n > 0 && !Equal(zt, ff)) {
			t.Errorf("zero test of %d = %v", n, zt)
		}
		if n > 0 && !Equal(app(t, Pred, Numeral(n)), Numeral(n-1)) {
			t.Errorf("pred of %d", n)
		}
		if !Equal(app(t, Succ, Numeral(n)), Numeral(n+1)) {
			t.Errorf("succ of %d", n)
		}
		for m := 0; m < n; m++ {
			if Equal(Numeral(m), Numeral(n)) {
				t.Errorf("numerals %d and %d agree", m, n)
			}
		}
	}
}

func TestFixAndRec(t *testing.T) {
	if _, ok := Normal(Fix); !ok {
		t.Fatal("z has no value")
	}
	if _, ok := App(Fix, Pair); !ok {
		t.Error("z f must have a value")
	}
	// plus m n = Rec m (<x y> succ y) n.
	plus := Lam(Ap(Rec, Var("m"), Lam(Ap(Succ, y), "x", "y"), Var("n")), "m", "n")
	for m := 0; m < 4; m++ {
		for n := 0; n < 4; n++ {
			if v := app(t, plus, Numeral(m), Numeral(n)); !Equal(v, Numeral(m+n)) {
				t.Errorf("%d + %d gives %v", m, n, v)
			}
		}
	}
}

func TestParity(t *testing.T) {
	for n := 0; n < 8; n++ {
		v := app(t, Parity, Numeral(n))
		half := app(t, Fst, v)
		tag := app(t, Fst, app(t, Snd, v))
		wantTag := norm(t, True)
		if n%2 == 1 {
			wantTag = norm(t, False)
		}
		if !Equal(tag, wantTag) || !Equal(half, Numeral(n/2)) {
			t.Errorf("parity of %d: %v", n, v)
		}
	}
}

func TestDiagonal(t *testing.T) {
	cands := []*Term{Ap(K, True), Ap(K, False), I, Zero, Ap(S, I, I), Lam(Ap(Var("a"), Var("a"), False, True), "a")}
	for _, d := range cands {
		if Refutes(d) == "" {
			t.Errorf("no reason for %v", d)
		}
	}
	if got := Refutes(Ap(K, True)); got != "d d = tt, but d d = ff is false" {
		t.Error(got)
	}
	if got := Refutes(Ap(K, False)); got != "d d = ff, but d d is not tt" {
		t.Error(got)
	}
}

func TestPairing(t *testing.T) {
	for c := 0; c < 2000; c++ {
		m, n := Unpair(c)
		if CPair(m, n) != c {
			t.Fatalf("unpair %d", c)
		}
	}
	if Code([]int{0, 2}) != 5 || !reflect.DeepEqual(Finite(5), []int{0, 2}) {
		t.Error("codes of finite sets")
	}
}

// The worked example of Section 11.3.
func TestGraphExample(t *testing.T) {
	a := []int{CPair(1, 3), CPair(5, 7)}
	if !reflect.DeepEqual(a, []int{13, 85}) {
		t.Fatalf("codes %v", a)
	}
	if got := ApplyFin(a, Of(0, 2)); !reflect.DeepEqual(got, []int{3, 7}) {
		t.Errorf("a.{0,2} = %v", got)
	}
	if got := ApplyFin(a, Of(0)); !reflect.DeepEqual(got, []int{3}) {
		t.Errorf("a.{0} = %v", got)
	}
	if got := Below(Apply(Of(a...), []int{0, 2}), 100); !reflect.DeepEqual(got, []int{3, 7}) {
		t.Errorf("Apply and ApplyFin differ: %v", got)
	}
}

func randSet(r *rand.Rand, bound int) []int {
	var out []int
	for x := 0; x < bound; x++ {
		if r.Intn(2) == 0 {
			out = append(out, x)
		}
	}
	return out
}

func TestGraphKS(t *testing.T) {
	r := rand.New(rand.NewSource(11))
	for trial := 0; trial < 30; trial++ {
		a, b := randSet(r, 8), randSet(r, 8)
		if got := Below(Apply(Apply(GK, a), b), 40); !reflect.DeepEqual(got, Below(Of(a...), 40)) {
			t.Errorf("k.%v.%v = %v", a, b, got)
		}
	}
	for trial := 0; trial < 12; trial++ {
		a, b, c := randSet(r, 6), randSet(r, 6), randSet(r, 6)
		left := Below(Apply(Apply(Apply(GS, a), b), c), 6)
		right := ApplyFin(ApplyFin(a, Of(c...)), Of(ApplyFin(b, Of(c...))...))
		if len(right) == 0 {
			right = nil
		}
		if !reflect.DeepEqual(left, right) {
			t.Errorf("s.%v.%v.%v = %v, want %v", a, b, c, left, right)
		}
	}
}

func TestGraphFunction(t *testing.T) {
	f := func(n int) int { return 2*n + 1 }
	g := Graph(f, 6)
	for n := 0; n < 6; n++ {
		if got := Below(Apply(g, []int{n}), 20); !reflect.DeepEqual(got, []int{f(n)}) {
			t.Errorf("graph of f at {%d} = %v", n, got)
		}
	}
	if got := Below(Apply(g, []int{1, 3}), 20); !reflect.DeepEqual(got, []int{3, 7}) {
		t.Errorf("graph of f at {1, 3} = %v", got)
	}
}
