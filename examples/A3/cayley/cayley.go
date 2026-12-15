// Package cayley builds a finite group from a set of generators and writes
// its Cayley table, as in Chapter 1 of A3. The elements can be of any type:
// the caller gives the product and a key that names each element. The
// package uses only the product, so it works for permutations, matrices
// over a finite field, or residues.
package cayley

// Group is a finite group found by Closure. Elems[0] is the identity, and
// Index maps the key of each element to its place in Elems.
type Group[E any] struct {
	Elems []E
	Index map[string]int
	Mul   func(a, b E) E
	Key   func(E) string
}

// Closure returns the set of all products of the generators gens, with the
// identity id first (alg:grp-closure). It searches breadth first: each new
// element is multiplied on the left by each generator, until no product is
// new. In a finite group the products of generators already contain the
// inverses, since g^(-1) = g^(m-1) for g of order m.
func Closure[E any](id E, gens []E, mul func(a, b E) E, key func(E) string) *Group[E] {
	g := &Group[E]{Index: map[string]int{}, Mul: mul, Key: key}
	g.add(id)
	// region closure
	for next := 0; next < len(g.Elems); next++ {
		x := g.Elems[next]
		for _, s := range gens {
			y := mul(s, x) // first x, then s
			if _, ok := g.Index[key(y)]; !ok {
				g.add(y)
			}
		}
	}
	// endregion
	return g
}

func (g *Group[E]) add(x E) {
	g.Index[g.Key(x)] = len(g.Elems)
	g.Elems = append(g.Elems, x)
}

// Order returns the number of elements of the group.
func (g *Group[E]) Order() int { return len(g.Elems) }

// Table returns the Cayley table: T[i][j] is the index of the product
// Elems[i] Elems[j], first Elems[j] and then Elems[i].
func (g *Group[E]) Table() [][]int {
	n := len(g.Elems)
	t := make([][]int, n)
	for i, a := range g.Elems {
		t[i] = make([]int, n)
		for j, b := range g.Elems {
			k, ok := g.Index[g.Key(g.Mul(a, b))]
			if !ok {
				panic("cayley: the set is not closed under the product")
			}
			t[i][j] = k
		}
	}
	return t
}

// ElementOrder returns the order of Elems[i]: the smallest m >= 1 with
// Elems[i]^m equal to the identity Elems[0].
func (g *Group[E]) ElementOrder(i int) int {
	x, id := g.Elems[i], g.Key(g.Elems[0])
	m, y := 1, x
	for g.Key(y) != id {
		y = g.Mul(x, y)
		m++
	}
	return m
}

// OrderProfile returns, for each m, the number of elements of order m.
func (g *Group[E]) OrderProfile() map[int]int {
	prof := map[int]int{}
	for i := range g.Elems {
		prof[g.ElementOrder(i)]++
	}
	return prof
}

// IsLatin reports whether each row and each column of the table t holds
// each index exactly once, as the table of a group must.
func IsLatin(t [][]int) bool {
	n := len(t)
	for i := 0; i < n; i++ {
		row, col := make([]bool, n), make([]bool, n)
		for j := 0; j < n; j++ {
			if row[t[i][j]] || col[t[j][i]] {
				return false
			}
			row[t[i][j]], col[t[j][i]] = true, true
		}
	}
	return true
}

// IsAbelian reports whether the table t is symmetric, that is, whether all
// pairs of elements commute.
func IsAbelian(t [][]int) bool {
	for i := range t {
		for j := range t {
			if t[i][j] != t[j][i] {
				return false
			}
		}
	}
	return true
}
