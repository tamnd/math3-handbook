// Package univ holds the programs of F7 Type Theory, Chapter 10: a checker
// for universe level expressions, the subsingleton test that decides which
// inductive propositions eliminate into every sort, and Hurkens's paradox
// run in a pure type system with Type : Type.
package univ

import (
	"fmt"
	"sort"
	"strconv"
	"strings"
)

// Level is a level expression: 0, a variable u, l + 1, max l m or imax l m.
type Level struct {
	Op   string // "0", "var", "succ", "max", "imax"
	Name string
	L, M *Level
}

func Zero() *Level            { return &Level{Op: "0"} }
func Var(u string) *Level     { return &Level{Op: "var", Name: u} }
func Succ(l *Level) *Level    { return &Level{Op: "succ", L: l} }
func Max(l, m *Level) *Level  { return &Level{Op: "max", L: l, M: m} }
func IMax(l, m *Level) *Level { return &Level{Op: "imax", L: l, M: m} }

func (l *Level) String() string {
	switch l.Op {
	case "0":
		return "0"
	case "var":
		return l.Name
	case "succ":
		k, b := 1, l.L
		for b.Op == "succ" {
			k, b = k+1, b.L
		}
		if b.Op == "0" {
			return strconv.Itoa(k)
		}
		return fmt.Sprintf("%s+%d", b.paren(), k)
	}
	return l.Op + " " + l.L.paren() + " " + l.M.paren()
}

func (l *Level) paren() string {
	if l.Op == "max" || l.Op == "imax" || (l.Op == "succ" && l.String()[0] > '9') {
		return "(" + l.String() + ")"
	}
	return l.String()
}

// ParseLevel reads a level such as "imax u (v+1)", "max u 1" or "u+2".
func ParseLevel(src string) (*Level, error) {
	r := strings.NewReplacer("(", " ( ", ")", " ) ", "+", " + ")
	p := &lparser{toks: strings.Fields(r.Replace(src))}
	l, err := p.level()
	if err == nil && p.i < len(p.toks) {
		err = fmt.Errorf("univ: unexpected %q", p.toks[p.i])
	}
	return l, err
}

// MustLevel is ParseLevel for levels known to be well formed.
func MustLevel(src string) *Level {
	l, err := ParseLevel(src)
	if err != nil {
		panic(err)
	}
	return l
}

type lparser struct {
	toks []string
	i    int
}

func (p *lparser) next() string {
	if p.i < len(p.toks) {
		p.i++
		return p.toks[p.i-1]
	}
	return ""
}

func (p *lparser) level() (*Level, error) {
	var l *Level
	var err error
	switch t := p.next(); t {
	case "max", "imax":
		var a, b *Level
		if a, err = p.atom(); err == nil {
			b, err = p.atom()
		}
		if t == "max" {
			l = Max(a, b)
		} else {
			l = IMax(a, b)
		}
	default:
		p.i--
		l, err = p.atom()
	}
	return l, err
}

func (p *lparser) atom() (*Level, error) {
	var l *Level
	switch t := p.next(); {
	case t == "(":
		var err error
		if l, err = p.level(); err != nil {
			return nil, err
		}
		if p.next() != ")" {
			return nil, fmt.Errorf("univ: want )")
		}
	case t == "":
		return nil, fmt.Errorf("univ: want a level")
	case t[0] >= '0' && t[0] <= '9':
		k, err := strconv.Atoi(t)
		if err != nil {
			return nil, err
		}
		l = Zero()
		for ; k > 0; k-- {
			l = Succ(l)
		}
	default:
		l = Var(t)
	}
	for p.i < len(p.toks) && p.toks[p.i] == "+" {
		p.i++
		k, err := strconv.Atoi(p.next())
		if err != nil {
			return nil, err
		}
		for ; k > 0; k-- {
			l = Succ(l)
		}
	}
	return l, nil
}

// Vars lists the variables of l in order.
func (l *Level) Vars() []string {
	seen := map[string]bool{}
	var walk func(*Level)
	walk = func(l *Level) {
		switch l.Op {
		case "var":
			seen[l.Name] = true
		case "succ":
			walk(l.L)
		case "max", "imax":
			walk(l.L)
			walk(l.M)
		}
	}
	walk(l)
	var vs []string
	for v := range seen {
		vs = append(vs, v)
	}
	sort.Strings(vs)
	return vs
}

