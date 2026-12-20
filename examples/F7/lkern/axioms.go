package lkern

import (
	"fmt"
	"sort"
	"strings"
)

// region lkern-deps
// Deps gives the constants that the declaration d uses, as #print axioms
// follows them.
func Deps(d *Decl) []Name {
	var out []Name
	add := func(n Name) { out = append(out, n) }
	if d.Kind != Quot {
		Consts(d.Type, add)
	}
	switch d.Kind {
	case Def, Thm, Opaque:
		Consts(d.Value, add)
	case Inductive:
		out = append(out, d.Ctors...)
	}
	return out
}

// endregion

// Axioms gives, for each declaration of the environment, the axioms in
// its closure under Deps, sorted as Lean sorts names. It finds the
// strongly connected components of the graph of Deps by Tarjan's method,
// so that each component is finished once and a cycle, such as an
// inductive type and its constructors, gets one set for all its members.
func Axioms(e *Env) map[string][]Name {
	index := map[string]int{}
	low := map[string]int{}
	on := map[string]bool{}
	var stack []string
	comp := map[string]map[string]Name{}
	next := 0
	var visit func(s string)
	visit = func(s string) {
		index[s], low[s] = next, next
		next++
		stack = append(stack, s)
		on[s] = true
		d := e.ByName[s]
		own := map[string]Name{}
		if d.Kind == Axiom {
			own[s] = d.Name
		}
		var deps []string
		for _, n := range Deps(d) {
			t := n.String()
			if _, ok := e.ByName[t]; !ok {
				continue // a constant the export does not declare
			}
			deps = append(deps, t)
			if _, seen := index[t]; !seen {
				visit(t)
				low[s] = min(low[s], low[t])
			} else if on[t] {
				low[s] = min(low[s], index[t])
			}
		}
		comp[s] = own
		if low[s] != index[s] {
			return
		}
		// s is the root of a component: pop it, and merge the axioms of
		// its members and of the finished components they point to.
		var members []string
		for {
			t := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			on[t] = false
			members = append(members, t)
			if t == s {
				break
			}
		}
		set := map[string]Name{}
		for _, t := range members {
			for k, n := range comp[t] {
				set[k] = n
			}
			for _, n := range Deps(e.ByName[t]) {
				u := n.String()
				if c, ok := comp[u]; ok && !on[u] {
					for k, a := range c {
						set[k] = a
					}
				}
			}
		}
		for _, t := range members {
			comp[t] = set
		}
	}
	for _, d := range e.Decls {
		if _, seen := index[d.Name.String()]; !seen {
			visit(d.Name.String())
		}
	}
	out := map[string][]Name{}
	for s, set := range comp {
		var ns []Name
		for _, n := range set {
			ns = append(ns, n)
		}
		sort.Slice(ns, func(i, j int) bool { return Cmp(ns[i], ns[j]) < 0 })
		out[s] = ns
	}
	return out
}

// PrintAxioms prints the line of #print axioms for the constant s.
func PrintAxioms(s string, axs []Name) string {
	if len(axs) == 0 {
		return fmt.Sprintf("'%s' does not depend on any axioms", s)
	}
	ss := make([]string, len(axs))
	for i, a := range axs {
		ss[i] = a.String()
	}
	return fmt.Sprintf("'%s' depends on axioms: [%s]", s, strings.Join(ss, ", "))
}
