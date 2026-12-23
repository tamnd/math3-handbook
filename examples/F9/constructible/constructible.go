// Package constructible computes definable subsets of finite sets, for F9, Chapter 2. A finite set A is given by the
// table of the membership relation between its elements. The package finds the subsets of A that a formula defines
// without parameters over the structure (A, ∈), and the least number of quantifiers that such a formula needs.
package constructible

import (
	"sort"

	"github.com/tamnd/math3-handbook/examples/F3/hfset"
)

// A Structure is a finite set A with its membership relation: In[a][b] is true when element a is a member of
// element b. The elements have the numbers 0, 1, ..., len(In)-1. A subset of A is a bit mask: bit a stands for a.
type Structure struct{ In [][]bool }

// FromCodes returns the structure of the hereditarily finite sets with the given Ackermann codes, in this order.
func FromCodes(codes []uint64) Structure {
	in := make([][]bool, len(codes))
	for a, x := range codes {
		in[a] = make([]bool, len(codes))
		for b, y := range codes {
			in[a][b] = hfset.In(x, y)
		}
	}
	return Structure{in}
}

// Size returns the number of elements of s.
func (s Structure) Size() int { return len(s.In) }

// atomic returns the truth values of all atomic formulas in the variables 0, ..., len(t)-1 at the tuple t.
func (s Structure) atomic(t []int) string {
	var b []byte
	for i := range t {
		for j := range t {
			if i != j && s.In[t[i]][t[j]] {
				b = append(b, '1')
			} else if i < j && t[i] == t[j] {
				b = append(b, '=')
			} else {
				b = append(b, '0')
			}
		}
	}
	return string(b)
}

// tuples returns the k-tuples of numbers below n, in the order of the numbers that they write in base n.
func tuples(n, k int) [][]int {
	ts := [][]int{{}}
	for i := 0; i < k; i++ {
		var next [][]int
		for _, t := range ts {
			for a := 0; a < n; a++ {
				next = append(next, append(append([]int{}, t...), a))
			}
		}
		ts = next
	}
	return ts
}

// Cells returns the k-tuples of elements of s and the number of the cell of each tuple. Two tuples are in the same
// cell when no formula with the variables 0, ..., k-1 tells them apart.
func (s Structure) Cells(k int) ([][]int, []int) {
	n := s.Size()
	ts := tuples(n, k)
	place := make([]int, k) // place[i] is the change of the index of a tuple when its entry i goes up by one
	for i, p := k-1, 1; i >= 0; i, p = i-1, p*n {
		place[i] = p
	}
	// region cells
	label := make([]string, len(ts))
	for t, tuple := range ts {
		label[t] = s.atomic(tuple) // the truth values of all atomic formulas at the tuple
	}
	cell, count := number(label)
	for {
		for t, tuple := range ts {
			b := []byte(key(cell[t]))
			for i := 0; i < k; i++ { // which cells does the quantifier "there is x_i" reach from here?
				reach := make([]bool, count)
				for a := 0; a < n; a++ {
					reach[cell[t+(a-tuple[i])*place[i]]] = true // entry i of the tuple becomes a
				}
				for c, ok := range reach {
					if ok {
						b = append(b, key(c)...)
					}
				}
				b = append(b, ';')
			}
			label[t] = string(b)
		}
		next, more := number(label)
		if more == count {
			return ts, cell // no quantifier cuts a cell
		}
		cell, count = next, more
	}
	// endregion
}

// key codes a number as text.
func key(c int) string { return string([]byte{byte(c), byte(c >> 8), byte(c >> 16)}) }

// number gives equal labels the same number. The numbers are 0, 1, 2, ... in the order of first appearance.
func number(label []string) ([]int, int) {
	seen := map[string]int{}
	out := make([]int, len(label))
	for t, l := range label {
		if _, ok := seen[l]; !ok {
			seen[l] = len(seen)
		}
		out[t] = seen[l]
	}
	return out, len(seen)
}

// Blocks returns the least nonempty subsets of s that are definable without parameters by a formula with the
// variables 0, ..., k-1. The definable subsets are the unions of blocks. Each finite set has a block partition that
// does not change for k at least the number of elements, and then the blocks are those of all formulas.
func (s Structure) Blocks(k int) []uint64 {
	n := s.Size()
	if n == 0 {
		return nil
	}
	// region blocks
	ts, cell := s.Cells(k)
	block := map[int]uint64{} // the elements a, by the cell of the tuple (a, ..., a)
	for t, tuple := range ts {
		if constant(tuple) {
			block[cell[t]] |= 1 << tuple[0]
		}
	}
	// endregion
	var out []uint64
	for _, b := range block {
		out = append(out, b)
	}
	sort.Slice(out, func(i, j int) bool { return out[i] < out[j] })
	return out
}

