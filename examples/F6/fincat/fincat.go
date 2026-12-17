// Package fincat computes with finite categories given by tables, as in
// Chapter 1 of F6. A finite category has objects 0, ..., n-1 and morphisms
// 0, ..., m-1; each morphism has a source and a target, each object has an
// identity, and the table of composition gives g ∘ f for each pair with
// the target of f equal to the source of g. The package checks the axioms
// of a category on such a table, builds the category of a finite preorder
// and the category of a finite monoid, and decides whether a morphism is a
// monomorphism, an epimorphism, split or an isomorphism by testing all
// pairs. Later chapters of F6 import it.
package fincat

import (
	"errors"
	"fmt"
)

// None marks a pair of morphisms that cannot be composed.
const None = -1

// Cat is a finite category. Morphism f goes from Src[f] to Tgt[f], Id[x] is
// the identity of the object x, and Comp[g][f] is g ∘ f, first f and then g,
// or None when Tgt[f] != Src[g]. Names are optional, for printing.
type Cat struct {
	Objects int
	Src     []int
	Tgt     []int
	Id      []int
	Comp    [][]int
	Names   []string
}

// Morphisms returns the number of morphisms of c.
func (c *Cat) Morphisms() int { return len(c.Src) }

// Hom returns the morphisms from x to y, in increasing order.
func (c *Cat) Hom(x, y int) []int {
	var out []int
	for f := range c.Src {
		if c.Src[f] == x && c.Tgt[f] == y {
			out = append(out, f)
		}
	}
	return out
}

// Name returns the name of the morphism f, or its number.
func (c *Cat) Name(f int) string {
	if f < len(c.Names) && c.Names[f] != "" {
		return c.Names[f]
	}
	return fmt.Sprint(f)
}

// Check returns nil when c satisfies the axioms of a category, and an
// error that names the first failure otherwise.
func (c *Cat) Check() error {
	m := c.Morphisms()
	if len(c.Tgt) != m || len(c.Comp) != m || len(c.Id) != c.Objects {
		return errors.New("fincat: the tables have different sizes")
	}
	// region check
	for _, f := range append(append([]int{}, c.Src...), c.Tgt...) {
		if f < 0 || f >= c.Objects {
			return errors.New("fincat: a morphism has no object as its source or target")
		}
	}
	for x, i := range c.Id { // the identity of x goes from x to x
		if c.Src[i] != x || c.Tgt[i] != x {
			return fmt.Errorf("fincat: the identity of %d does not go from %d to %d", x, x, x)
		}
	}
	for g := 0; g < m; g++ { // composites exist exactly for matching ends
		for f := 0; f < m; f++ {
			h := c.Comp[g][f]
			if c.Tgt[f] != c.Src[g] {
				if h != None {
					return fmt.Errorf("fincat: %s ∘ %s is defined, but the ends do not match", c.Name(g), c.Name(f))
				}
				continue
			}
			if h < 0 || h >= m || c.Src[h] != c.Src[f] || c.Tgt[h] != c.Tgt[g] {
				return fmt.Errorf("fincat: %s ∘ %s has the wrong source or target", c.Name(g), c.Name(f))
			}
		}
	}
	for f := 0; f < m; f++ { // identity laws
		if c.Comp[c.Id[c.Tgt[f]]][f] != f || c.Comp[f][c.Id[c.Src[f]]] != f {
			return fmt.Errorf("fincat: an identity law fails at %s", c.Name(f))
		}
	}
	for h := 0; h < m; h++ { // associativity: h ∘ (g ∘ f) = (h ∘ g) ∘ f
		for g := 0; g < m; g++ {
			if c.Tgt[g] != c.Src[h] {
				continue
			}
			for f := 0; f < m; f++ {
				if c.Tgt[f] != c.Src[g] {
					continue
				}
				if c.Comp[h][c.Comp[g][f]] != c.Comp[c.Comp[h][g]][f] {
					return fmt.Errorf("fincat: associativity fails at %s, %s, %s", c.Name(h), c.Name(g), c.Name(f))
				}
			}
		}
	}
	// endregion
	return nil
}

