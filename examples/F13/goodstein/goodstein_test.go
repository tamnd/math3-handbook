package goodstein

import (
	"fmt"
	"math"
	"math/big"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F13/fastgrowing"
	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

func num(n int) *big.Int { return big.NewInt(int64(n)) }

func want(t *testing.T, got any, want string) {
	t.Helper()
	if s := fmt.Sprint(got); s != want {
		t.Errorf("got %s, want %s", s, want)
	}
}

// show writes "base: value code" for each term.
func show(ts []Term) string {
	var out []string
	for _, t := range ts {
		out = append(out, fmt.Sprintf("%d: %v %v", t.Base, t.Value, t.Code))
	}
	return strings.Join(out, "; ")
}

// The sequences from 1, 2 and 3 of Section 6.1, and the first nine terms of the one from 4.
func TestOpening(t *testing.T) {
	for m, s := range map[int]string{
		0: "2: 0 0",
		1: "2: 1 1; 3: 0 0",
		2: "2: 2 w; 3: 2 2; 4: 1 1; 5: 0 0",
		3: "2: 3 w+1; 3: 3 w; 4: 3 3; 5: 2 2; 6: 1 1; 7: 0 0",
	} {
		ts, err := Sequence(2, num(m), 10, 100)
		if err != nil {
			t.Error(err)
		}
		want(t, show(ts), s)
	}
	ts, err := Sequence(2, num(4), 8, 100)
	if err != ErrTooLarge {
		t.Error("the sequence from 4 ended")
	}
	want(t, show(ts), "2: 4 w^w; 3: 26 w^2*2+w*2+2; 4: 41 w^2*2+w*2+1; 5: 60 w^2*2+w*2; 6: 83 w^2*2+w+5; "+
		"7: 109 w^2*2+w+4; 8: 139 w^2*2+w+3; 9: 173 w^2*2+w+2; 10: 211 w^2*2+w+1")
	ts, _ = Sequence(2, num(5), 4, 100)
	want(t, show(ts), "2: 5 w^w+1; 3: 27 w^w; 4: 255 w^3*3+w^2*3+w*3+3; 5: 467 w^3*3+w^2*3+w*3+2; 6: 775 w^3*3+w^2*3+w*3+1")
}

// The later terms from 4: when the code is w^2*2 + w, w^2*2, w^2 + w*c for the largest c, w^2, and the last base. The
// numbers follow from the walk: from g + w in base b the sequence comes to g in base 2b + 1.
func TestFromFour(t *testing.T) {
	ts, _ := Sequence(2, num(4), 25, 100)
	at := map[string]int{}
	for _, x := range ts {
		at[x.Code.String()] = x.Base
	}
	want(t, at["w^2*2+w"], "11")
	want(t, at["w^2*2"], "23")
	// From g + w^2 in base b, the next code is g + w*b + b in base b + 1. Each w takes B to 2B + 1.
	b := num(23)
	square := func() { // from the base of g + w^2 to the base of g
		k := uint(b.Int64()) // only the exponent of 2
		b.Add(b, num(1))     // code g + w*k + k in base k + 1
		b.Add(b, num(int(k)))
		b.Add(b, num(1)).Lsh(b, k).Sub(b, num(1)) // k times B -> 2B + 1
	}
	square()
	want(t, b, "402653183") // the base of w^2
	w2 := new(big.Int).Set(b)
	want(t, new(big.Int).Sub(new(big.Int).Lsh(num(3), 27), num(1)), "402653183")
	// the last base is (2 w2 + 2) 2^w2 - 1 = 3 * 2^27 * 2^(3*2^27) - 1 = 3 * 2^402653211 - 1
	want(t, new(big.Int).Add(w2, num(28)), "402653211")
	if new(big.Int).Add(new(big.Int).Lsh(w2, 1), num(2)).Cmp(new(big.Int).Lsh(num(3), 28)) != 0 {
		t.Error("2 w2 + 2 is not 3 * 2^28")
	}
}

// The same count for a small copy: from the code w^2 in base b the last base is (2b + 2) 2^b - 1.
func TestSquare(t *testing.T) {
	for b := 3; b <= 7; b++ {
		ts, err := Sequence(b, num(b*b), 3000, 64)
		if err != nil {
			t.Fatal(err)
		}
		if got := ts[len(ts)-1].Base; got != (2*b+2)<<b-1 {
			t.Errorf("base %d: %d", b, got)
		}
	}
}

func TestOrdinals(t *testing.T) {
	for m, s := range map[int]string{4: "w^w", 5: "w^w+1", 6: "w^w+w", 7: "w^w+w+1", 8: "w^(w+1)", 9: "w^(w+1)+1",
		10: "w^(w+1)+w", 16: "w^(w^w)", 19: "w^(w^w)+w+1", 100: "w^(w^w+w)+w^(w^w+1)+w^w", 6 + 14: "w^(w^w)+w^w"} {
		want(t, Ordinal(2, num(m)), s)
	}
	want(t, Ordinal(3, num(100)), "w^(w+1)+w^2*2+1")
	tower := num(1) // 2_k has the code e_(k-1), and 2_k + 2_(k-1) the code e_(k-1) + e_(k-2)
	for k := 1; k <= 5; k++ {
		before := tower
		tower = new(big.Int).Lsh(num(1), uint(tower.Int64()))
		if !ordinals.Equal(Ordinal(2, tower), ordinals.Tower(k-1)) {
			t.Error(k)
		}
		if k >= 2 && !ordinals.Equal(Ordinal(2, new(big.Int).Add(tower, before)),
			ordinals.Add(ordinals.Tower(k-1), ordinals.Tower(k-2))) {
			t.Error(k)
		}
	}
}

// lem:indp-step for 1 <= m < 300 and the bases 2, 3 and 4, and the order of the codes.
func TestStep(t *testing.T) {
	for b := 2; b <= 4; b++ {
		for m := 0; m < 300; m++ {
			a := Ordinal(b, num(m))
			if v, err := Value(b, a, 64); err != nil || v.Cmp(num(m)) != 0 || !ordinals.IsCode(a) || Coefficient(a) >= b {
				t.Fatalf("o_%d(%d) = %v", b, m, a)
			}
			if !ordinals.Less(a, Ordinal(b, num(m+1))) {
				t.Errorf("order at %d in base %d", m, b)
			}
			if m == 0 {
				continue
			}
			v, err := Value(b+1, a, 1<<12)
			if err != nil {
				t.Fatal(err)
			}
			if !ordinals.Equal(Ordinal(b+1, v), a) {
				t.Errorf("o_%d of the new number of %d", b+1, m)
			}
			next := Ordinal(b+1, v.Sub(v, num(1)))
			if !ordinals.Equal(next, Next(b, a)) || !ordinals.Less(next, a) {
				t.Errorf("base %d, m = %d: %v and %v", b, m, next, Next(b, a))
			}
		}
	}
}

// thm:indp-cichon: the last base is H_a(b) for the code a = o_b(m), in all cases that end within 300 steps.
func TestLastBase(t *testing.T) {
	ends := 0
	for b := 2; b <= 6; b++ {
		for m := 0; m < 60; m++ {
			ts, err := Sequence(b, num(m), 300, 64)
			if err != nil {
				continue
			}
			ends++
			h, _, herr := fastgrowing.Hardy(ts[0].Code, b, 10000)
			if last := ts[len(ts)-1].Base; herr != nil || h != last || last < m+b {
				t.Errorf("base %d, m = %d: last base %d, Hardy %d", b, m, last, h)
			}
		}
	}
	want(t, ends, "90")
	for m, s := range map[int]string{0: "2", 1: "3", 2: "5", 3: "7"} {
		h, _, _ := fastgrowing.Hardy(Ordinal(2, num(m)), 2, 100)
		want(t, h, s)
	}
}

// The table of exr:indp-small-ordinals, the starts t(0) = 6 and t(1) = 20, and the terms that Section 6.1 asks for.
func TestExercises(t *testing.T) {
	var codes []Code
	for m := 5; m <= 10; m++ {
		codes = append(codes, Ordinal(2, num(m)))
	}
	want(t, codes, "[w^w+1 w^w+w w^w+w+1 w^(w+1) w^(w+1)+1 w^(w+1)+w]")
	want(t, []Code{Ordinal(2, num(6)), Ordinal(2, num(20))}, "[w^w+w w^(w^w)+w^w]")
	ts, _ := Sequence(2, num(4), 10, 100)
	want(t, show(ts[9:]), "11: 253 w^2*2+w; 12: 299 w^2*2+11")
	ts, err := Sequence(3, num(4), 10, 100)
	want(t, show(ts), "3: 4 w+1; 4: 4 w; 5: 4 4; 6: 3 3; 7: 2 2; 8: 1 1; 9: 0 0")
	ts2, err2 := Sequence(10, num(99), 20000, 64)
	if err != nil || err2 != nil {
		t.Fatal(err, err2)
	}
	want(t, ts2[len(ts2)-1].Base, "10239")
	// exr:indp-last-phase: the last base is 2b + 1 for the last base b in which the term is at least b, and there it is b.
	for m := 2; m < 60; m++ {
		ts, err := Sequence(2, num(m), 300, 64)
		if err != nil {
			continue
		}
		last := 0
		for i, x := range ts {
			if x.Value.Cmp(num(x.Base)) >= 0 {
				last = i
			}
		}
		if x := ts[last]; x.Value.Cmp(num(x.Base)) != 0 || ts[len(ts)-1].Base != 2*x.Base+1 {
			t.Errorf("start %d", m)
		}
	}
}

// exr:indp-other-bases: the steps from 3 with the bases 2, 2, 2, ... and with 2, 4, 8, ..., and the number of digits of the
// last base from 4.
func TestOtherBases(t *testing.T) {
	steps := func(base func(int) int) int {
		m := num(3)
		for i := 0; ; i++ {
			if m.Sign() == 0 || i > 100 {
				return i
			}
			v, err := Value(base(i+1), Ordinal(base(i), m), 1000)
			if err != nil {
				t.Fatal(err)
			}
			m = v.Sub(v, num(1))
		}
	}
	want(t, steps(func(int) int { return 2 }), "3")
	want(t, steps(func(i int) int { return 2 << i }), "9")
	for b := 4; b <= 20; b++ { // b_2 = b gives b + 1 steps
		if got := steps(func(i int) int { return []int{2, 3, b}[min(i, 2)] }); got != b+1 {
			t.Errorf("%d steps for b_2 = %d", got, b)
		}
	}
	want(t, int(math.Log10(3)+402653211*math.Log10(2))+1, "121210695")
}
