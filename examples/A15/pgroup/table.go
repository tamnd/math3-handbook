package pgroup

import (
	"maps"
	"math/bits"
	"slices"
)

// Table is the multiplication table of a finite group. The element 0 is 1.
type Table [][]int

// Table multiplies all pairs of elements of g.
func (g *Group) Table() Table {
	n := g.Size()
	t := make(Table, n)
	for x := range n {
		t[x] = make([]int, n)
		for y := range n {
			t[x][y] = g.Index(g.Mul(g.Elem(x), g.Elem(y)))
		}
	}
	return t
}

// FromPerms returns the table of the group that some permutations generate.
func FromPerms(gens ...[]int) Table {
	id := make([]int, len(gens[0]))
	for i := range id {
		id[i] = i
	}
	mul := func(a, b []int) []int {
		c := make([]int, len(a))
		for i := range c {
			c[i] = a[b[i]]
		}
		return c
	}
	key := func(a []int) string {
		b := make([]byte, len(a))
		for i, x := range a {
			b[i] = byte(x)
		}
		return string(b)
	}
	all := [][]int{id}
	index := map[string]int{key(id): 0}
	for k := 0; k < len(all); k++ {
		for _, s := range gens {
			x := mul(all[k], s)
			if _, ok := index[key(x)]; !ok {
				index[key(x)] = len(all)
				all = append(all, x)
			}
		}
	}
	t := make(Table, len(all))
	for i, a := range all {
		t[i] = make([]int, len(all))
		for j, b := range all {
			t[i][j] = index[key(mul(a, b))]
		}
	}
	return t
}

// Associative checks (xy)z = x(yz) for all elements.
func (t Table) Associative() bool {
	for x := range t {
		for y := range t {
			for z := range t {
				if t[t[x][y]][z] != t[x][t[y][z]] {
					return false
				}
			}
		}
	}
	return true
}

// Pow returns x^k for k >= 0.
func (t Table) Pow(x, k int) int {
	y := 0
	for range k {
		y = t[y][x]
	}
	return y
}

// Inv returns the inverse of x.
func (t Table) Inv(x int) int { return slices.Index(t[x], 0) }

// Commutator returns x y x^-1 y^-1.
func (t Table) Commutator(x, y int) int {
	return t[t[x][y]][t[t.Inv(x)][t.Inv(y)]]
}

// Order returns the order of x.
func (t Table) Order(x int) int {
	k := 1
	for y := x; y != 0; y = t[y][x] {
		k++
	}
	return k
}

// Orders counts the elements of each order.
func (t Table) Orders() map[int]int {
	n := map[int]int{}
	for x := range t {
		n[t.Order(x)]++
	}
	return n
}

// Roots counts the solutions of x^k = 1.
func (t Table) Roots(k int) int {
	n := 0
	for x := range t {
		if t.Pow(x, k) == 0 {
			n++
		}
	}
	return n
}

// Generate returns the subgroup that the elements of s generate, sorted.
func (t Table) Generate(s []int) []int {
	seen := map[int]bool{0: true}
	list := []int{0}
	for k := 0; k < len(list); k++ {
		for _, a := range s {
			if y := t[list[k]][a]; !seen[y] {
				seen[y] = true
				list = append(list, y)
			}
		}
	}
	return slices.Sorted(maps.Keys(seen))
}

// Center returns the elements that commute with all others.
func (t Table) Center() []int {
	var c []int
	for x := range t {
		ok := true
		for y := range t {
			ok = ok && t[x][y] == t[y][x]
		}
		if ok {
			c = append(c, x)
		}
	}
	return c
}

// LowerCentral returns the orders of the terms of the lower central series,
// down to the first term that repeats. The class of a nilpotent group is the
// length minus 1.
func (t Table) LowerCentral() []int {
	term := t.Generate(slices.Collect(maps.Keys(t.all())))
	sizes := []int{len(term)}
	for {
		next := map[int]bool{}
		for x := range t {
			for _, y := range term {
				next[t.Commutator(x, y)] = true
			}
		}
		term = t.Generate(slices.Collect(maps.Keys(next)))
		if len(term) == sizes[len(sizes)-1] {
			return sizes
		}
		sizes = append(sizes, len(term))
	}
}

func (t Table) all() map[int]bool {
	m := map[int]bool{}
	for x := range t {
		m[x] = true
	}
	return m
}

// Frattini returns the subgroup that the commutators and the p-th powers
// generate. For a p-group this is the Frattini subgroup.
func (t Table) Frattini(p int) []int {
	s := map[int]bool{}
	for x := range t {
		s[t.Pow(x, p)] = true
		for y := range t {
			s[t.Commutator(x, y)] = true
		}
	}
	return t.Generate(slices.Collect(maps.Keys(s)))
}

// LargestAbelian returns the abelian subgroups of the largest order. The group
// has at most 128 elements.
func (t Table) LargestAbelian() [][]int {
	type set [2]uint64
	pack := func(h []int) (s set) {
		for _, x := range h {
			s[x/64] |= 1 << (x % 64)
		}
		return s
	}
	size := func(s set) int { return bits.OnesCount64(s[0]) + bits.OnesCount64(s[1]) }
	commute := make([]set, len(t))
	for x := range t {
		for y := range t {
			if t[x][y] == t[y][x] {
				commute[x][y/64] |= 1 << (y % 64)
			}
		}
	}
	best := 0
	var out [][]int
	seen := map[set]bool{}
	var grow func(h []int)
	grow = func(h []int) {
		s := pack(h)
		if seen[s] {
			return
		}
		seen[s] = true
		c := commute[0]
		for _, x := range h {
			c[0], c[1] = c[0]&commute[x][0], c[1]&commute[x][1]
		}
		if c == s {
			if size(s) > best {
				best, out = size(s), nil
			}
			if size(s) == best {
				out = append(out, h)
			}
			return
		}
		for x := range t {
			if c[x/64]>>(x%64)&1 == 1 && s[x/64]>>(x%64)&1 == 0 {
				grow(t.Generate(append(slices.Clone(h), x)))
			}
		}
	}
	grow(t.Center())
	return out
}

// Thompson returns the subgroup that the largest abelian subgroups generate.
func (t Table) Thompson() []int {
	return t.Generate(slices.Concat(t.LargestAbelian()...))
}
