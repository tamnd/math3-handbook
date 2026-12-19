// Package reduce holds the reductions of F5 Chapter 7. Search looks for
// matches of the Post correspondence problem by breadth-first search
// (alg:rice-pcp-search); FromTM builds the instance of a Turing machine
// whose matches spell its halting runs, and ToPCP removes the fixed first
// domino (alg:rice-tm-to-pcp); thue.go rewrites words in a Thue system
// (def:rice-thue-system); and wang.go tiles rectangles with Wang tiles by
// backtracking (alg:rice-wang). Words are strings of bytes: '_' is the blank
// of the package tm, '#' separates configurations, and '*' and '$' are the
// two new letters of ToPCP.
package reduce

import (
	"fmt"
	"sort"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F5/tm"
)

// Domino is a domino with the word Top above and the word Bot below.
type Domino struct {
	Top, Bot string
}

func (d Domino) String() string { return d.Top + "/" + d.Bot }

// Spell is the top word and the bottom word of the sequence sol.
func Spell(inst []Domino, sol []int) (top, bot string) {
	var t, b strings.Builder
	for _, i := range sol {
		t.WriteString(inst[i].Top)
		b.WriteString(inst[i].Bot)
	}
	return t.String(), b.String()
}

// node is a state of the search: the part of the longer word that the
// shorter one has not yet reached, which word is ahead, and how the state
// was reached.
type node struct {
	rest   string
	top    bool
	parent int
	dom    int
}

// extend puts the domino d after the state (rest, top), and reports false
// when the two words disagree.
func extend(rest string, top bool, d Domino) (string, bool, bool) {
	t, b := d.Top, d.Bot
	if top {
		t = rest + t
	} else {
		b = rest + b
	}
	k := min(len(t), len(b))
	if t[:k] != b[:k] {
		return "", false, false
	}
	if len(t) > len(b) {
		return t[k:], true, true
	}
	return b[k:], false, true
}

// Search looks for a match of the instance inst with at most maxLen
// dominoes, in which no word runs ahead of the other by more than maxRest
// letters. If first >= 0, the match must start with the domino first, as in
// the modified problem. The search is breadth-first over the states, so a
// match it returns is as short as possible within the bounds. It returns
// the match, or nil, and the number of states it visited.
func Search(inst []Domino, first, maxLen, maxRest int) ([]int, int) {
	// region search
	var nodes []node
	seen := map[string]bool{}
	var queue []int
	push := func(rest string, top bool, parent, dom int) int {
		key := fmt.Sprintf("%t|%s", top, rest)
		if seen[key] || len(rest) > maxRest {
			return -1
		}
		seen[key] = true
		nodes = append(nodes, node{rest, top, parent, dom})
		queue = append(queue, len(nodes)-1)
		return len(nodes) - 1
	}
	path := func(i int) []int {
		var sol []int
		for ; i >= 0; i = nodes[i].parent {
			sol = append(sol, nodes[i].dom)
		}
		for a, b := 0, len(sol)-1; a < b; a, b = a+1, b-1 {
			sol[a], sol[b] = sol[b], sol[a]
		}
		return sol
	}
	for i, d := range inst {
		if first >= 0 && i != first {
			continue
		}
		if rest, top, ok := extend("", true, d); ok {
			if rest == "" {
				return []int{i}, 1
			}
			push(rest, top, -1, i)
		}
	}
	for depth := 1; depth < maxLen && len(queue) > 0; depth++ {
		level := queue
		queue = nil
		for _, n := range level {
			for i, d := range inst {
				rest, top, ok := extend(nodes[n].rest, nodes[n].top, d)
				if !ok {
					continue
				}
				if rest == "" {
					return append(path(n), i), len(nodes)
				}
				push(rest, top, n, i)
			}
		}
	}
	return nil, len(nodes)
	// endregion search
}

// Alphabet is the tape alphabet of m on the input w: the blank, the
// letters of w and the letters that its rows read or write, sorted.
func Alphabet(m *tm.Machine, w string) []byte {
	set := map[byte]bool{tm.Blank: true}
	for i := 0; i < len(w); i++ {
		set[w[i]] = true
	}
	for k, a := range m.Delta {
		set[k.Sym] = true
		set[a.Write] = true
	}
	var g []byte
	for c := range set {
		g = append(g, c)
	}
	sort.Slice(g, func(i, j int) bool { return g[i] < g[j] })
	return g
}

func letter(q string) byte {
	if len(q) != 1 || q[0] == '#' || q[0] == '*' || q[0] == '$' || q[0] == tm.Blank {
		panic("reduce: a state must be one letter other than # * $ _: " + q)
	}
	return q[0]
}

// FromTM is the instance of the modified problem for the machine m and
// the input w, with the first domino at index 0. Its matches spell the runs
// of m on w that enter the state m.Halt. The states of m must be single
// letters that are not tape symbols.
func FromTM(m *tm.Machine, w string) []Domino {
	g := Alphabet(m, w)
	for _, q := range m.States() {
		for _, c := range g {
			if letter(q) == c {
				panic("reduce: the state " + q + " is also a tape symbol")
			}
		}
	}
	if w == "" {
		w = string(tm.Blank)
	}
	s := func(b ...byte) string { return string(b) }
	h := letter(m.Halt)
	inst := []Domino{{"#", "#" + m.Start + w + "#"}}
	for _, a := range g {
		inst = append(inst, Domino{s(a), s(a)})
	}
	inst = append(inst, Domino{"#", "#"}, Domino{"#", s(tm.Blank, '#')})
	keys := make([]tm.Key, 0, len(m.Delta))
	for k := range m.Delta {
		keys = append(keys, k)
	}
	sort.Slice(keys, func(i, j int) bool {
		if keys[i].State != keys[j].State {
			return keys[i].State < keys[j].State
		}
		return keys[i].Sym < keys[j].Sym
	})
	// region fromtm
	for _, k := range keys {
		q, a, act := letter(k.State), k.Sym, m.Delta[k]
		p, b := letter(act.Next), act.Write
		if act.Move == tm.R {
			inst = append(inst, Domino{s(q, a), s(b, p)})
			continue
		}
		for _, c := range g {
			inst = append(inst, Domino{s(c, q, a), s(p, c, b)})
		}
		inst = append(inst, Domino{s('#', q, a), s('#', p, tm.Blank, b)})
	}
	for _, a := range g {
		inst = append(inst, Domino{s(a, h), s(h)}, Domino{s(h, a), s(h)})
	}
	inst = append(inst, Domino{s(h, '#', '#'), "#"})
	// endregion fromtm
	return inst
}

func star(w string, before bool) string {
	var b strings.Builder
	for i := 0; i < len(w); i++ {
		if before {
			b.WriteByte('*')
		}
		b.WriteByte(w[i])
		if !before {
			b.WriteByte('*')
		}
	}
	return b.String()
}

// ToPCP turns an instance of the modified problem with the first domino at
// index 0 into an instance of the problem itself: a star goes before each
// letter on top and after each letter below, the first domino gets one more
// star in front of its bottom word, and the domino */$ ... $ closes the match.
// The new instance has the special first domino at index 0, then the old
// dominoes in their order, then the closing domino.
func ToPCP(mpcp []Domino) []Domino {
	out := []Domino{{star(mpcp[0].Top, true), "*" + star(mpcp[0].Bot, false)}}
	for _, d := range mpcp {
		out = append(out, Domino{star(d.Top, true), star(d.Bot, false)})
	}
	return append(out, Domino{"*$", "$"})
}
