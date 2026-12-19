package cuho

import (
	"fmt"
	"sort"
	"strings"
)

// A Model is a finite Kripke model with the worlds 0, ..., N-1. Le[w][v] says that w ≤ v; the order is reflexive
// and transitive and has Le[w][v] only for w ≤ v as numbers. Val[w] is the set of the variables forced at w, and it
// grows along the order.
type Model struct {
	N   int
	Le  [][]bool
	Val []map[string]bool
}

// region cuho-forces
// Forces reports whether the world w forces a: a variable by Val, never ⊥, A ∧ B and A ∨ B part by part at w, and
// A → B when every world v ≥ w that forces A forces B.
func (k *Model) Forces(w int, a *Prop) bool {
	switch a.Kind {
	case Atom:
		return k.Val[w][a.Name]
	case Bot:
		return false
	case And:
		return k.Forces(w, a.A) && k.Forces(w, a.B)
	case Or:
		return k.Forces(w, a.A) || k.Forces(w, a.B)
	}
	for v := w; v < k.N; v++ {
		if k.Le[w][v] && k.Forces(v, a.A) && !k.Forces(v, a.B) {
			return false
		}
	}
	return true
}

// endregion

// String writes each world with the variables forced there, and after each world but the least ones the worlds
// directly below it.
func (k *Model) String() string {
	var ws []string
	for v := 0; v < k.N; v++ {
		var vs, below []string
		for x, ok := range k.Val[v] {
			if ok {
				vs = append(vs, x)
			}
		}
		sort.Strings(vs)
		for w := 0; w < v; w++ {
			direct := k.Le[w][v]
			for u := w + 1; u < v && direct; u++ {
				if k.Le[w][u] && k.Le[u][v] {
					direct = false
				}
			}
			if direct {
				below = append(below, fmt.Sprintf("w%d", w))
			}
		}
		s := fmt.Sprintf("w%d", v)
		if len(below) > 0 {
			s += " > " + strings.Join(below, ", ")
		}
		ws = append(ws, s+" {"+strings.Join(vs, " ")+"}")
	}
	return strings.Join(ws, "; ")
}

// tree gives the order of the tree with the root 0 in which the parent of w > 0 is parent[w] < w.
func tree(parent []int) [][]bool {
	n := len(parent)
	le := make([][]bool, n)
	for w := range le {
		le[w] = make([]bool, n)
	}
	for v := 0; v < n; v++ {
		for u := v; ; u = parent[u] {
			le[u][v] = true
			if u == 0 {
				break
			}
		}
	}
	return le
}

// region cuho-kripke
// Countermodel searches the Kripke models whose order is a tree with at most max worlds, fewest worlds first, for
// one whose root does not force a. It gives nil if there is none of that size.
func Countermodel(a *Prop, max int) *Model {
	atoms := Atoms(a)
	for n := 1; n <= max; n++ {
		parent := make([]int, n)
		var found *Model
		var trees func(w int) bool
		trees = func(w int) bool {
			if w == n {
				k := &Model{N: n, Le: tree(parent)}
				found = valuations(k, atoms, a)
				return found != nil
			}
			for p := 0; p < w; p++ {
				parent[w] = p
				if trees(w + 1) {
					return true
				}
			}
			return false
		}
		if trees(1) {
			return found
		}
	}
	return nil
}

// valuations tries each choice of an up-closed set of worlds for each variable.
func valuations(k *Model, atoms []string, a *Prop) *Model {
	var ups []int
	for s := 0; s < 1<<k.N; s++ {
		up := true
		for w := 0; w < k.N && up; w++ {
			for v := 0; v < k.N; v++ {
				if s>>w&1 == 1 && k.Le[w][v] && s>>v&1 == 0 {
					up = false
				}
			}
		}
		if up {
			ups = append(ups, s)
		}
	}
	choice := make([]int, len(atoms))
	var try func(i int) bool
	try = func(i int) bool {
		if i == len(atoms) {
			k.Val = make([]map[string]bool, k.N)
			for w := 0; w < k.N; w++ {
				k.Val[w] = map[string]bool{}
				for j, x := range atoms {
					if choice[j]>>w&1 == 1 {
						k.Val[w][x] = true
					}
				}
			}
			return !k.Forces(0, a)
		}
		for _, s := range ups {
			choice[i] = s
			if try(i + 1) {
				return true
			}
		}
		return false
	}
	if try(0) {
		return k
	}
	return nil
}

