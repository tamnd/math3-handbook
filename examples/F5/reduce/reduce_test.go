package reduce

import (
	"fmt"
	"math/rand"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/tm"
)

// The instance of fig:rice-pcp.
var small = []Domino{{"a", "ab"}, {"b", "ca"}, {"ca", "a"}, {"abc", "c"}}

func TestSearchSmall(t *testing.T) {
	sol, _ := Search(small, -1, 20, 20)
	top, bot := Spell(small, sol)
	if top != bot || fmt.Sprint(sol) != "[0 1 2 0 3]" || top != "abcaaabc" {
		t.Fatalf("match %v: %s / %s", sol, top, bot)
	}
	// Without the domino abc/c the bottom word stays ahead for ever.
	if sol, _ := Search(small[:3], -1, 30, 30); sol != nil {
		t.Fatalf("match %v without abc/c", sol)
	}
}

// configs splits a word #C0#C1#...# into its configurations, with the
// blanks at both ends removed.
func configs(w string) []string {
	var out []string
	for _, c := range strings.Split(strings.Trim(w, "#"), "#") {
		out = append(out, strings.Trim(c, "_"))
	}
	return out
}

func TestFromTM(t *testing.T) {
	m := tm.Champion2()
	inst := FromTM(m, "")
	if len(inst) != 18 {
		t.Fatalf("%d dominoes: %v", len(inst), inst)
	}
	sol, _ := Search(inst, 0, 200, 40)
	if sol == nil {
		t.Fatal("no match for BB2")
	}
	top, bot := Spell(inst, sol)
	if top != bot {
		t.Fatalf("%s / %s", top, bot)
	}
	got := configs(top)
	tr := m.Trace("", 100)
	for i, c := range tr {
		want := strings.Trim(strings.ReplaceAll(c, " ", ""), "_")
		if got[i] != want {
			t.Fatalf("configuration %d: %q, run %q", i, got[i], want)
		}
	}
	t.Logf("BB2: %d dominoes in the match, %d letters: %s", len(sol), len(top), top)

	// A machine that runs right for ever has no match within the bounds.
	loop := tm.New("loop", "A", "H", "A _ _ R A")
	if sol, _ := Search(FromTM(loop, ""), 0, 60, 40); sol != nil {
		t.Fatalf("match for a machine that never halts: %v", sol)
	}
}

func TestToPCP(t *testing.T) {
	mp := FromTM(tm.Champion2(), "")
	msol, _ := Search(mp, 0, 200, 40)
	p := ToPCP(mp)
	sol, n := Search(p, -1, 200, 80)
	if sol == nil || sol[0] != 0 || len(sol) != len(msol)+1 {
		t.Fatalf("PCP match %v, modified match of length %d", sol, len(msol))
	}
	top, bot := Spell(p, sol)
	if top != bot {
		t.Fatalf("%s / %s", top, bot)
	}
	mtop, _ := Spell(mp, msol)
	if strings.ReplaceAll(strings.TrimSuffix(top, "*$"), "*", "") != mtop {
		t.Fatalf("PCP word %s, modified word %s", top, mtop)
	}
	t.Logf("PCP of BB2: %d dominoes, %d letters, %d states", len(sol), len(top), n)
}

// TestUnary checks prop:rice-pcp-unary on random instances over one letter:
// a match exists exactly when some domino has equal lengths, or one has a
// longer top and another a longer bottom.
func TestUnary(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for range 300 {
		k := 1 + rng.Intn(3)
		inst := make([]Domino, k)
		eq, up, down := false, false, false
		for i := range inst {
			a, b := 1+rng.Intn(5), 1+rng.Intn(5)
			inst[i] = Domino{strings.Repeat("a", a), strings.Repeat("a", b)}
			eq, up, down = eq || a == b, up || a > b, down || a < b
		}
		sol, _ := Search(inst, -1, 12, 30)
		if (sol != nil) != (eq || (up && down)) {
			t.Fatalf("%v: match %v", inst, sol)
		}
	}
}

func TestThue(t *testing.T) {
	m := tm.Champion2()
	sys := ThueFromTM(m)
	chain := Derive(sys, "[A]", 100)
	for _, x := range chain {
		if n := Next(sys, x); len(n) > 1 {
			t.Fatalf("%s has %d successors: %v", x, len(n), n)
		}
	}
	if chain[len(chain)-1] != "[H]" {
		t.Fatalf("chain %v", chain)
	}
	t.Logf("BB2: %d rules, %d rewrites: %v", len(sys), len(chain)-1, chain)
	if c := Equal(sys, "[A]", "[H]", 9); len(c) != len(chain) {
		t.Fatalf("Equal gives %v", c)
	}
	loop := tm.New("loop", "A", "H", "A _ _ R A")
	if c := Equal(ThueFromTM(loop), "[A]", "[H]", 12); c != nil {
		t.Fatalf("loop: %v", c)
	}
}

func TestWang(t *testing.T) {
	ts := Counter()
	rows, cols := 8, 4
	g, n := Tiling(ts, rows, cols, "0000", strings.Repeat("1", rows), 10)
	if n != 1 {
		t.Fatalf("%d tilings", n)
	}
	for r := range rows {
		v := 0
		for c := range cols {
			v = 2*v + int(ts[g[r][c]].N-'0')
		}
		if v != r+1 {
			t.Fatalf("row %d reads %d", r, v)
		}
	}
	if _, n := Tiling(ts, 3, 3, "", "", 1000); n != 64 {
		t.Fatalf("%d free tilings of 3 by 3", n)
	}
}
