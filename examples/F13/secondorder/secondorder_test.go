package secondorder

import (
	"fmt"
	"math/big"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

func want(t *testing.T, name string, got, want any) {
	t.Helper()
	if a, b := fmt.Sprint(got), fmt.Sprint(want); a != b {
		t.Errorf("%s: got %s, want %s", name, a, b)
	}
}

func refuse(t *testing.T, name, part string, f func()) {
	t.Helper()
	defer func() {
		if r := recover(); r == nil || !strings.Contains(fmt.Sprint(r), part) {
			t.Errorf("%s: got %v, want %q", name, r, part)
		}
	}()
	f()
}

// eight is the table of the text.
var eight = Table{{3, 1}, {Never, 0}, {2, 0}, {7, 0}, {Never, 0}, {5, 4}, {Never, 0}, {Never, 0}}

// values are the first values of the function f of the text: the programs of
// the table in the order in which they halt, and then f(j) = 2j.
var values = []int{2, 0, 5, 3, 8, 10, 12, 14, 16, 18, 20}

func TestSums(t *testing.T) {
	var sums []string
	for s := range 9 {
		sums = append(sums, Sum(eight, s).RatString())
	}
	want(t, "table", sums, "[0 0 1/8 5/8 5/8 41/64 41/64 45/64 45/64]")
	// The table of the first exercise.
	five := Table{{4, 0}, {1, 0}, {Never, 0}, {2, 0}, {2, 0}}
	sums = nil
	for s := range 5 {
		sums = append(sums, Sum(five, s).RatString())
	}
	want(t, "exercise", sums, "[0 1/4 1/4 5/16 27/32]")
	for _, l := range []Language{eight, Registers{}} {
		last, one := new(big.Rat), big.NewRat(1, 1)
		for s := range 200 {
			c := Sum(l, s)
			if c.Cmp(last) < 0 || c.Cmp(one) >= 0 {
				t.Errorf("stage %d: %v after %v", s, c, last)
			}
			last = c
		}
	}
}

func TestDecide(t *testing.T) {
	c := big.NewRat(45, 64)
	for e := range 12 {
		_, truth := eight.Run(e, 100)
		for _, d := range []int64{-1, 0, 1} {
			q := new(big.Rat).Add(c, new(big.Rat).Mul(big.NewRat(d, 1), pow(e+3)))
			halts, _, err := Decide(eight, e, q, 100)
			if halts != truth || err != nil {
				t.Errorf("program %d with %v: %v, %v", e, q, halts, err)
			}
		}
	}
	_, s, _ := Decide(eight, 1, c, 100)
	want(t, "stage for program 1", s, 3)
	_, _, err := Decide(eight, 1, big.NewRat(2, 1), 50)
	want(t, "a wrong limit", err, ErrLimit)
}

// The programs of F5 with the numbers up to 374. A run that comes back to an
// earlier configuration never halts. Program 348 adds 1 to register 1 again
// and again, so it never halts and has no such configuration.
func TestRegisters(t *testing.T) {
	r := Registers{}
	var loops, grow []int
	for e := range 374 {
		if _, halted := r.Run(e, 3); halted {
			continue
		}
		if _, _, again := regm.Cycle(regm.ProgramOf(e), 100, e); again {
			loops = append(loops, e)
		} else {
			grow = append(grow, e)
		}
	}
	want(t, "first loops", loops[:5], "[22 30 39 49 60]")
	want(t, "loops", len(loops), 35)
	want(t, "without halt and without loop", grow, "[348]")
	want(t, "program 348", regm.ProgramOf(348), "1 inc(1)\n2 dec(0, 1)\n")
	want(t, "program 374", regm.ProgramOf(374), "1 dec(1, 0)\n2 dec(0, 1)\n")
	_, at748 := r.Run(374, 748)
	_, at749 := r.Run(374, 749)
	want(t, "program 374 halts", fmt.Sprint(at748, at749), "false true")
	want(t, "stage 21", new(big.Rat).Sub(big.NewRat(1, 1), Sum(r, 21)), "1/4194304")
	want(t, "stages 374 and 748", Sum(r, 374).Cmp(Sum(r, 748)) < 0, true)
	d := new(big.Rat).Sub(Sum(r, 749), Sum(r, 748))
	if d.Cmp(pow(375)) < 0 {
		t.Error("program 374 is not counted at stage 749")
	}
}

func TestRange(t *testing.T) {
	want(t, "sums", Partial(values[:4]), "[1/8 5/8 41/64 45/64]")
	limit := big.NewRat(271, 384)
	// The tail is the sum of 2^(-2j-1) for j >= 4, which is (4/3)*2^(-9).
	tail := new(big.Rat).Mul(big.NewRat(4, 3), pow(9))
	want(t, "limit", new(big.Rat).Add(big.NewRat(45, 64), tail), limit)
	var rows []string
	for n := range 9 {
		in, k, err := InRange(values, limit, n)
		rows = append(rows, fmt.Sprint(n, in, k, err))
	}
	want(t, "range", strings.Join(rows, "; "), "0 true 1 <nil>; 1 false 1 <nil>; 2 true 1 <nil>; 3 true 3 <nil>; "+
		"4 false 3 <nil>; 5 true 3 <nil>; 6 false 3 <nil>; 7 false 3 <nil>; 8 true 4 <nil>")
	_, _, err := InRange(values, limit, 30)
	want(t, "too few values", err, ErrLimit)
	// All nodes of length 6 of the tree of the lemma of König.
	var nodes [][]int
	var grow func(tau []int, n int)
	grow = func(tau []int, n int) {
		if !InListTree(values, tau) {
			return
		}
		if len(tau) == n {
			nodes = append(nodes, append([]int{}, tau...))
			return
		}
		for v := range len(values) + 1 {
			grow(append(tau[:len(tau):len(tau)], v), n)
		}
	}
	grow(nil, 3)
	want(t, "nodes of length 3", nodes, "[[2 0 1]]")
	nodes = nil
	grow(nil, 4)
	want(t, "nodes of length 4", nodes, "[[2 0 1 4]]")
	nodes = nil
	grow(nil, 2)
	want(t, "nodes of length 2", nodes, "[[2 0]]")
	nodes = nil
	grow(nil, 1)
	want(t, "nodes of length 1", nodes, "[[0] [2]]")
}

func TestTree(t *testing.T) {
	k := Kleene(eight)
	var sizes, alive []int
	for n := range 13 {
		sizes = append(sizes, len(Level(k, n)))
		alive = append(alive, len(Alive(k, n, 13)))
	}
	want(t, "levels", sizes, "[1 2 4 2 4 8 16 16 32 64 128 256 512]")
	want(t, "alive", alive, "[1 1 2 2 2 4 8 16 32 64 128 256 512]")
	want(t, "level 5", Level(k, 5), "[00100 00101 00110 00111 01100 01101 01110 01111]")
	want(t, "alive on level 5", Alive(k, 5, 7), "[00110 00111 01110 01111]")
	want(t, "dead ends seen from level 6", len(Alive(k, 5, 6)), 8)
	r := Kleene(Registers{})
	sizes = nil
	for n := range 13 {
		sizes = append(sizes, len(Level(r, n)))
	}
	want(t, "levels for the registers", sizes, "[1 1 1 1 1 1 1 1 1 1 2 2 2]")
	for e := range 22 {
		out, halted := Registers{}.Run(e, 3)
		want(t, fmt.Sprintf("program %d has output 0 or 1", e), halted && out < 2, e != 9)
	}
	out, _ := Registers{}.Run(9, 3)
	want(t, "output of program 9", out, 2)
	want(t, "level 12 for the registers", Level(r, 12), "[110110111011 110110111111]")
}

func TestThin(t *testing.T) {
	k := Kleene(eight)
	for _, c := range []struct {
		p    Search
		want string
	}{
		{Search{3, '1'}, "[1 2 4 2 2 2 2 0 0 0 0]"},
		{Search{4, '1'}, "[1 2 4 2 4 4 4 2 2 2 2]"},
	} {
		var sizes []int
		for n := range 11 {
			sizes = append(sizes, len(Level(Thin(k, c.p), n)))
		}
		want(t, fmt.Sprintf("search from %d", c.p.From), sizes, c.want)
	}
	for _, s := range Level(k, 7) {
		want(t, "the search from 3 halts on "+s, Search{3, '1'}.Halts(s), true)
	}
}

func TestCovers(t *testing.T) {
	set := func(nodes ...string) Tree {
		return func(s string) bool {
			for _, n := range nodes {
				if n == s {
					return true
				}
			}
			return false
		}
	}
	small := set("", "1")
	c, err := Thirds(small, 5)
	var list []string
	for _, i := range c {
		list = append(list, fmt.Sprintf("%s: %s to %s", i.Why, i.A.RatString(), i.B.RatString()))
	}
	want(t, "small cover", strings.Join(list, ", "), "gap : 1/3 to 2/3, gap 1: 7/9 to 8/9, "+
		"out 0: -1/9 to 4/9, out 10: 17/27 to 22/27, out 11: 23/27 to 28/27")
	want(t, "error", err, nil)
	// Every closed set of strings with at most 3 digits, from its longest nodes.
	all := []string{""}
	for n := 1; n <= 3; n++ {
		all = append(all, Level(func(string) bool { return true }, n)...)
	}
	trees := 0
	for m := range 1 << len(all) {
		var nodes []string
		in := map[string]bool{}
		closed := true
		for i, s := range all {
			if m>>i&1 == 1 {
				closed = closed && (s == "" || in[s[:max(len(s)-1, 0)]])
				in[s] = true
				nodes = append(nodes, s)
			}
		}
		if !closed {
			continue
		}
		trees++
		for name, f := range map[string]func(Tree, int) ([]Interval, error){"thirds": Thirds, "quarters": Quarters} {
			c, err := f(set(nodes...), 6)
			if ok, x := Covers(c); !ok || err != nil {
				t.Errorf("%s of %v: %v, %v", name, nodes, x, err)
			}
			// Without the strings just outside, some point is not covered,
			// if there is a node; and one missing string is enough.
			for i, v := range c {
				if strings.HasPrefix(v.Why, "out") {
					rest := append(append([]Interval{}, c[:i]...), c[i+1:]...)
					if ok, _ := Covers(rest); ok {
						t.Errorf("%s of %v: %s is not needed", name, nodes, v.Why)
					}
				}
			}
		}
	}
	want(t, "closed sets", trees, 677)
	_, err = Thirds(func(string) bool { return true }, 8)
	want(t, "infinite tree", err, ErrLimit)
}

func TestRefuse(t *testing.T) {
	yes := func(string) bool { return true }
	half := []Interval{{big.NewRat(0, 1), nil, ""}}
	back := []Interval{{big.NewRat(1, 1), big.NewRat(0, 1), ""}}
	for _, c := range []struct {
		name, part string
		f          func()
	}{
		{"negative program", "program -1", func() { eight.Run(-1, 3) }},
		{"negative steps", "-3 steps", func() { Registers{}.Run(1, -3) }},
		{"large program", "program", func() { Registers{}.Run(maxProgram, 1) }},
		{"wrong time", "wrong entry", func() { Table{{-2, 0}}.Run(0, 3) }},
		{"wrong output", "wrong entry", func() { Table{{1, -1}}.Run(0, 3) }},
		{"no language", "no language", func() { Sum(nil, 3) }},
		{"negative stage", "stage -1", func() { Sum(eight, -1) }},
		{"decide without number", "no number", func() { Decide(eight, 0, nil, 3) }},
		{"decide without language", "no language", func() { Decide(nil, 0, pow(1), 3) }},
		{"decide a negative program", "program -1", func() { Decide(eight, -1, pow(1), 3) }},
		{"value twice", "twice", func() { Partial([]int{4, 4}) }},
		{"negative value", "negative", func() { Partial([]int{-4}) }},
		{"no limit", "no limit", func() { InRange(values, nil, 1) }},
		{"negative number", "number -1", func() { InRange(values, pow(0), -1) }},
		{"limit too small", "below", func() { InRange(values, pow(1), 9) }},
		{"limit below a later sum", "below", func() { InRange(values, big.NewRat(41, 64), 3) }},
		{"long node", "longer", func() { InListTree(values[:1], []int{0, 0}) }},
		{"wrong entry of a node", "entry", func() { InListTree(values[:2], []int{-1}) }},
		{"tree without language", "no language", func() { Kleene(nil) }},
		{"wrong digit", "digit", func() { Kleene(eight)("012") }},
		{"level of no tree", "no tree", func() { Level(nil, 2) }},
		{"negative level", "level -1", func() { Level(yes, -1) }},
		{"high level", "level 17", func() { Level(yes, maxLevel+1) }},
		{"not closed", "is not", func() { Level(func(s string) bool { return s != "0" }, 2) }},
		{"levels in the wrong order", "above", func() { Alive(yes, 3, 2) }},
		{"alive on a negative level", "level -1", func() { Alive(yes, -1, 2) }},
		{"wrong search", "wrong search", func() { Search{0, '2'}.Halts("0") }},
		{"negative search", "wrong search", func() { Search{-1, '1'}.Halts("0") }},
		{"search in a wrong node", "digit", func() { Search{0, '1'}.Halts("0a") }},
		{"thin no tree", "no tree", func() { Thin(nil, Search{0, '1'}) }},
		{"thin with a wrong search", "wrong search", func() { Thin(yes, Search{0, '2'}) }},
		{"thin with a negative search", "wrong search", func() { Thin(yes, Search{-1, '1'}) }},
		{"cover of no tree", "no tree", func() { Thirds(nil, 2) }},
		{"wrong limit", "limit", func() { Quarters(yes, -1) }},
		{"interval without end", "two ends", func() { Covers(half) }},
		{"interval in the wrong order", "in order", func() { Covers(back) }},
	} {
		refuse(t, c.name, c.part, c.f)
	}
}
