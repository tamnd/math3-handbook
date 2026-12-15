// Package instances is a small model of instance search, as in Section 4.4
// of F4 Formal Mathematics.
//
// A goal is a class applied to types, such as Module ℝ (Fin 3 → ℝ). A rule
// is an instance: a head, which may hold variables such as ?R, and a list of
// goals that it needs. The search tries the rules in the order of the table.
// When the head of a rule matches the goal, it searches for each goal that
// the rule needs, depth first. If one of them fails, it goes back and tries
// the next rule. It keeps a table of the goals that it has solved, so that a
// goal is solved once.
//
// The rules of a test are a toy table with names in the style of Mathlib.
// They are not the instances of Mathlib.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package instances

import (
	"fmt"
	"io"
	"strings"
)

// Term is a type or a class goal: a head applied to arguments. A head that
// starts with "?" is a variable of a rule. The head "→" is the function type.
type Term struct {
	Head string
	Args []*Term
}

// C builds a term from a head and its arguments.
func C(head string, args ...*Term) *Term { return &Term{Head: head, Args: args} }

// V builds a variable of a rule.
func V(name string) *Term { return &Term{Head: "?" + name} }

// Arrow builds the function type a → b.
func Arrow(a, b *Term) *Term { return C("→", a, b) }

func (t *Term) String() string {
	if t.Head == "→" {
		left := t.Args[0].String()
		if t.Args[0].Head == "→" {
			left = "(" + left + ")"
		}
		return left + " → " + t.Args[1].String()
	}
	parts := []string{t.Head}
	for _, a := range t.Args {
		parts = append(parts, paren(a))
	}
	return strings.Join(parts, " ")
}

func paren(t *Term) string {
	if len(t.Args) > 0 {
		return "(" + t.String() + ")"
	}
	return t.String()
}

// Rule is an instance: Name gives Head when each goal of Needs has an
// instance. Each variable of Needs must appear in Head.
type Rule struct {
	Name  string
	Head  *Term
	Needs []*Term
}

// Node is a step of a derivation: the goal, the rule that solved it, and the
// derivations of the goals that the rule needed. Again is true when the goal
// was solved before, and the node only refers to that earlier derivation.
type Node struct {
	Goal  *Term
	Rule  string
	Kids  []*Node
	Again bool
}

// region match
// match extends s so that the pattern p becomes the goal g, which has no
// variables. It returns false when there is no such extension.
func match(p, g *Term, s map[string]*Term) bool {
	if strings.HasPrefix(p.Head, "?") {
		if old, ok := s[p.Head]; ok {
			return old.String() == g.String()
		}
		s[p.Head] = g
		return true
	}
	if p.Head != g.Head || len(p.Args) != len(g.Args) {
		return false
	}
	for i := range p.Args {
		if !match(p.Args[i], g.Args[i], s) {
			return false
		}
	}
	return true
}

// endregion

// subst puts the values of s in place of the variables of t.
func subst(t *Term, s map[string]*Term) *Term {
	if v, ok := s[t.Head]; ok {
		return v
	}
	out := &Term{Head: t.Head}
	for _, a := range t.Args {
		out.Args = append(out.Args, subst(a, s))
	}
	return out
}

// Searcher holds the table of rules, the table of solved goals, and the
// number of rules that it has tried.
type Searcher struct {
	Rules  []Rule
	Tried  int
	solved map[string]bool
}

// MaxDepth bounds the depth of a derivation, so that a cycle of rules ends.
const MaxDepth = 12

// region search
// Search finds a derivation of goal, or returns false when none exists.
func (s *Searcher) Search(goal *Term) (*Node, bool) {
	if s.solved == nil {
		s.solved = map[string]bool{}
	}
	return s.search(goal, 0)
}

func (s *Searcher) search(goal *Term, depth int) (*Node, bool) {
	if s.solved[goal.String()] {
		return &Node{Goal: goal, Again: true}, true
	}
	if depth > MaxDepth {
		return nil, false
	}
	for _, r := range s.Rules {
		sub := map[string]*Term{}
		if !match(r.Head, goal, sub) {
			continue
		}
		s.Tried++
		node := &Node{Goal: goal, Rule: r.Name}
		ok := true
		for _, need := range r.Needs {
			kid, found := s.search(subst(need, sub), depth+1)
			if !found {
				ok = false
				break
			}
			node.Kids = append(node.Kids, kid)
		}
		if ok {
			s.solved[goal.String()] = true
			return node, true
		}
	}
	return nil, false
}

// endregion

// Print writes the derivation as a tree, one goal on each line.
func (n *Node) Print(w io.Writer) {
	n.print(w, 0)
}

func (n *Node) print(w io.Writer, depth int) {
	pad := strings.Repeat("  ", depth)
	if n.Again {
		fmt.Fprintf(w, "%s%s  (found before)\n", pad, n.Goal)
		return
	}
	fmt.Fprintf(w, "%s%s  by %s\n", pad, n.Goal, n.Rule)
	for _, k := range n.Kids {
		k.print(w, depth+1)
	}
}