// Preorder returns the category of the preorder leq on {0, ..., n-1}: one
// morphism from x to y for each pair with leq(x, y). It returns an error
// when leq is not reflexive or not transitive.
func Preorder(n int, leq func(x, y int) bool) (*Cat, error) {
	// region poset
	c := &Cat{Objects: n, Id: make([]int, n)}
	index := map[[2]int]int{}
	for x := 0; x < n; x++ {
		for y := 0; y < n; y++ {
			if leq(x, y) {
				index[[2]int{x, y}] = len(c.Src)
				c.Src = append(c.Src, x)
				c.Tgt = append(c.Tgt, y)
				c.Names = append(c.Names, fmt.Sprintf("%d≤%d", x, y))
			}
		}
	}
	for x := 0; x < n; x++ {
		i, ok := index[[2]int{x, x}]
		if !ok {
			return nil, fmt.Errorf("fincat: the relation is not reflexive at %d", x)
		}
		c.Id[x] = i
	}
	m := len(c.Src)
	c.Comp = make([][]int, m)
	for g := 0; g < m; g++ {
		c.Comp[g] = make([]int, m)
		for f := 0; f < m; f++ {
			c.Comp[g][f] = None
			if c.Tgt[f] == c.Src[g] {
				h, ok := index[[2]int{c.Src[f], c.Tgt[g]}]
				if !ok {
					return nil, fmt.Errorf("fincat: the relation is not transitive at %d, %d, %d", c.Src[f], c.Tgt[f], c.Tgt[g])
				}
				c.Comp[g][f] = h
			}
		}
	}
	// endregion
	return c, nil
}

// Monoid returns the category with one object of the monoid on
// {0, ..., n-1} with the product table[a][b] = a b and the unit e. The
// morphisms are the elements, and g ∘ f is the product g f. It returns an
// error when the table is not a monoid.
func Monoid(table [][]int, e int) (*Cat, error) {
	// region monoid
	n := len(table)
	c := &Cat{Objects: 1, Id: []int{e}, Src: make([]int, n), Tgt: make([]int, n), Comp: make([][]int, n)}
	for g := 0; g < n; g++ {
		c.Comp[g] = append([]int{}, table[g]...)
	}
	// endregion
	if err := c.Check(); err != nil {
		return nil, fmt.Errorf("fincat: not a monoid: %w", err)
	}
	return c, nil
}

// ParallelPair returns the category with objects 0 and 1, their
// identities, and two morphisms u and v from 0 to 1.
func ParallelPair() *Cat {
	n := None
	return &Cat{
		Objects: 2,
		Src:     []int{0, 1, 0, 0},
		Tgt:     []int{0, 1, 1, 1},
		Id:      []int{0, 1},
		Names:   []string{"1_0", "1_1", "u", "v"},
		Comp: [][]int{
			{0, n, n, n}, // 1_0 ∘ 1_0
			{n, 1, 2, 3}, // 1_1 ∘ 1_1, 1_1 ∘ u, 1_1 ∘ v
			{2, n, n, n}, // u ∘ 1_0
			{3, n, n, n}, // v ∘ 1_0
		},
	}
}

// IsMono reports whether m cancels on the left: m ∘ g = m ∘ h implies
// g = h for all g, h with target the source of m.
func (c *Cat) IsMono(m int) bool {
	// region mono
	for g := range c.Src {
		for h := range c.Src {
			if g != h && c.Tgt[g] == c.Src[m] && c.Tgt[h] == c.Src[m] && c.Src[g] == c.Src[h] &&
				c.Comp[m][g] == c.Comp[m][h] {
				return false
			}
		}
	}
	// endregion
	return true
}

