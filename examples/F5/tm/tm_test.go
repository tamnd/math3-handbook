package tm

import (
	"fmt"
	"strconv"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

func bin(x int) string { return strconv.FormatInt(int64(x), 2) }

func TestSucc(t *testing.T) {
	for x := 0; x < 300; x++ {
		out, steps, ok := Succ().Compute(bin(x), 10000)
		if !ok || out != bin(x+1) {
			t.Fatalf("Succ(%s) = %q, %v", bin(x), out, ok)
		}
		_ = steps
	}
	out, steps, _ := Succ().Compute("1011", 100)
	if out != "1100" || steps != 10 {
		t.Fatalf("Succ(1011) = %s in %d steps", out, steps)
	}
}

func TestAdd(t *testing.T) {
	for x := 0; x < 12; x++ {
		for y := 0; y < 12; y++ {
			out, _, ok := Add().Compute(Unary(x, y), 10000)
			if !ok || out != strings.Repeat("1", x+y) {
				t.Fatalf("Add(%d, %d) = %q", x, y, out)
			}
		}
	}
}

func words(alpha string, n int) []string {
	ws := []string{""}
	all := []string{""}
	for range n {
		var next []string
		for _, w := range ws {
			for _, c := range alpha {
				next = append(next, w+string(c))
			}
		}
		ws = next
		all = append(all, ws...)
	}
	return all
}

func isPal(w string) bool {
	for i := 0; i < len(w)/2; i++ {
		if w[i] != w[len(w)-1-i] {
			return false
		}
	}
	return true
}

func TestPal(t *testing.T) {
	for _, w := range words("01", 9) {
		out, _, ok := Pal().Compute(w, 100000)
		want := "0"
		if isPal(w) {
			want = "1"
		}
		if !ok || out != want {
			t.Fatalf("Pal(%q) = %q, %v", w, out, ok)
		}
		c, _, halted := PalTwoTapes().Run(w, 100000)
		o2, clean := Output(Config{Tape: c.Tapes[0], Head: c.Heads[0]})
		if !halted || !clean || o2 != want {
			t.Fatalf("Pal2(%q) = %q", w, o2)
		}
		o1, _, _, h1 := SimulateOneTape(PalTwoTapes(), w, 100000)
		if !h1 || o1 != want {
			t.Fatalf("one tape Pal2(%q) = %q", w, o1)
		}
	}
}

func TestAnBn(t *testing.T) {
	for _, w := range words("ab", 8) {
		n := len(w) / 2
		want := "0"
		if w == strings.Repeat("a", n)+strings.Repeat("b", n) {
			want = "1"
		}
		out, _, ok := AnBn().Compute(w, 100000)
		if !ok || out != want {
			t.Fatalf("AnBn(%q) = %q, %v", w, out, ok)
		}
	}
}

func TestCopyErase(t *testing.T) {
	for _, w := range words("01", 6) {
		r := Copy().Run(w, 100000)
		if !r.Halted || r.Last.Head != 0 {
			t.Fatalf("Copy(%q) did not halt at 0", w)
		}
		lo, hi, _ := r.Last.Tape.Span()
		got := r.Last.Tape.Word(min(lo, 0), hi)
		if w != "" && got != w+"_"+w {
			t.Fatalf("Copy(%q) = %q", w, got)
		}
		e := Erase().Run(w, 1000)
		if _, _, ok := e.Last.Tape.Span(); ok || !e.Halted {
			t.Fatalf("Erase(%q)", w)
		}
	}
}

func TestFromRegm(t *testing.T) {
	cases := []struct {
		name string
		p    regm.Program
		k    int
		max  int
	}{
		{"Add", regm.Add, 2, 6}, {"Mult", regm.Mult, 2, 5}, {"Monus", regm.Monus, 2, 6},
		{"Div", regm.Div, 2, 9}, {"Rem", regm.Rem, 2, 9}, {"Double", regm.Double, 1, 8},
		{"Max", regm.Max, 2, 6}, {"IsEven", regm.IsEven, 1, 9}, {"UnpairFst", regm.UnpairFst, 1, 12},
		{"UnpairSnd", regm.UnpairSnd, 1, 12}, {"Loop", regm.Loop, 1, 3}, {"HaltsIfEven", regm.HaltsIfEven, 1, 7},
	}
	for _, c := range cases {
		m := FromRegm(c.p, c.k)
		xs := make([]int, c.k)
		var rec func(i int)
		rec = func(i int) {
			if i == c.k {
				r := regm.Run(c.p, 100000, xs...)
				out, steps, ok := m.Compute(Unary(xs...), 5000000)
				if r.Halted != ok {
					t.Fatalf("%s%v: regm halts %v, tm %v after %d steps", c.name, xs, r.Halted, ok, steps)
				}
				if ok && out != strings.Repeat("1", r.Out) {
					t.Fatalf("%s%v = %d, tm %q", c.name, xs, r.Out, out)
				}
				return
			}
			for x := 0; x <= c.max; x++ {
				xs[i] = x
				rec(i + 1)
			}
		}
		rec(0)
	}
}

func TestBusyBeaver(t *testing.T) {
	want := []struct{ sigma, s, total int }{{1, 1, 64}, {4, 6, 20736}}
	for n := 1; n <= 2; n++ {
		sigma, s, _, _, total, _ := Search(n, 100)
		w := want[n-1]
		if sigma != w.sigma || s != w.s || total != w.total {
			t.Fatalf("n = %d: Σ %d, S %d, %d machines", n, sigma, s, total)
		}
	}
	r := Champion2().Run("", 100)
	lo, hi, _ := r.Last.Tape.Span()
	if !r.Halted || r.Steps != 6 || r.Last.Tape.Word(lo, hi) != "1111" {
		t.Fatalf("BB2: %d steps, %s", r.Steps, r.Last.Tape.Word(lo, hi))
	}
}

// TestPrint prints the numbers that the text states; run it with -v.
func TestPrint(t *testing.T) {
	for _, l := range Succ().Trace("1011", 100) {
		t.Log(l)
	}
	t.Log("\n" + Succ().Diagram("1011", 100))
	for _, w := range []string{"", "0", "01", "0110", "01110", "0101", "11111111"} {
		_, s1, _ := Pal().Compute(w, 100000)
		_, s2, _ := PalTwoTapes().Run(w, 100000)
		_, k, one, _ := SimulateOneTape(PalTwoTapes(), w, 100000)
		t.Logf("pal %q: one tape %d, two tapes %d, simulated %d (%d)", w, s1, s2, one, k)
	}
	for n := 0; n <= 40; n += 8 {
		w := strings.Repeat("0", n)
		_, s1, _ := Pal().Compute(w, 1000000)
		_, s2, _ := PalTwoTapes().Run(w, 1000000)
		_, k, one, _ := SimulateOneTape(PalTwoTapes(), w, 1000000)
		t.Logf("pal 0^%d: one tape %d, two tapes %d=%d, simulated %d", n, s1, s2, k, one)
	}
	m := FromRegm(regm.Add, 2)
	_, steps, _ := m.Compute(Unary(3, 2), 100000)
	t.Logf("FromRegm(Add): %d states, %d rows, %d steps on 3, 2", len(m.States()), len(m.Delta), steps)
	fmt.Print()
}

// TestStatedCounts checks the numbers of steps that the text states, on all
// words of length at most 10 (exr:turm-compute).
func TestStatedCounts(t *testing.T) {
	for _, w := range words("01", 10) {
		n := len(w)
		if n >= 1 {
			want := 2*n + 2
			if w == strings.Repeat("1", n) {
				want = 2*n + 3
			}
			if _, s, _ := Succ().Compute(w, 1000); s != want {
				t.Fatalf("Succ(%q): %d steps, want %d", w, s, want)
			}
		}
		if r := Copy().Run(w, 100000); r.Steps != 2*(n+1)*(n+1) {
			t.Fatalf("Copy(%q): %d steps", w, r.Steps)
		}
		_, s, _ := Pal().Compute(w, 100000)
		bound := (n+1)*(n+2)/2 + 1
		if s > bound || (isPal(w) && s != bound) {
			t.Fatalf("Pal(%q): %d steps, bound %d", w, s, bound)
		}
	}
	for x := 0; x <= 10; x++ {
		for y := 0; y <= 10; y++ {
			if _, s, _ := Add().Compute(Unary(x, y), 1000); s != 2*x+2*y+4 {
				t.Fatalf("Add(%d, %d): %d steps", x, y, s)
			}
		}
		w := strings.Repeat("a", x) + strings.Repeat("b", x)
		if _, s, _ := AnBn().Compute(w, 10000); s != 2*x*x+3*x+2 {
			t.Fatalf("AnBn(%q): %d steps", w, s)
		}
	}
	m := FromRegm(regm.Mult, 2)
	for _, xy := range [][2]int{{2, 3}, {3, 4}} {
		_, s, _ := m.Compute(Unary(xy[0], xy[1]), 10000000)
		r := regm.Run(regm.Mult, 100000, xy[0], xy[1])
		t.Logf("Mult %v: tm %d states, %d steps; regm %d steps", xy, len(m.States()), s, r.Steps)
	}
}