// Norm is a level with no imax, in one case of the variables: the largest of
// a constant C and of u + Off[u] for the variables u in Off, each of which is
// at least 1 in the case. C is dropped (set to 0) when some u + k is always
// at least C, that is when k + 1 ≥ C.
type Norm struct {
	C   int
	Off map[string]int
}

// norm puts l in normal form in one case: zero holds the variables that are
// 0, and the others are at least 1. In such a case imax l m is 0 when m is
// 0, and max l m otherwise.
func norm(l *Level, zero map[string]bool) Norm {
	switch l.Op {
	case "0":
		return Norm{0, map[string]int{}}
	case "var":
		if zero[l.Name] {
			return Norm{0, map[string]int{}}
		}
		return Norm{0, map[string]int{l.Name: 0}}
	case "succ":
		n := norm(l.L, zero)
		off := map[string]int{}
		for u, k := range n.Off {
			off[u] = k + 1
		}
		c := n.C + 1
		if len(n.Off) > 0 && n.C == 0 {
			c = 0
		}
		return tidy(Norm{c, off})
	case "imax":
		if m := norm(l.M, zero); m.C == 0 && len(m.Off) == 0 {
			return m
		}
	}
	a, b := norm(l.L, zero), norm(l.M, zero)
	off := map[string]int{}
	for _, n := range []Norm{a, b} {
		for u, k := range n.Off {
			if k0, ok := off[u]; !ok || k > k0 {
				off[u] = k
			}
		}
	}
	return tidy(Norm{max(a.C, b.C), off})
}

func tidy(n Norm) Norm {
	for _, k := range n.Off {
		if k+1 >= n.C {
			n.C = 0
		}
	}
	return n
}

// leq decides a ≤ b for every value of the variables in the case: each
// u + k of a needs u + k' in b with k' ≥ k, and the constant of a needs a
// constant of b, or some v + k' of b with k' + 1, at least as large.
// region univ-levels
func leq(a, b Norm) bool {
	for u, k := range a.Off {
		if k2, ok := b.Off[u]; !ok || k2 < k {
			return false
		}
	}
	if a.C == 0 || b.C >= a.C {
		return true
	}
	for _, k := range b.Off {
		if k+1 >= a.C {
			return true
		}
	}
	return false
}

// endregion

func (n Norm) String() string {
	var us []string
	for u := range n.Off {
		us = append(us, u)
	}
	sort.Strings(us)
	var parts []string
	if n.C > 0 || len(us) == 0 {
		parts = append(parts, strconv.Itoa(n.C))
	}
	for _, u := range us {
		if n.Off[u] == 0 {
			parts = append(parts, u)
		} else {
			parts = append(parts, fmt.Sprintf("%s+%d", u, n.Off[u]))
		}
	}
	if len(parts) == 1 {
		return parts[0]
	}
	return "max(" + strings.Join(parts, ", ") + ")"
}

// Leq decides whether l ≤ m for all values of the variables. It splits on
// each variable, 0 or a successor, and compares the normal forms in each
// case. The trace has one line per case.
func Leq(l, m *Level) (bool, []string) {
	vs := Max(l, m).Vars()
	ok := true
	var trace []string
	for mask := 0; mask < 1<<len(vs); mask++ {
		zero := map[string]bool{}
		var cs []string
		for i, v := range vs {
			if mask&(1<<i) != 0 {
				zero[v] = true
				cs = append(cs, v+"=0")
			} else {
				cs = append(cs, v+"≥1")
			}
		}
		a, b := norm(l, zero), norm(m, zero)
		r := leq(a, b)
		ok = ok && r
		verdict := "yes"
		if !r {
			verdict = "no"
		}
		c := strings.Join(cs, " ")
		if c == "" {
			c = "no variables"
		}
		trace = append(trace, fmt.Sprintf("%s: %s ≤ %s %s", c, a, b, verdict))
	}
	return ok, trace
}

// Equiv decides whether l and m are equal for all values of the variables.
func Equiv(l, m *Level) bool {
	a, _ := Leq(l, m)
	b, _ := Leq(m, l)
	return a && b
}
