package reduce

import (
	"strings"

	"github.com/tamnd/math3-handbook/examples/F5/tm"
)

// Rule is a rule u -> v of a semi-Thue system. In a Thue system the rule
// may be used in both directions.
type Rule struct {
	L, R string
}

// Next lists the words that one use of a rule of sys, from left to right,
// makes from x, in the order of the rules and then of the positions.
func Next(sys []Rule, x string) []string {
	var out []string
	for _, r := range sys {
		for i := 0; i+len(r.L) <= len(x); i++ {
			if x[i:i+len(r.L)] == r.L {
				out = append(out, x[:i]+r.R+x[i+len(r.L):])
			}
		}
	}
	return out
}

// Reverse is the system with every rule turned round.
func Reverse(sys []Rule) []Rule {
	out := make([]Rule, len(sys))
	for i, r := range sys {
		out[i] = Rule{r.R, r.L}
	}
	return out
}

// ThueFromTM is the semi-Thue system of the machine m. A configuration
// u q v is the word [uqv], and each rule carries out a step of m: q] -> q_]
// gives the head a blank to read at the right end, q a -> b p is a move
// right, c q a -> p c b and [q a -> [p _ b are moves left, and in the
// halting state h the rules h a -> h and a h] -> h] erase the tape. On every
// word with one state, at most one rule applies, at one place, so the system
// is deterministic there.
func ThueFromTM(m *tm.Machine) []Rule {
	// region thue
	g := Alphabet(m, "")
	h := letter(m.Halt)
	s := func(b ...byte) string { return string(b) }
	var sys []Rule
	for _, q := range m.States() {
		if letter(q) != h {
			sys = append(sys, Rule{s(letter(q), ']'), s(letter(q), tm.Blank, ']')})
		}
	}
	for _, row := range m.Rows() {
		f := strings.Fields(row)
		q, a, b, p := f[0][0], f[1][0], f[2][0], f[4][0]
		if f[3] == "R" {
			sys = append(sys, Rule{s(q, a), s(b, p)})
			continue
		}
		for _, c := range g {
			sys = append(sys, Rule{s(c, q, a), s(p, c, b)})
		}
		sys = append(sys, Rule{s('[', q, a), s('[', p, tm.Blank, b)})
	}
	for _, a := range g {
		sys = append(sys, Rule{s(h, a), s(h)})
	}
	for _, a := range g {
		sys = append(sys, Rule{s(a, h, ']'), s(h, ']')})
	}
	return sys
	// endregion thue
}

// Derive applies the rules of sys from x for at most limit steps, always
// the first rewrite that Next lists, and returns the words met, x first.
func Derive(sys []Rule, x string, limit int) []string {
	out := []string{x}
	for range limit {
		n := Next(sys, x)
		if len(n) == 0 {
			break
		}
		x = n[0]
		out = append(out, x)
	}
	return out
}

// Equal searches for a chain of rewrites from x to y in the Thue system
// sys, with rules used in both directions, through words of at most maxLen
// letters. It returns the chain, x first and y last, or nil when there is
// none within the bound.
func Equal(sys []Rule, x, y string, maxLen int) []string {
	both := append(append([]Rule{}, sys...), Reverse(sys)...)
	parent := map[string]string{x: ""}
	queue := []string{x}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		if u == y {
			var chain []string
			for ; u != ""; u = parent[u] {
				chain = append([]string{u}, chain...)
			}
			return chain
		}
		for _, v := range Next(both, u) {
			if _, ok := parent[v]; !ok && len(v) <= maxLen {
				parent[v] = u
				queue = append(queue, v)
			}
		}
	}
	return nil
}
