// Package jonsson has the programs of A14 Chapter 9. It builds a finite lattice from its covers, lists the
// subuniverses of a finite algebra, and forms subalgebras and quotients. It sorts the members of HS(A) into
// isomorphism classes and marks the subdirectly irreducible ones, which by Jónsson's lemma are all the subdirectly
// irreducible members of V(A) when V(A) is congruence distributive. It also checks an identity on a finite algebra.
package jonsson

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/A14/algebra"
	"github.com/tamnd/math3-handbook/examples/A14/free"
	"github.com/tamnd/math3-handbook/examples/A14/lattices"
)

// FromCovers builds the lattice on {0, ..., n - 1} whose order the covers generate: up[x] lists the elements that
// cover x. The first operation of the result is the join and the second is the meet.
func FromCovers(n int, up map[int][]int) (*algebra.Algebra, error) {
	le := make([][]bool, n)
	for i := range n {
		le[i] = make([]bool, n)
		le[i][i] = true
	}
	for changed := true; changed; {
		changed = false
		for x := range n {
			for _, y := range up[x] {
				for z := range n {
					if le[y][z] && !le[x][z] {
						le[x][z], changed = true, true
					}
				}
			}
		}
	}
	p, err := lattices.New(n, func(i, j int) bool { return le[i][j] })
	if err != nil {
		return nil, err
	}
	t, ok := p.Tables()
	if !ok {
		return nil, errors.New("jonsson: the order is not a lattice")
	}
	return algebra.Lattice(t), nil
}

// value returns o at args, with the index rule of algebra.Op.
func value(n int, o algebra.Op, args []int) int {
	k := 0
	for _, v := range args {
		k = k*n + v
	}
	return o.Table[k]
}

// tuples calls f with each tuple in {0, ..., n - 1}^k.
func tuples(n, k int, f func([]int)) {
	t := make([]int, k)
	var rec func(i int)
	rec = func(i int) {
		if i == k {
			f(t)
			return
		}
		for v := range n {
			t[i] = v
			rec(i + 1)
		}
	}
	rec(0)
}

// closed reports whether the set with the membership in is closed under the operations of a.
func closed(a *algebra.Algebra, in []bool) bool {
	ok := true
	for _, o := range a.Ops {
		tuples(a.N, o.Arity, func(t []int) {
			for _, v := range t {
				if !in[v] {
					return
				}
			}
			if !in[value(a.N, o, t)] {
				ok = false
			}
		})
	}
	return ok
}

// Subuniverses returns the nonempty subuniverses of a, each as an increasing list. It tries each nonempty subset,
// so it suits algebras with few elements.
func Subuniverses(a *algebra.Algebra) [][]int {
	var out [][]int
	for mask := 1; mask < 1<<a.N; mask++ {
		in := make([]bool, a.N)
		var s []int
		for x := range a.N {
			if mask&(1<<x) != 0 {
				in[x] = true
				s = append(s, x)
			}
		}
		if closed(a, in) {
			out = append(out, s)
		}
	}
	return out
}

// Restrict returns the subalgebra of a on the subuniverse s, with s[i] renamed i.
func Restrict(a *algebra.Algebra, s []int) *algebra.Algebra {
	pos := make([]int, a.N)
	for i, x := range s {
		pos[x] = i
	}
	b := &algebra.Algebra{N: len(s)}
	for _, o := range a.Ops {
		size := 1
		for range o.Arity {
			size *= len(s)
		}
		op := algebra.Op{Arity: o.Arity, Table: make([]int, size)}
		args := make([]int, o.Arity)
		k := 0
		tuples(len(s), o.Arity, func(t []int) {
			for j, v := range t {
				args[j] = s[v]
			}
			op.Table[k] = pos[value(a.N, o, args)]
			k++
		})
		b.Ops = append(b.Ops, op)
	}
	return b
}

// Quotient returns a/p for a congruence p of a; the class number p[x] is the element of the quotient.
func Quotient(a *algebra.Algebra, p algebra.Partition) *algebra.Algebra {
	n := p.Classes()
	rep := make([]int, n)
	for x := a.N - 1; x >= 0; x-- {
		rep[p[x]] = x
	}
	b := &algebra.Algebra{N: n}
	for _, o := range a.Ops {
		size := 1
		for range o.Arity {
			size *= n
		}
		op := algebra.Op{Arity: o.Arity, Table: make([]int, size)}
		args := make([]int, o.Arity)
		k := 0
		tuples(n, o.Arity, func(t []int) {
			for j, c := range t {
				args[j] = rep[c]
			}
			op.Table[k] = p[value(a.N, o, args)]
			k++
		})
		b.Ops = append(b.Ops, op)
	}
	return b
}

// Isomorphic reports whether some bijection f from a to b carries each operation of a to the same operation of b.
// It tries the bijections one at a time, so it suits small algebras.
func Isomorphic(a, b *algebra.Algebra) bool {
	if a.N != b.N || len(a.Ops) != len(b.Ops) {
		return false
	}
	for i := range a.Ops {
		if a.Ops[i].Arity != b.Ops[i].Arity {
			return false
		}
	}
	f := make([]int, a.N)
	used := make([]bool, a.N)
	check := func() bool {
		for i, o := range a.Ops {
			ok := true
			img := make([]int, o.Arity)
			tuples(a.N, o.Arity, func(t []int) {
				for j, v := range t {
					img[j] = f[v]
				}
				if f[value(a.N, o, t)] != value(b.N, b.Ops[i], img) {
					ok = false
				}
			})
			if !ok {
				return false
			}
		}
		return true
	}
	var rec func(x int) bool
	rec = func(x int) bool {
		if x == a.N {
			return check()
		}
		for y := range a.N {
			if !used[y] {
				used[y], f[x] = true, y
				if rec(x + 1) {
					return true
				}
				used[y] = false
			}
		}
		return false
	}
	return rec(0)
}

// region hs
// HS returns the homomorphic images of the subalgebras of a, one of each isomorphism type. Each homomorphic image
// of a subalgebra B is isomorphic to a quotient of B by a congruence, by the homomorphism theorem, so it suffices
// to run through the subuniverses and their congruences.
func HS(a *algebra.Algebra) []*algebra.Algebra {
	var out []*algebra.Algebra
	for _, s := range Subuniverses(a) {
		b := Restrict(a, s)
		for _, p := range b.Con() {
			q := Quotient(b, p)
			seen := false
			for _, c := range out {
				if Isomorphic(c, q) {
					seen = true
					break
				}
			}
			if !seen {
				out = append(out, q)
			}
		}
	}
	return out
}

// SubdirectlyIrreducible returns the members of HS(a), up to isomorphism, that are subdirectly irreducible, that
// is, that have more than one element and a monolith. When V(a) is congruence distributive, these are all the
// subdirectly irreducible members of V(a), by prop:jns-finite-si.
func SubdirectlyIrreducible(a *algebra.Algebra) []*algebra.Algebra {
	var out []*algebra.Algebra
	for _, b := range HS(a) {
		if _, ok := b.Monolith(); ok {
			out = append(out, b)
		}
	}
	return out
}

// endregion

// Holds reports whether the identity s ≈ t in the variables x_0, ..., x_{n-1} holds in a. If it fails, it also
// returns the first tuple, in the order of the index of algebra.Op, at which the two sides differ.
func Holds(a *algebra.Algebra, s, t *free.Term, n int) (bool, []int) {
	var bad []int
	tuples(a.N, n, func(x []int) {
		if bad == nil && free.Eval(a, s, x) != free.Eval(a, t, x) {
			bad = append([]int(nil), x...)
		}
	})
	return bad == nil, bad
}