// endregion

// region cuho-canonical
// Canonical builds the canonical model of the proof of thm:cuho-kripke-complete for a formula a without ∨: its worlds
// are the sets w of subformulas of a that are closed (each subformula of a that w derives is in w) and do not
// contain ⊥, ordered by inclusion, and a world forces the variables it contains. Derivability w ⊢ B is decided by
// Inhabit on the formula w1 → ... → wk → B. The worlds come in the order of their size, the smallest first.
func Canonical(a *Prop) (*Model, [][]*Prop) {
	sub := Subformulas(a)
	derives := func(w []*Prop, b *Prop) bool {
		g := b
		for i := len(w) - 1; i >= 0; i-- {
			g = Im(w[i], g)
		}
		m, _, _ := Inhabit(g)
		return m != nil
	}
	var worlds [][]*Prop
	var masks []int
	for s := 0; s < 1<<len(sub); s++ {
		var w []*Prop
		for i, b := range sub {
			if s>>i&1 == 1 {
				w = append(w, b)
			}
		}
		ok := true
		for i, b := range sub {
			if s>>i&1 == 0 && derives(w, b) {
				ok = false
				break
			}
		}
		if ok && !derives(w, Falsum()) {
			worlds = append(worlds, w)
			masks = append(masks, s)
		}
	}
	order := make([]int, len(worlds))
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(i, j int) bool { return len(worlds[order[i]]) < len(worlds[order[j]]) })
	k := &Model{N: len(worlds)}
	var ws [][]*Prop
	for _, i := range order {
		ws = append(ws, worlds[i])
		val := map[string]bool{}
		for _, b := range worlds[i] {
			if b.Kind == Atom {
				val[b.Name] = true
			}
		}
		k.Val = append(k.Val, val)
	}
	k.Le = make([][]bool, k.N)
	for x := range k.Le {
		k.Le[x] = make([]bool, k.N)
		for y := range k.Le[x] {
			mx, my := masks[order[x]], masks[order[y]]
			k.Le[x][y] = mx&my == mx
		}
	}
	return k, ws
}

// endregion

// region cuho-negative
// Negative gives the double negation translation of Gödel and Gentzen: p becomes ¬¬p, ⊥ stays, ∧ and → are kept,
// and A ∨ B becomes ¬(¬A' ∧ ¬B'), where A' and B' are the translations of A and B.
func Negative(a *Prop) *Prop {
	switch a.Kind {
	case Atom:
		return Not(Not(a))
	case Bot:
		return a
	case Imp:
		return Im(Negative(a.A), Negative(a.B))
	case And:
		return Cj(Negative(a.A), Negative(a.B))
	}
	return Not(Cj(Not(Negative(a.A)), Not(Negative(a.B))))
}

// endregion

// Twenty are the formulas of Exercise exr:cuho-twenty, all built with →, ∧ and ⊥.
var Twenty = []string{
	"p → p",
	"p → q → p",
	"(p → q → r) → (p → q) → p → r",
	"(p → q) → (q → r) → p → r",
	"((p → q) → p) → p",
	"¬¬p → p",
	"p → ¬¬p",
	"¬¬¬p → ¬p",
	"(p → q) → ¬q → ¬p",
	"(¬q → ¬p) → p → q",
	"p ∧ q → q ∧ p",
	"(p → q ∧ r) → (p → q) ∧ (p → r)",
	"(p ∧ q → r) → p → q → r",
	"(p → q → r) → p ∧ q → r",
	"¬(p ∧ ¬p)",
	"¬¬(¬¬p → p)",
	"(¬¬p → ¬¬q) → ¬¬(p → q)",
	"((p → q) → r) → q → r",
	"(¬p → p) → p",
	"((p → q) → q) → (q → p) → p",
}
