// Package termmodel computes a finite part of the term model of F2, Chapter 7. For a finite set of closed equations
// it lists the closed terms up to a given depth and splits them into the classes of the terms that the equations
// prove equal, by congruence closure with a union-find structure (Algorithm alg:henk-congruence-closure).
package termmodel

import (
	"fmt"
	"slices"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// Depth is the depth of a term: 0 for a constant symbol or a variable, and one more than the largest depth of an
// argument otherwise.
func Depth(t *fol.Term) int {
	d := -1
	for _, a := range t.Args {
		d = max(d, Depth(a))
	}
	return d + 1
}

// Terms lists the closed terms of the language with depth at most d. Each term comes after its arguments, and the
// terms of one depth are in the order of their function symbols and then of their arguments.
func Terms(lang *fol.Language, d int) []*fol.Term {
	syms := make([]string, 0, len(lang.Funcs))
	for f := range lang.Funcs {
		syms = append(syms, f)
	}
	slices.Sort(syms)
	var terms []*fol.Term
	for _, f := range syms {
		if lang.Funcs[f] == 0 {
			terms = append(terms, fol.F(f))
		}
	}
	for k := 1; k <= d; k++ {
		lower := slices.Clone(terms) // the terms of depth less than k
		for _, f := range syms {
			n := lang.Funcs[f]
			if n == 0 {
				continue
			}
			for _, args := range tuples(lower, n) {
				if t := fol.F(f, args...); Depth(t) == k {
					terms = append(terms, t)
				}
			}
		}
	}
	return terms
}

// tuples lists the n-tuples of elements of ts, the first entry changing slowest.
func tuples(ts []*fol.Term, n int) [][]*fol.Term {
	out := [][]*fol.Term{{}}
	for range n {
		var next [][]*fol.Term
		for _, p := range out {
			for _, t := range ts {
				next = append(next, append(slices.Clone(p), t))
			}
		}
		out = next
	}
	return out
}

// region uf
// A UF is a union-find structure on the numbers 0 to n-1. Each class is a tree, parent[i] is the parent of i, and
// the root of the tree is the representative of the class.
type UF struct{ parent []int }

func NewUF(n int) *UF {
	u := &UF{parent: make([]int, n)}
	for i := range u.parent {
		u.parent[i] = i
	}
	return u
}

// Find returns the representative of the class of i, and then points each number on the path from i at it.
func (u *UF) Find(i int) int {
	r := i
	for u.parent[r] != r {
		r = u.parent[r]
	}
	for u.parent[i] != r {
		u.parent[i], i = r, u.parent[i]
	}
	return r
}

// Union merges the classes of i and j, with the smaller representative as the new one, and reports whether the
// classes were different.
func (u *UF) Union(i, j int) bool {
	a, b := u.Find(i), u.Find(j)
	if a == b {
		return false
	}
	u.parent[max(a, b)] = min(a, b)
	return true
}

// endregion

// A Model is the result of Closure: the closed terms of depth at most D and the partition of them into classes.
type Model struct {
	Terms []*fol.Term
	D     int
	index map[string]int
	uf    *UF
}

// Closure splits the closed terms of depth at most d into the classes of the relation "the equations eqs derive
// t = u". Each side of each equation must be a closed term of depth at most d.
func Closure(lang *fol.Language, eqs [][2]*fol.Term, d int) (*Model, error) {
	terms := Terms(lang, d)
	index := make(map[string]int, len(terms))
	for i, t := range terms {
		index[t.String()] = i
	}
	for _, e := range eqs {
		for _, t := range e {
			if _, ok := index[t.String()]; !ok {
				return nil, fmt.Errorf("termmodel: %s is not a closed term of depth at most %d", t, d)
			}
		}
	}
	uf := NewUF(len(terms))
	// region closure
	for _, e := range eqs {
		uf.Union(index[e[0].String()], index[e[1].String()])
	}
	for changed := true; changed; {
		changed = false
		// sig maps a function symbol with the classes of the arguments to the first term with them
		sig := make(map[string]int)
		for i, t := range terms {
			if len(t.Args) == 0 {
				continue
			}
			key := t.Fun
			for _, a := range t.Args {
				key += " " + strconv.Itoa(uf.Find(index[a.String()]))
			}
			if j, ok := sig[key]; !ok {
				sig[key] = i
			} else if uf.Union(i, j) {
				changed = true
			}
		}
	}
	// endregion
	return &Model{Terms: terms, D: d, index: index, uf: uf}, nil
}

// Same reports whether the closed terms t and u, of depth at most D, lie in one class.
func (m *Model) Same(t, u *fol.Term) bool {
	return m.uf.Find(m.index[t.String()]) == m.uf.Find(m.index[u.String()])
}

// Classes lists the classes, each in the order of Terms, and the classes in the order of their first terms.
func (m *Model) Classes() [][]*fol.Term {
	pos := make(map[int]int)
	var out [][]*fol.Term
	for i, t := range m.Terms {
		r := m.uf.Find(i)
		k, ok := pos[r]
		if !ok {
			k = len(out)
			pos[r] = k
			out = append(out, nil)
		}
		out[k] = append(out[k], t)
	}
	return out
}

// String writes the classes, one per line, as {c, f(f(c))}.
func (m *Model) String() string {
	var b strings.Builder
	for _, c := range m.Classes() {
		parts := make([]string, len(c))
		for i, t := range c {
			parts[i] = t.String()
		}
		b.WriteString("{" + strings.Join(parts, ", ") + "}\n")
	}
	return b.String()
}

// Structure is the structure of the proof of Proposition prop:henk-closure-correct. Its elements are the classes,
// numbered as in Classes, and one more element ★ with the last number. A function symbol sends the classes of the
// arguments of a term f(t1, ..., tn) of depth at most D to the class of that term, and all other inputs to ★. Each
// relation is empty.
func (m *Model) Structure(lang *fol.Language) *fol.Structure {
	classes := m.Classes()
	num := make(map[int]int) // representative to number of the class
	names := make([]string, len(classes)+1)
	for k, c := range classes {
		num[m.uf.Find(m.index[c[0].String()])] = k
		names[k] = "[" + c[0].String() + "]"
	}
	star := len(classes)
	names[star] = "★"
	class := func(t *fol.Term) int { return num[m.uf.Find(m.index[t.String()])] }
	tables := make(map[string]map[string]int)
	for _, t := range m.Terms {
		key := make([]string, len(t.Args))
		for i, a := range t.Args {
			key[i] = strconv.Itoa(class(a))
		}
		if tables[t.Fun] == nil {
			tables[t.Fun] = make(map[string]int)
		}
		tables[t.Fun][strings.Join(key, " ")] = class(t)
	}
	s := &fol.Structure{N: star + 1, Names: names, Funcs: map[string]func([]int) int{}, Rels: map[string]func([]int) bool{}}
	for f := range lang.Funcs {
		table := tables[f]
		s.Funcs[f] = func(args []int) int {
			key := make([]string, len(args))
			for i, a := range args {
				key[i] = strconv.Itoa(a)
			}
			if v, ok := table[strings.Join(key, " ")]; ok {
				return v
			}
			return star
		}
	}
	for r := range lang.Rels {
		s.Rels[r] = func([]int) bool { return false }
	}
	return s
}
