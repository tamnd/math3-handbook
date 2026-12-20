package hier

import (
	"fmt"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F2/arith"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

func TestClassify(t *testing.T) {
	cases := []struct{ src, want string }{
		{"∃x (x < S(S(0)) ∧ x = n)", "Δ0"},
		{"∃x ∃y (x · y = n)", "Σ1"},
		{"∀x ∃y (x < y)", "Π2"},
		{"∃x ∀y (y < x ∨ y = x)", "Σ2"},
		{"∃x ∃y ∀z ∀w ∃u (x + z = u · w)", "Σ3"},
		{"∀x ∀y (x · y = n → (x = S(0) ∨ y = S(0)))", "Π1"},
	}
	for _, c := range cases {
		l, err := Classify(arith.Lang.MustParse(c.src))
		if err != nil || l.String() != c.want {
			t.Errorf("Classify(%s) = %v, %v; want %s", c.src, l, err, c.want)
		}
	}
	if _, err := Classify(arith.Lang.MustParse("∃x (x = x) ∧ ∀y (y = y)")); err == nil {
		t.Error("a formula that is not prenex was classified")
	}
}

func prime(n int) bool { return regm.IsPrime(n) }

// Contracting a block keeps the formula true at the same n: the search over
// z ≤ π(n, n) finds a witness exactly when one exists.
func TestContract(t *testing.T) {
	ex := arith.Lang.MustParse("∃x ∃y (x · y = n ∧ (S(0) < x ∧ S(0) < y))")
	all := arith.Lang.MustParse("∀x ∀y (x · y = n → (x = S(0) ∨ y = S(0)))")
	ce, err1 := Contract(ex, "z")
	ca, err2 := Contract(all, "z")
	if err1 != nil || err2 != nil {
		t.Fatal(err1, err2)
	}
	for _, f := range []*struct{ f, want string }{{ce.String(), "Σ1"}, {ca.String(), "Π1"}} {
		l, err := Classify(arith.Lang.MustParse(f.f))
		if err != nil || l.String() != f.want {
			t.Fatalf("contracted %s is %v, %v", f.f, l, err)
		}
	}
	for n := 0; n < 10; n++ {
		m := regm.Pair(n, n)
		found, every := false, true
		for z := 0; z <= m; z++ {
			s := map[string]uint64{"n": uint64(n), "z": uint64(z)}
			a, _ := arith.Sat(ce.A, s)
			b, _ := arith.Sat(ca.A, s)
			found = found || a
			every = every && b
		}
		composite := n > 3 && !prime(n)
		if found != composite || every != (n == 1 || prime(n)) {
			t.Fatalf("n = %d: found %v, every %v", n, found, every)
		}
	}
	t.Log("contracted Σ1:", ce)
}

func TestOracleNextIn(t *testing.T) {
	r := Run(NextIn, prime, 1000, 8)
	var qs []string
	for _, q := range r.Queries {
		qs = append(qs, fmt.Sprintf("%d:%v@%d", q.X, q.In, q.Step))
	}
	t.Logf("NextIn(8) with the primes: out %d, steps %d, queries %s", r.Out, r.Steps, strings.Join(qs, " "))
	if !r.Halted || r.Out != 11 || len(r.Queries) != 4 || r.Steps != 44 {
		t.Fatalf("NextIn(8) = %+v", r)
	}
	if r := Run(NextIn, prime, 1000, 14); r.Out != 17 || len(r.Queries) != 4 {
		t.Fatalf("NextIn(14) = %+v", r)
	}
	for x := 0; x < 30; x++ {
		r := Run(NextIn, prime, 10000, x)
		y := x
		for !prime(y) {
			y++
		}
		if !r.Halted || r.Out != y {
			t.Fatalf("NextIn(%d) = %+v, want %d", x, r, y)
		}
	}
}

// The program of exr:ahier-both outputs 1 when x and x + 1 are in the oracle set.
func TestBoth(t *testing.T) {
	both := MustParse("1 ask(1, 6)\n2 inc(1)\n3 ask(1, 6)\n4 inc(0)\n5 halt\n6 halt")
	for x := 0; x < 40; x++ {
		r := Run(both, prime, 100, x)
		want := 0
		if prime(x) && prime(x+1) {
			want = 1
		}
		if !r.Halted || r.Out != want {
			t.Fatalf("both(%d) = %+v", x, r)
		}
	}
}

// With the empty oracle a program and Plain(program) run alike.
func TestPlain(t *testing.T) {
	none := func(int) bool { return false }
	asks := 0
	for e := 0; e < 20000; e++ {
		p := ProgramOf(e)
		if Code(p) != e {
			t.Fatalf("Code(ProgramOf(%d)) = %d", e, Code(p))
		}
		for x := 0; x < 3; x++ {
			a := Run(p, none, 300, x)
			b := regm.Run(Plain(p), 300, x)
			if a.Halted != b.Halted || a.Steps != b.Steps || a.Out != b.Out {
				t.Fatalf("e = %d, x = %d: %+v vs %+v", e, x, a, b)
			}
			asks += len(a.Queries)
		}
	}
	t.Logf("20000 oracle programs on 3 inputs: %d questions, all runs agree", asks)
}

func TestGuessK(t *testing.T) {
	for s := 0; s < 50; s++ {
		if GuessK(22, s) != 0 || GuessK(2, s) != min(s, 1) {
			t.Fatalf("stage %d: %d %d", s, GuessK(2, s), GuessK(22, s))
		}
	}
	var ks []KStat
	for _, s := range []int{1000, 10000, 100000} {
		k := KStats(500, s)
		t.Logf("%+v", k)
		ks = append(ks, k)
	}
	if ks[1] != (KStat{500, 10000, 450, 418, 749, 374}) {
		t.Fatalf("%+v", ks[1])
	}
	for _, k := range ks {
		k.S = ks[0].S
		if k != ks[0] {
			t.Fatal("a change after stage 1000")
		}
	}
	t.Logf("P_374 = %v", strings.ReplaceAll(regm.ProgramOf(374).String(), "\n", "; "))
}

var countdown, three = CountDown, Three

func TestGuessTot(t *testing.T) {
	for x := 0; x < 40; x++ {
		r := regm.Run(three, 1000, x)
		if x < 3 && (!r.Halted || r.Steps != x+1) || x >= 3 && r.Halted {
			t.Fatalf("Three on %d: %+v", x, r)
		}
		if c := regm.Run(countdown, 1000, x); !c.Halted || c.Steps != 2*x+1 {
			t.Fatalf("CountDown on %d: %+v", x, c)
		}
	}
	for _, p := range []regm.Program{countdown, three} {
		var g, l []string
		for s := 0; s <= 20; s++ {
			g = append(g, fmt.Sprint(GuessTot(p, s)))
			l = append(l, fmt.Sprint(Length(p, s)))
		}
		t.Logf("%v: lengths %s; guesses %s; changes to 20: %d", p,
			strings.Join(l, " "), strings.Join(g, ""), Changes(func(s int) int { return GuessTot(p, s) }, 20))
	}
	for s := 4; s <= 60; s++ {
		if GuessTot(three, s) != 0 {
			t.Fatal("three")
		}
	}
	ones := 0
	for s := 0; s <= 60; s++ {
		ones += GuessTot(countdown, s)
	}
	t.Logf("countdown: %d expansionary stages up to 60", ones)
	gc := func(s int) int { return GuessTot(countdown, s) }
	g3 := func(s int) int { return GuessTot(three, s) }
	ones3 := 0
	for s := 0; s <= 20; s++ {
		ones3 += g3(s)
	}
	if Changes(gc, 60) != 60 || Changes(g3, 20) != 2 || ones3 != 3 {
		t.Fatal("changes")
	}
	if regm.ProgramCode(countdown) != 1298 || ones != 30 {
		t.Fatal("countdown")
	}
}