// constant reports whether all entries of t are equal.
func constant(t []int) bool {
	for _, a := range t {
		if a != t[0] {
			return false
		}
	}
	return true
}

// Def returns the subsets of s that are definable without parameters by formulas with k variables: the unions of
// blocks. The empty structure has the one definable subset ∅.
func (s Structure) Def(k int) []uint64 {
	sets := []uint64{0}
	for _, b := range s.Blocks(k) {
		for _, x := range sets { // the slice is read before the loop adds to it
			sets = append(sets, x|b)
		}
	}
	sort.Slice(sets, func(i, j int) bool { return sets[i] < sets[j] })
	return sets
}

// Rigid reports whether the identity is the only automorphism of s. For a finite structure this holds exactly when
// each subset is definable without parameters.
func (s Structure) Rigid() bool {
	n := s.Size()
	p := make([]int, n)
	used := make([]bool, n)
	var other func(i int, moved bool) bool // is there an automorphism that extends p[:i] and moves a point?
	other = func(i int, moved bool) bool {
		if i == n {
			return moved
		}
		for a := 0; a < n; a++ {
			if used[a] {
				continue
			}
			p[i] = a
			ok := s.In[i][i] == s.In[a][a]
			for j := 0; j < i && ok; j++ {
				ok = s.In[i][j] == s.In[a][p[j]] && s.In[j][i] == s.In[p[j]][a]
			}
			if ok {
				used[a] = true
				if other(i+1, moved || a != i) {
					return true
				}
				used[a] = false
			}
		}
		return false
	}
	return !other(0, false)
}

// FullSets returns the transitive sets with n elements, each once, as structures. A transitive set with n elements
// arises from one with n-1 elements when we add a new element whose members are all in the smaller set.
func FullSets(n int) []Structure {
	type full map[string]bool // the elements of a transitive set, written with braces
	level := []full{{}}
	for i := 0; i < n; i++ {
		seen := map[string]bool{}
		var next []full
		for _, t := range level {
			names := sortedKeys(t)
			for mask := 0; mask < 1<<len(names); mask++ { // the new element is a subset of t that is not in t
				x := "{"
				for j, y := range names {
					if mask>>j&1 == 1 {
						x += y
					}
				}
				x += "}"
				if t[x] {
					continue
				}
				u := full{x: true}
				for y := range t {
					u[y] = true
				}
				id := ""
				for _, y := range sortedKeys(u) {
					id += y + " "
				}
				if !seen[id] {
					seen[id] = true
					next = append(next, u)
				}
			}
		}
		level = next
	}
	out := make([]Structure, len(level))
	for i, t := range level {
		names := sortedKeys(t)
		at := map[string]int{}
		for j, y := range names {
			at[y] = j
		}
		in := make([][]bool, len(names))
		for a := range in {
			in[a] = make([]bool, len(names))
		}
		for b, y := range names {
			for _, z := range split(y) {
				in[at[z]][b] = true
			}
		}
		out[i] = Structure{in}
	}
	return out
}

func sortedKeys(t map[string]bool) []string {
	names := make([]string, 0, len(t))
	for y := range t {
		names = append(names, y)
	}
	sort.Strings(names)
	return names
}

// split returns the members of a set that is written with braces, as "{{}{{}}}".
func split(x string) []string {
	var out []string
	depth, start := 0, 0
	for i := 1; i < len(x)-1; i++ {
		if x[i] == '{' {
			if depth == 0 {
				start = i
			}
			depth++
		} else {
			depth--
			if depth == 0 {
				out = append(out, x[start:i+1])
			}
		}
	}
	return out
}

// StageSizes returns the numbers of elements of the stages L_0, ..., L_n for n at most 5. The stage L_(k+1) is made
// of the subsets of L_k that are definable over L_k.
func StageSizes(n int) []int {
	// region stages
	size := []int{0} // L_0 is the empty set
	for k := 0; k < n; k++ {
		stage := FromCodes(hfset.StageCodes(k))  // the elements of L_k, which is V_k
		size = append(size, len(stage.Def(2)))   // L_(k+1) is Def(L_k), and two variables are enough
	}
	// endregion
	return size
}
