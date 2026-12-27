package fastgrowing

import (
	"fmt"
	"math"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F13/cutelim"
	om "github.com/tamnd/math3-handbook/examples/F13/omegaproofs"
	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

var (
	nat   = ordinals.Nat
	pow   = ordinals.Pow
	omega = ordinals.Omega
)

func want(t *testing.T, got any, want string) {
	t.Helper()
	if s := fmt.Sprint(got); s != want {
		t.Errorf("got %s, want %s", s, want)
	}
}

func fast(t *testing.T, a Code, n int) *big.Int {
	t.Helper()
	v, err := Fast(a, big.NewInt(int64(n)), 5000)
	if err != nil {
		t.Fatalf("F_%v(%d): %v", a, n, err)
	}
	return v
}

// The table of Section 5.3.
func TestTable(t *testing.T) {
	for k, row := range [][]int{{1, 2, 3, 4, 5, 6, 7}, {1, 3, 5, 7, 9, 11, 13}, {1, 7, 23, 63, 159, 383, 895}, {1, 2047}} {
		for n, v := range row {
			want(t, fast(t, nat(k), n), fmt.Sprint(v))
			w, err := ByDefinition(nat(k), n, 10000)
			if err != nil || w != v {
				t.Errorf("F_%d(%d) by the equations: %d %v", k, n, w, err)
			}
		}
	}
	for _, a := range ordinals.CodesUpTo(6) { // F_a(0) = 1
		want(t, fast(t, a, 0), "1")
	}
	want(t, fast(t, omega, 1), "7")
	for _, a := range ordinals.CodesUpTo(6) { // for a >= 3, only F_3(1), F_3(2), F_ω(1) and F_ω(2) fit
		for n := 1; n < 3; n++ {
			_, err := Fast(a, big.NewInt(int64(n)), 1<<30)
			fits := len(a) < 3 && ordinals.Less(a, omega) || ordinals.Equal(a, nat(3)) || ordinals.Equal(a, omega)
			if fits != (err == nil) {
				t.Errorf("F_%v(%d): %v", a, n, err)
			}
		}
	}
}

// The equations and the closed forms agree wherever at most 5000 equations are enough.
func TestClosedForms(t *testing.T) {
	seen := 0
	for _, a := range ordinals.CodesUpTo(5) {
		for n := range 14 {
			if n > 3 && !ordinals.Less(a, omega) {
				break
			}
			if v, err := ByDefinition(a, n, 5000); err == nil {
				want(t, fast(t, a, n), fmt.Sprint(v))
				seen++
			}
		}
	}
	want(t, seen, "73")
}

// F_3(2) = 402653184 * 2^402653184 - 1 = 3 * 2^402653211 - 1, with 121210695 decimal digits, and F_ω(2) is the same.
func TestBig(t *testing.T) {
	for _, a := range []Code{nat(3), omega} {
		v, err := Fast(a, big.NewInt(2), 1<<30)
		if err != nil {
			t.Fatal(err)
		}
		w := new(big.Int).Sub(new(big.Int).Lsh(big.NewInt(3), 402653211), one)
		if v.Cmp(w) != 0 || v.BitLen() != 402653213 {
			t.Errorf("F_%v(2) has %d binary digits", a, v.BitLen())
		}
	}
	l := math.Log10(3) + 402653211*math.Log10(2)
	if f := l - math.Floor(l); f < 0.01 || f > 0.99 {
		t.Error("too near to a power of ten for floating point numbers")
	}
	want(t, int(l)+1, "121210695")
	if _, err := Fast(nat(3), big.NewInt(3), 1<<40); err == nil {
		t.Error("F_3(3) fits")
	}
	// The first two steps for F_3(3) = F_2(F_2(F_2(F_2(3)))): F_2(3) = 63, F_2(63) = 2^70 - 1.
	want(t, new(big.Int).Add(fast(t, codeTwo, 63), one), new(big.Int).Lsh(one, 70).String())
}

// The scale of Section 5.1: four functions, and the levels of the towers of 2.
func TestAckermann(t *testing.T) {
	for m, row := range [][]int{{1, 2, 3, 4}, {2, 3, 4, 5}, {3, 5, 7, 9}, {5, 13, 29, 61}, {13, 65533}} {
		for n, v := range row {
			got, err := Ackermann(m, n, 1<<17)
			if err != nil || got != v {
				t.Errorf("A(%d,%d) = %d %v", m, n, got, err)
			}
		}
	}
	// A(k,n) <= F_k(n) for n >= 1 where the values fit.
	for k := range 4 {
		for n := 1; n < 9; n++ {
			a, err1 := Ackermann(k, n, 1<<17)
			f, err2 := Fast(nat(k), big.NewInt(int64(n)), 5000)
			if err1 == nil && err2 == nil && f.Cmp(big.NewInt(int64(a))) < 0 {
				t.Errorf("A(%d,%d) = %d > %v", k, n, a, f)
			}
		}
	}
	want(t, fast(t, omega, 1).Int64() >= 3, "true") // A(1,1) = 3
	// The tower t(5) = 2^65536 has 19729 decimal digits.
	want(t, len(new(big.Int).Lsh(one, 65536).String()), "19729")
}

// thm:ptot-domination: F_b(n) < F_a(n) for b < a and n >= max(1, N(b)), for all codes with N <= 5 and all values that fit.
func TestDomination(t *testing.T) {
	codes := ordinals.CodesUpTo(5)
	pairs := 0
	for _, a := range codes {
		for _, b := range codes {
			if !ordinals.Less(b, a) {
				continue
			}
			for n := max(1, ordinals.Norm(b)); n < 9; n++ {
				v, err := Fast(a, big.NewInt(int64(n)), 5000)
				if err != nil {
					break
				}
				if fast(t, b, n).Cmp(v) >= 0 {
					t.Errorf("F_%v(%d) >= F_%v(%d)", b, n, a, n)
				}
				pairs++
			}
		}
	}
	want(t, pairs, "28")
	// The number N(b) cannot be made smaller for b = 3 and a = ω: F_3(1) > F_ω(1), F_3(2) = F_ω(2).
	want(t, fast(t, nat(3), 1).Cmp(fast(t, omega, 1)), "1")
}

// The walk for H_{ω^2}(1) = 7, and the count of steps.
func TestHardy(t *testing.T) {
	want(t, HardyWalk(pow(codeTwo), 1, 100),
		"[{w^2 1} {w*2 1} {w+2 1} {w+1 2} {w 3} {4 3} {3 4} {2 5} {1 6} {0 7}]")
	v, s, err := Hardy(pow(codeTwo), 1, 100)
	want(t, fmt.Sprint(v, s, err), "7 9 <nil>")
	for n := range 20 {
		for a, f := range map[string]int{"w": 2*n + 1, "w*2": 4*n + 3} {
			c := map[string]Code{"w": omega, "w*2": ordinals.Mul(omega, codeTwo)}[a]
			v, _, _ := Hardy(c, n, 1000)
			want(t, v, fmt.Sprint(f))
		}
	}
	// H_a(n) = F_b(n) for a = ω^b, and H_{b+c} = H_b ∘ H_c for normal sums, where 5000 steps are enough.
	seen := 0
	for _, b := range ordinals.CodesUpTo(5) {
		for n := range 14 {
			if n > 3 && !ordinals.Less(b, omega) {
				break
			}
			if v, _, err := Hardy(pow(b), n, 5000); err == nil {
				want(t, fast(t, b, n), fmt.Sprint(v))
				seen++
			}
		}
	}
	want(t, seen, "73")
	seen = 0
	for _, a := range ordinals.CodesUpTo(5) {
		for i := range a {
			for n := range 4 {
				v, s, err := Hardy(a, n, 5000)
				if err != nil {
					continue
				}
				u, r, _ := Hardy(a[i:], n, 5000)
				w, q, _ := Hardy(a[:i], u, 5000)
				want(t, fmt.Sprint(w, r+q), fmt.Sprint(v, s))
				seen++
			}
		}
	}
	want(t, seen, "174")
	// The sum has to be normal: 1 + ω = ω, but H_1(H_ω(n)) = 2n + 2.
	v, _, _ = Hardy(omega, 3, 100)
	w, _, _ := Hardy(nat(1), v, 100)
	want(t, fmt.Sprint(v, w), "7 8")
}

// lem:ptot-hardy-monotone: H_a increases in n, and H_b(n) <= H_a(n) for b < a and N(b) <= n; codes with N <= 5.
func TestHardyMonotone(t *testing.T) {
	codes := ordinals.CodesUpTo(5)
	for _, a := range codes {
		for n := range 4 {
			v, _, err := Hardy(a, n, 2000)
			if err != nil {
				continue
			}
			if w, _, err := Hardy(a, n+1, 2000); err == nil && w <= v {
				t.Errorf("H_%v(%d) = %d, H(%d) = %d", a, n, v, n+1, w)
			}
			for _, b := range codes {
				if u, _, err := Hardy(b, n, 2000); ordinals.Less(b, a) && ordinals.Norm(b) <= n && (err != nil || u > v) {
					t.Errorf("H_%v(%d) > H_%v(%d)", b, n, a, n)
				}
			}
		}
	}
	u, _, _ := Hardy(nat(5), 0, 100)
	v, _, _ := Hardy(omega, 0, 100)
	want(t, fmt.Sprint(u, v), "5 1")
}

func succ(x int) int { return x + 1 }

// Below agrees with a search through all codes with N <= 6.
func TestBelow(t *testing.T) {
	codes := ordinals.CodesUpTo(6)
	for _, a := range codes[1:] {
		for m := range 7 {
			var best Code
			for _, b := range codes {
				if ordinals.Norm(b) <= m && ordinals.Less(b, a) && ordinals.Less(best, b) {
					best = b
				}
			}
			if b := Below(a, m); !ordinals.Equal(b, best) {
				t.Errorf("Below(%v,%d) = %v, want %v", a, m, b, best)
			}
		}
	}
}

// Longest agrees with a search through all controlled sequences with g(x) = x + 1, for n = 0 and n = 1.
func TestLongest(t *testing.T) {
	var search func(a Code, m int) int
	search = func(a Code, m int) int {
		best := 0
		for _, b := range ordinals.CodesUpTo(m) {
			if ordinals.Less(b, a) {
				best = max(best, 1+search(b, m+1))
			}
		}
		return best
	}
	for _, a := range ordinals.CodesUpTo(5) {
		for n := range 2 {
			s, err := Longest(a, succ, n, 100)
			if l := search(a, n+1); err != nil || l != len(s) {
				t.Errorf("from %v with %d: %d and %d", a, n, len(s), l)
			}
		}
	}
}

// The table of Section 5.6, with a limit of 20000 members.
func TestWalkTable(t *testing.T) {
	rows := []struct {
		a    Code
		want string
	}{
		{omega, "2 3 4 5 6 7"},
		{ordinals.Mul(omega, codeTwo), "2 5 8 11 14 17"},
		{pow(codeTwo), "2 5 8 15 22 37"},
		{ordinals.Mul(pow(codeTwo), codeTwo), "2 5 16 39 182 757"},
		{pow(nat(3)), "2 5 16 39 182 12277"},
		{pow(omega), "2 5 16 183 - -"},
		{pow(pow(omega)), "2 5 184 - - -"},
	}
	for _, r := range rows {
		s := ""
		for n := range 6 {
			if q, err := Longest(r.a, succ, n, 20000); err == nil {
				s += fmt.Sprint(" ", len(q))
			} else {
				s += " -"
			}
		}
		want(t, s[1:], r.want)
	}
	for n := 1; n < 40; n++ {
		q, err := Longest(ordinals.Mul(omega, codeTwo), succ, n, 1000)
		want(t, fmt.Sprint(len(q), err), fmt.Sprint(3*n+2, nil))
	}
	q, _ := Longest(pow(codeTwo), succ, 2, 100)
	want(t, q, "[w+1 w 5 4 3 2 1 0]")
	q, _ = Longest(pow(omega), succ, 2, 100)
	want(t, fmt.Sprint(q), "[w^2 w*2 w+3 w+2 w+1 w 9 8 7 6 5 4 3 2 1 0]")
	double := func(x int) int { return 2*x + 2 }
	q, _ = Longest(ordinals.Mul(omega, codeTwo), double, 1, 100)
	want(t, len(q), "50")
}

// exr:ptot-controlled-code: the longest walks from all codes with N <= 5, for n = 0, 1, 2, 3 and a limit of 5000 members.
func TestSmallCodes(t *testing.T) {
	for n, w := range []string{"0:0 1:1 2:2", "0:0 1:1 2:2 3:3 w+1:5",
		"0:0 1:1 2:2 3:3 4:4 w+1:6 w+2:8 w^2+1:16 w^w+1:184",
		"0:0 1:1 2:2 3:3 4:4 5:5 w+1:7 w+2:9 w+3:11 w*2+1:15 w^2+1:23 w^2+2:39 w^3+1:183 w^w+1:-1"} {
		s, last := "", -2
		for _, a := range ordinals.CodesUpTo(5) {
			q, err := Longest(a, succ, n, 5000)
			l := len(q)
			if err != nil {
				l = -1
			}
			if l != last {
				s += fmt.Sprintf(" %v:%d", a, l)
			}
			last = l
		}
		want(t, s[1:], w)
	}
}

// The example of Section 5.7: a name for ∀x ∃y (x = 2y ∨ x = 2y + 1), and the false paths for the inputs 0 to 6.
func TestHalf(t *testing.T) {
	h, d := Half()
	if err := cutelim.Check(d); err != nil {
		t.Fatal(err)
	}
	want(t, h.End(), "∀x.0 ∃x.1 (x.0=*(2,x.1) ∨ x.0=S(*(2,x.1)))")
	want(t, fmt.Sprint(h.Ord(), " ", h.CutRank()), "w+9 7")
	g, goal := om.WithoutCuts(h), h.End()[0]
	want(t, g.CutRank(), "0")
	for n := range 7 {
		f := Instance(goal, n)
		start := om.Invert(goal, n, g)
		want(t, ordinals.Equal(start.Ord(), g.Ord()), "true") // the first ordinal does not depend on n
		p, k, err := FalsePath(start, f, 1000)
		want(t, fmt.Sprint(len(p), k, err), fmt.Sprint(16*n+23, n/2, nil))
		checkPath(t, p, f)
		for _, q := range p[:len(p)-1] {
			want(t, q.Rule(), "repeat")
		}
	}
}

// checkPath checks the invariant of lem:ptot-false-path, and that the ordinals become smaller.
func checkPath(t *testing.T, p []*om.Name, goal *om.Formula) {
	t.Helper()
	for i, h := range p {
		for _, f := range h.End() {
			if !f.Eq(goal) && om.Test(f) {
				t.Errorf("%v is true at %d", f, i)
			}
		}
		if i > 0 && !ordinals.Less(h.Ord(), p[i-1].Ord()) {
			t.Errorf("the ordinal %v at %d is not smaller", h.Ord(), i)
		}
	}
}

// The ladder of fig:ptot-false-path: a derivation of ¬ 0 < 2, ∃x (x < 2 ∧ ¬ x + 1 < 2), 5 < 2 and its false path.
func TestLadder(t *testing.T) {
	all := cutelim.Forall("x", cutelim.P("<", cutelim.V("x"), om.Num(2)))
	h := om.Tooth(all, 5)
	var goal *om.Formula
	for _, f := range h.End() {
		if f.Op == cutelim.Ex {
			goal = f
		}
	}
	p, k, err := FalsePath(h, goal, 100)
	want(t, fmt.Sprint(k, err), "1 <nil>")
	checkPath(t, p, goal)
	s := ""
	for _, q := range p {
		s += fmt.Sprintf(" %v[%v]", q.Rule().Kind, q.Ord())
	}
	want(t, s, " 4[10] 1[9] 4[8] 1[7] 4[6] 1[5] 4[4]")
	for i, q := range p {
		if i%2 == 0 { // the sequent of a step for ∃: ¬ 0 < 2, ∃x ..., 5-i/2 < 2
			want(t, q.End(), fmt.Sprintf("<(%d,2), ¬<(0,2), %v", 5-i/2, goal))
			want(t, q.Rule().K, fmt.Sprint(4-i/2))
		}
	}
	// The whole derivation for the induction starts with the ω-rule. The least false instance is number 2.
	p, k, err = FalsePath(om.Induct(all), goal, 100)
	want(t, fmt.Sprint(len(p), k, err), "2 1 <nil>")
}

// The answers of the exercises that a program can check.
func TestExercises(t *testing.T) {
	want(t, fast(t, codeTwo, 6), "895")
	v, _, _ := Hardy(ordinals.Mul(omega, codeTwo), 3, 100)
	want(t, v, "15")
	// n^n against F_2 and F_3
	for n := int64(1); n < 200; n++ {
		p := new(big.Int).Exp(big.NewInt(n), big.NewInt(n), nil)
		f := fast(t, codeTwo, int(n))
		want(t, p.Cmp(f) > 0, fmt.Sprint(n >= 4))
	}
	// n repetitions in place of n + 1
	var g func(k, n int) int
	g = func(k, n int) int {
		if k == 0 {
			return n + 1
		}
		v := n
		for range n {
			v = g(k-1, v)
		}
		return v
	}
	for n := range 9 {
		want(t, fmt.Sprint(g(1, n), g(2, n)), fmt.Sprint(2*n, n<<n))
	}
	want(t, fmt.Sprint(g(3, 0), g(3, 1), g(3, 2)), "0 2 2048")
	for k, m := range []int{20, 20, 10, 2} { // G_k(n+1) = F_k(n) + 1 for n < m
		for n := range m {
			want(t, g(k, n+1), fmt.Sprint(fast(t, nat(k), n).Int64()+1))
		}
	}
	// the longest walks from ω·3 with g(x) = x + 1
	for n := 3; n < 40; n++ {
		q, _ := Longest(ordinals.Mul(omega, nat(3)), succ, n, 5000)
		want(t, len(q), fmt.Sprint(7*n-6))
	}
}

// exr:ptot-inverse: with c in the place of ω the value of the code becomes smaller at each step from (a, m) with m+1 < c.
func TestSmallerValues(t *testing.T) {
	var value func(a Code, c int64) *big.Int
	value = func(a Code, c int64) *big.Int {
		v := new(big.Int)
		for _, e := range a {
			v.Add(v, new(big.Int).Exp(big.NewInt(c), value(e, c), nil))
		}
		return v
	}
	for _, a := range ordinals.CodesUpTo(4) {
		for m := range 3 {
			if s := (State{a, m}); len(a) > 0 && value(s.Next().A, int64(m)+2).Cmp(value(a, int64(m)+2)) >= 0 {
				t.Errorf("the value of %v does not become smaller for m = %d", a, m)
			}
		}
	}
}

// exr:ptot-totality-consistency, part 2: if a meets b on the walk with the number k <= m, then the walk of Hardy from
// (b, k) has at most as many steps as the one from (a, m), and at most the same value.
func TestShorterWalks(t *testing.T) {
	seen := 0
	for _, a := range ordinals.CodesUpTo(4) {
		for m := range 4 {
			v, s, err := Hardy(a, m, 2000)
			if err != nil {
				continue
			}
			for k := range m + 1 {
				for b := a; ; b = ordinals.Step(b, k) {
					u, r, err := Hardy(b, k, 2000)
					if err != nil || u > v || r > s {
						t.Errorf("%v %d and %v %d: %d %d, %d %d", a, m, b, k, v, s, u, r)
					}
					seen++
					if len(b) == 0 {
						break
					}
				}
			}
		}
	}
	want(t, seen > 500, "true")
}
