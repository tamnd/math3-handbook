// Package univalence has the programs of F11 Chapter 4. It models finite types by the sets {0, ..., n-1}, the
// equivalences between them by permutations, and transport along ua(e) by renaming with e. It carries maps and
// binary operations along permutations, lists the permutations of a finite set, and counts the maps between two
// finite sets by the sizes of their fibers and up to renaming of the domain.
//
// A finite model shows examples. It proves no theorem of type theory.
package univalence

import "math/big"

// Map is a function from {0, ..., len(f)-1} to a finite set: f[i] is the value at i.
type Map []int

// Perm is a permutation of {0, ..., n-1}: p[i] is the image of i.
type Perm = Map

// Op is a binary operation on {0, ..., n-1}: op[x][y] is the value at (x, y).
type Op [][]int

// Exch is the exchange of the two elements of the type 2.
var Exch = Perm{1, 0}

// And and Or are the tables of "and" and "or" on 2, with 0 for false and 1 for true.
var (
	And = Op{{0, 0}, {0, 1}}
	Or  = Op{{0, 1}, {1, 1}}
)

// Identity returns the identity permutation of {0, ..., n-1}.
func Identity(n int) Perm {
	r := make(Perm, n)
	for i := range r {
		r[i] = i
	}
	return r
}

// Compose returns "first p, then q", the map that sends i to q[p[i]]. This is the order of the concatenation of
// paths: ua(p) followed by ua(q) is ua of this composite.
func Compose(p, q Map) Map {
	r := make(Map, len(p))
	for i := range p {
		r[i] = q[p[i]]
	}
	return r
}

// Inverse returns the inverse permutation of p.
func Inverse(p Perm) Perm {
	r := make(Perm, len(p))
	for i, v := range p {
		r[v] = i
	}
	return r
}

// Equal reports whether f and g have the same values.
func Equal(f, g Map) bool {
	if len(f) != len(g) {
		return false
	}
	for i := range f {
		if f[i] != g[i] {
			return false
		}
	}
	return true
}

// Permutations returns the n! permutations of {0, ..., n-1} in lexicographic order.
func Permutations(n int) []Perm {
	var out []Perm
	used := make([]bool, n)
	var build func(prefix Perm)
	build = func(prefix Perm) {
		if len(prefix) == n {
			out = append(out, append(Perm(nil), prefix...))
			return
		}
		for v := 0; v < n; v++ {
			if !used[v] {
				used[v] = true
				build(append(prefix, v))
				used[v] = false
			}
		}
	}
	build(Perm{})
	return out
}

// Maps returns the n^m maps from {0, ..., m-1} to {0, ..., n-1}, in lexicographic order of their values.
func Maps(m, n int) []Map {
	out := []Map{{}}
	for i := 0; i < m; i++ {
		var next []Map
		for _, f := range out {
			for v := 0; v < n; v++ {
				next = append(next, append(append(Map(nil), f...), v))
			}
		}
		out = next
	}
	return out
}

// CarryMap returns the map that f : X -> X becomes along the permutation e: first e^{-1}, then f, then e. It is the
// transport of f along ua(e) in the family X -> (X -> X).
func CarryMap(e Perm, f Map) Map {
	return Compose(Compose(Inverse(e), f), e)
}

// CarryOp returns the operation (b, b') -> e(op(e^{-1}(b), e^{-1}(b'))), the transport of op along ua(e) in the
// family X -> (X -> X -> X).
func CarryOp(e Perm, op Op) Op {
	inv := Inverse(e)
	r := make(Op, len(op))
	for b := range r {
		r[b] = make([]int, len(op))
		for c := range r[b] {
			r[b][c] = e[op[inv[b]][inv[c]]]
		}
	}
	return r
}

// EqualOp reports whether two operations have the same table.
func EqualOp(a, b Op) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if !Equal(a[i], b[i]) {
			return false
		}
	}
	return true
}

// Commuting returns the maps f : n -> n with f(e(x)) = e(f(x)) for each x.
func Commuting(e Perm) []Map {
	var out []Map
	for _, f := range Maps(len(e), len(e)) {
		if Equal(Compose(e, f), Compose(f, e)) {
			out = append(out, f)
		}
	}
	return out
}

// FixedPointFree returns the maps f : n -> n with f(x) != x for each x.
func FixedPointFree(n int) []Map {
	var out []Map
next:
	for _, f := range Maps(n, n) {
		for x, v := range f {
			if v == x {
				continue next
			}
		}
		out = append(out, f)
	}
	return out
}

// FiberSizes returns the sizes of the fibers of f : m -> n over 0, ..., n-1.
func FiberSizes(f Map, n int) []int {
	r := make([]int, n)
	for _, v := range f {
		r[v]++
	}
	return r
}

// Class is a class of maps m -> n under renaming of the domain: f and f o sigma are in the same class. Size is the
// number of maps in the class, and Stabilizer is the number of permutations sigma with f o sigma = f.
type Class struct {
	Rep        Map
	Size       int
	Stabilizer int
}

// Classes returns the classes of the maps m -> n, in the order of their first elements.
func Classes(m, n int) []Class {
	perms := Permutations(m)
	seen := map[string]bool{}
	key := func(f Map) string {
		b := make([]byte, len(f))
		for i, v := range f {
			b[i] = byte(v)
		}
		return string(b)
	}
	var out []Class
	for _, f := range Maps(m, n) {
		if seen[key(f)] {
			continue
		}
		c := Class{Rep: f}
		orbit := map[string]bool{}
		for _, s := range perms {
			g := Compose(s, f)
			orbit[key(g)] = true
			if Equal(g, f) {
				c.Stabilizer++
			}
		}
		for k := range orbit {
			seen[k] = true
		}
		c.Size = len(orbit)
		out = append(out, c)
	}
	return out
}

// MassSum returns the sum of 1/Stabilizer over the classes.
func MassSum(cs []Class) *big.Rat {
	s := new(big.Rat)
	for _, c := range cs {
		s.Add(s, big.NewRat(1, int64(c.Stabilizer)))
	}
	return s
}