// IsEpi reports whether e cancels on the right: g ∘ e = h ∘ e implies
// g = h for all g, h with source the target of e.
func (c *Cat) IsEpi(e int) bool {
	for g := range c.Src {
		for h := range c.Src {
			if g != h && c.Src[g] == c.Tgt[e] && c.Src[h] == c.Tgt[e] && c.Tgt[g] == c.Tgt[h] &&
				c.Comp[g][e] == c.Comp[h][e] {
				return false
			}
		}
	}
	return true
}

// Retraction returns a morphism r with r ∘ m = 1, so that m is a split
// monomorphism, and false when there is none.
func (c *Cat) Retraction(m int) (int, bool) {
	for _, r := range c.Hom(c.Tgt[m], c.Src[m]) {
		if c.Comp[r][m] == c.Id[c.Src[m]] {
			return r, true
		}
	}
	return None, false
}

// Section returns a morphism s with e ∘ s = 1, so that e is a split
// epimorphism, and false when there is none.
func (c *Cat) Section(e int) (int, bool) {
	for _, s := range c.Hom(c.Tgt[e], c.Src[e]) {
		if c.Comp[e][s] == c.Id[c.Tgt[e]] {
			return s, true
		}
	}
	return None, false
}

// Inverse returns the inverse of f when f is an isomorphism.
func (c *Cat) Inverse(f int) (int, bool) {
	for _, g := range c.Hom(c.Tgt[f], c.Src[f]) {
		if c.Comp[g][f] == c.Id[c.Src[f]] && c.Comp[f][g] == c.Id[c.Tgt[f]] {
			return g, true
		}
	}
	return None, false
}

// Monoids returns one multiplication table for each monoid with n elements
// up to isomorphism, with the unit 0. It tries every table with 0 as the
// unit, keeps the associative ones, and keeps one table of each class
// under the permutations that fix 0. It is meant for n <= 4.
func Monoids(n int) [][][]int {
	if n < 1 || n > 4 {
		panic("fincat: Monoids needs 1 <= n <= 4")
	}
	free := (n - 1) * (n - 1) // the entries a b with a, b != 0
	total := 1
	for i := 0; i < free; i++ {
		total *= n
	}
	perms := permsFixingZero(n)
	seen := map[string]bool{}
	var out [][][]int
	for code := 0; code < total; code++ {
		t := make([][]int, n)
		k := code
		for a := 0; a < n; a++ {
			t[a] = make([]int, n)
			for b := 0; b < n; b++ {
				switch {
				case a == 0:
					t[a][b] = b
				case b == 0:
					t[a][b] = a
				default:
					t[a][b] = k % n
					k /= n
				}
			}
		}
		if !associative(t) {
			continue
		}
		key := canonical(t, perms)
		if !seen[key] {
			seen[key] = true
			out = append(out, t)
		}
	}
	return out
}

func associative(t [][]int) bool {
	n := len(t)
	for a := 0; a < n; a++ {
		for b := 0; b < n; b++ {
			for d := 0; d < n; d++ {
				if t[t[a][b]][d] != t[a][t[b][d]] {
					return false
				}
			}
		}
	}
	return true
}

// canonical returns the smallest key of the table t under relabelling by
// the permutations p, which carry the product a b to p(a) p(b).
func canonical(t [][]int, perms [][]int) string {
	best := ""
	n := len(t)
	for _, p := range perms {
		u := make([][]int, n)
		for a := range u {
			u[a] = make([]int, n)
		}
		for a := 0; a < n; a++ {
			for b := 0; b < n; b++ {
				u[p[a]][p[b]] = p[t[a][b]]
			}
		}
		key := fmt.Sprint(u)
		if best == "" || key < best {
			best = key
		}
	}
	return best
}

func permsFixingZero(n int) [][]int {
	var out [][]int
	var rec func(prefix []int, used []bool)
	rec = func(prefix []int, used []bool) {
		if len(prefix) == n {
			out = append(out, append([]int{}, prefix...))
			return
		}
		for v := 1; v < n; v++ {
			if !used[v] {
				used[v] = true
				rec(append(prefix, v), used)
				used[v] = false
			}
		}
	}
	rec([]int{0}, make([]bool, n))
	return out
}
