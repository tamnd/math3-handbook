package fusion

import (
	"math/bits"
	"slices"
)

// An Auto is an automorphism of a subgroup Q of P. Byte x is the image of the
// element x of Q, and outside if x is not in Q.
type Auto string

const outside = 255

// A Choice gives a group of automorphisms of some subgroups of P.
type Choice map[Set][]Auto

// Automorphisms returns the group Aut(Q). It tries all images of a set of
// generators.
func (f *Fusion) Automorphisms(q Set) []Auto {
	var gens []int
	for h := Set(1); h != q; h = f.Span(h | 1<<gens[len(gens)-1]) {
		gens = append(gens, bits.TrailingZeros64(uint64(q&^h)))
	}
	var out []Auto
	image := make([]int, len(gens))
	var try func(k int)
	try = func(k int) {
		if k == len(gens) {
			if a, ok := f.extend(q, gens, image); ok {
				out = append(out, a)
			}
			return
		}
		for _, y := range q.List() {
			image[k] = y
			try(k + 1)
		}
	}
	try(0)
	return out
}

// extend returns the automorphism of Q with the given images of generators.
func (f *Fusion) extend(q Set, gens, image []int) (Auto, bool) {
	a := slices.Repeat([]byte{outside}, len(f.P))
	a[0] = 0
	seen := Set(1)
	for todo := []int{0}; len(todo) > 0; todo = todo[1:] {
		x := todo[0]
		for i, g := range gens {
			y, z := f.Mul[x][g], byte(f.Mul[a[x]][image[i]])
			if a[y] == outside {
				a[y] = z
				seen |= 1 << z
				todo = append(todo, y)
			} else if a[y] != z {
				return "", false
			}
		}
	}
	return Auto(a), seen == q
}

// after returns the product a b, first b and then a.
func (a Auto) after(b Auto) Auto {
	c := []byte(b)
	for x, y := range c {
		if y != outside {
			c[x] = a[y]
		}
	}
	return Auto(c)
}

// closure returns the group that the automorphisms generate, sorted.
func closure(gens []Auto) []Auto {
	all := slices.Clone(gens[:1])
	seen := map[Auto]bool{gens[0]: true}
	for k := 0; k < len(all); k++ {
		for _, g := range gens {
			if c := g.after(all[k]); !seen[c] {
				seen[c] = true
				all = append(all, c)
			}
		}
	}
	slices.Sort(all)
	return all
}

// inner returns the group Aut_P(Q), sorted.
func (f *Fusion) inner(q Set) []Auto {
	norm, _ := f.InP(q)
	var out []Auto
	for _, u := range norm.List() {
		a := slices.Repeat([]byte{outside}, len(f.P))
		for _, x := range q.List() {
			a[x] = byte(f.Mul[f.Mul[u][x]][f.Inv[u]])
		}
		out = append(out, Auto(a))
	}
	return closure(out)
}

// Groups returns the groups B between Aut_P(Q) and Aut(Q) in which Aut_P(Q)
// is a Sylow subgroup, the smallest first.
func (f *Fusion) Groups(q Set) [][]Auto {
	full, start := f.Automorphisms(q), f.inner(q)
	all := [][]Auto{start}
	for k := 0; k < len(all); k++ {
		for _, a := range full {
			b := closure(append(slices.Clone(all[k]), a))
			if !slices.ContainsFunc(all, func(c []Auto) bool { return slices.Equal(b, c) }) {
				all = append(all, b)
			}
		}
	}
	all = slices.DeleteFunc(all, func(b []Auto) bool { return part(len(b), f.Prime) != len(start) })
	slices.SortFunc(all, func(a, b []Auto) int { return len(a) - len(b) })
	return all
}

// Patterns returns all choices of exr:fusn-patterns: one of the groups B for
// each subgroup Q of P with C_P(Q) in Q. It uses only P, not G.
func (f *Fusion) Patterns() []Choice {
	out := []Choice{{}}
	for _, q := range f.Subgroups() {
		if _, c := f.InP(q); !c.In(q) {
			continue
		}
		var next []Choice
		for _, b := range f.Groups(q) {
			for _, old := range out {
				c := Choice{q: b}
				for r, d := range old {
					c[r] = d
				}
				next = append(next, c)
			}
		}
		out = next
	}
	return out
}

// Fused returns the classes of elements of P that the maps of c join.
func (f *Fusion) Fused(c Choice) []Set {
	var out []Set
	var done Set
	for x := range f.P {
		if done.Has(x) {
			continue
		}
		s := Set(1) << x
		for grown := true; grown; {
			old := s
			for q, b := range c {
				for _, y := range (s & q).List() {
					for _, a := range b {
						s |= 1 << a[y]
					}
				}
			}
			grown = s != old
		}
		out = append(out, s)
		done |= s
	}
	return out
}

// Move applies an automorphism t of P to the choice c.
func (f *Fusion) Move(t Auto, c Choice) Choice {
	out := Choice{}
	for q, b := range c {
		var r Set
		for _, x := range q.List() {
			r |= 1 << t[x]
		}
		var d []Auto
		for _, a := range b { // t a t^-1
			m := slices.Repeat([]byte{outside}, len(f.P))
			for _, x := range q.List() {
				m[t[x]] = t[a[x]]
			}
			d = append(d, Auto(m))
		}
		slices.Sort(d)
		out[r] = d
	}
	return out
}
