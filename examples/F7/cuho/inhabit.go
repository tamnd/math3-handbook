package cuho

import (
	"fmt"
	"sort"
	"strings"
)

// A Node is a node of the search tree of Inhabit: the goal Γ ⊢ A, with Γ written as a set of formulas, what was
// tried for it, and the nodes of its subgoals.
type Node struct {
	Goal string
	Note string
	Kids []*Node
}

// String writes the search tree, each subgoal one step further in.
func (n *Node) String() string {
	var b strings.Builder
	var walk func(n *Node, depth int)
	walk = func(n *Node, depth int) {
		fmt.Fprintf(&b, "%s%s   %s\n", strings.Repeat("  ", depth), n.Goal, n.Note)
		for _, k := range n.Kids {
			walk(k, depth+1)
		}
	}
	walk(n, 0)
	return b.String()
}

// An elimination path of a formula H: the eliminations that take a proof of H to a proof of the target. Each step
// is an argument of the given type (→E), or fst or snd (∧E).
type step struct {
	kind string // "arg", "fst" or "snd"
	arg  *Prop
}

type path struct {
	steps  []step
	target *Prop
}

func paths(h *Prop) []path {
	out := []path{{nil, h}}
	switch h.Kind {
	case Imp:
		for _, q := range paths(h.B) {
			out = append(out, path{append([]step{{"arg", h.A}}, q.steps...), q.target})
		}
	case And:
		for _, q := range paths(h.A) {
			out = append(out, path{append([]step{{"fst", nil}}, q.steps...), q.target})
		}
		for _, q := range paths(h.B) {
			out = append(out, path{append([]step{{"snd", nil}}, q.steps...), q.target})
		}
	}
	return out
}

func key(g Context, a *Prop) string {
	set := map[string]bool{}
	for _, b := range g {
		set[b.Type.String()] = true
	}
	var s []string
	for k := range set {
		s = append(s, k)
	}
	sort.Strings(s)
	return strings.TrimSpace(strings.Join(s, ", ")+" ⊢ ") + " " + a.String()
}

// region cuho-inhabit
// Inhabit searches for a closed term of the type a, a formula built with →, ∧ and ⊥. It gives the term, or nil if
// there is none, and the search tree. A goal Γ ⊢ A → B becomes Γ, x : A ⊢ B, and Γ ⊢ A ∧ B becomes two goals. For
// a goal Γ ⊢ p with p a variable or ⊥, each y : H of Γ is tried with each way of eliminating H down to p, or down
// to ⊥ followed by abort, the latest y first, and the arguments become goals in the same Γ. A goal that is already
// on the path from the root fails.
func Inhabit(a *Prop) (*Term, *Node, error) {
	for _, b := range Subformulas(a) {
		if b.Kind == Or {
			return nil, nil, fmt.Errorf("the search is for formulas without ∨")
		}
	}
	onPath := map[string]bool{}
	var search func(g Context, a *Prop) (*Term, *Node)
	search = func(g Context, a *Prop) (*Term, *Node) {
		k := key(g, a)
		n := &Node{Goal: k}
		if onPath[k] {
			n.Note = "repeats a goal above: fail"
			return nil, n
		}
		onPath[k] = true
		defer delete(onPath, k)
		switch a.Kind {
		case Imp:
			x := fmt.Sprintf("x%d", len(g)+1)
			m, kid := search(g.extend(x, a.A), a.B)
			n.Kids = []*Node{kid}
			if m == nil {
				n.Note = "λ" + x + ": fail"
				return nil, n
			}
			n.Note = "λ" + x
			return La(x, a.A, m), n
		case And:
			m1, k1 := search(g, a.A)
			n.Kids = []*Node{k1}
			if m1 == nil {
				n.Note = "pair: fail"
				return nil, n
			}
			m2, k2 := search(g, a.B)
			n.Kids = append(n.Kids, k2)
			if m2 == nil {
				n.Note = "pair: fail"
				return nil, n
			}
			n.Note = "pair"
			return &Term{Kind: Pair, M: m1, N: m2}, n
		}
		var tried []string
		for i := len(g) - 1; i >= 0; i-- {
			b := g[i]
			for _, q := range paths(b.Type) {
				abort := false
				switch {
				case Equal(q.target, a):
				case q.target.Kind == Bot && a.Kind != Bot:
					abort = true
				default:
					continue
				}
				m := Va(b.Name)
				ok := true
				for _, s := range q.steps {
					switch s.kind {
					case "fst":
						m = &Term{Kind: Fst, M: m}
					case "snd":
						m = &Term{Kind: Snd, M: m}
					default:
						arg, kid := search(g, s.arg)
						n.Kids = append(n.Kids, kid)
						if arg == nil {
							ok = false
						} else {
							m = Ap(m, arg)
						}
					}
					if !ok {
						break
					}
				}
				if abort {
					m = &Term{Kind: Abort, T: a, M: m}
				}
				tried = append(tried, b.Name)
				if ok {
					n.Note = "try " + strings.Join(tried, ", then ") + ": " + m.String()
					return m, n
				}
			}
		}
		if len(tried) == 0 {
			n.Note = "no hypothesis ends in " + a.String() + ": fail"
		} else {
			n.Note = "try " + strings.Join(tried, ", then ") + ": fail"
		}
		return nil, n
	}
	m, root := search(nil, a)
	return m, root, nil
}

// endregion
