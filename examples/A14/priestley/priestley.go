// Package priestley computes with finite bounded distributive lattices and their Priestley spaces, for Chapter 4 of
// A14. A finite Priestley space is a finite ordered set with the discrete topology, so the package works with
// ordered sets. It finds the dual space of a finite lattice, both from its prime filters and from its
// join-irreducible elements. It builds the lattice of the up-sets of a finite ordered set, lists the distributive
// lattices of a given size, and computes the dual map of a homomorphism.
package priestley

import "github.com/tamnd/math3-handbook/examples/A14/lattices"

// leq reports whether a <= b in the lattice t.
func leq(t *lattices.Table, a, b int) bool { return t.Join[a][b] == b }

// Order returns the ordered set of the elements of the lattice t.
func Order(t *lattices.Table) *lattices.Poset {
	p, _ := lattices.New(t.N, func(a, b int) bool { return leq(t, a, b) })
	return p
}

// Bounds returns the least and the largest element of the lattice t, which has at least one element.
func Bounds(t *lattices.Table) (bot, top int) {
	for a := range t.N {
		bot, top = t.Meet[bot][a], t.Join[top][a]
	}
	return bot, top
}

// Dual returns the prime filters of t, as bit masks over its elements, and the ordered set of them under inclusion.
// It is the dual space X(t) with the discrete topology.
func Dual(t *lattices.Table) ([]uint, *lattices.Poset) {
	pf := t.PrimeFilters()
	return pf, lattices.SubsetPoset(pf)
}

// JoinSpace returns the join-irreducible elements of t and the ordered set of them with the order of t reversed:
// i <= j in the result exactly when js[j] <= js[i] in t.
func JoinSpace(t *lattices.Table) ([]int, *lattices.Poset) {
	js := t.JoinIrreducibles()
	p, _ := lattices.New(len(js), func(i, j int) bool { return leq(t, js[j], js[i]) })
	return js, p
}

// UpSets returns the up-sets of p as bit masks over its elements.
func UpSets(p *lattices.Poset) []uint {
	// region up-sets
	var out []uint
	for u := uint(0); u < 1<<p.N; u++ {
		ok := true
		for x := 0; x < p.N && ok; x++ {
			for y := 0; y < p.N && ok; y++ {
				if u>>x&1 == 1 && p.Leq[x][y] && u>>y&1 == 0 {
					ok = false // x is in u, x <= y, and y is not in u
				}
			}
		}
		if ok {
			out = append(out, u)
		}
	}
	return out
	// endregion
}

// UpSetLattice returns the lattice of the up-sets of p under inclusion. For the discrete topology these are the
// clopen up-sets.
func UpSetLattice(p *lattices.Poset) *lattices.Table {
	t, _ := lattices.SubsetPoset(UpSets(p)).Tables()
	return t
}

// Isomorphic reports whether there is an order isomorphism of p onto q. A search extends a partial bijection one
// element at a time and keeps the order in both directions.
func Isomorphic(p, q *lattices.Poset) bool {
	if p.N != q.N {
		return false
	}
	f := make([]int, p.N)
	used := make([]bool, q.N)
	var rec func(i int) bool
	rec = func(i int) bool {
		if i == p.N {
			return true
		}
		for y := range q.N {
			if used[y] {
				continue
			}
			ok := true
			for k := 0; k < i && ok; k++ {
				ok = p.Leq[k][i] == q.Leq[f[k]][y] && p.Leq[i][k] == q.Leq[y][f[k]]
			}
			if ok {
				f[i], used[y] = y, true
				if rec(i + 1) {
					return true
				}
				used[y] = false
			}
		}
		return false
	}
	return rec(0)
}

// DistributiveLattices returns one lattice of each isomorphism class of the distributive lattices with n elements,
// for 2 <= n <= 9. A lattice is a bottom, a top and an ordered set of n - 2 elements between them; the search lists
// the ordered sets in which i < j implies that i comes before j, as in the count of Chapter 2.
func DistributiveLattices(n int) []*lattices.Table {
	k := n - 2
	below := make([]uint, k) // below[j] is the set of the interior elements strictly below j
	var out []*lattices.Table
	var orders []*lattices.Poset
	var rec func(j int)
	rec = func(j int) {
		if j == k {
			p, _ := lattices.New(n, func(a, b int) bool {
				switch {
				case a == b || a == 0 || b == n-1:
					return true
				case b == 0 || a == n-1:
					return false
				}
				return below[b-1]>>(a-1)&1 == 1
			})
			t, ok := p.Tables()
			if !ok || !t.IsDistributive() {
				return
			}
			for _, q := range orders {
				if Isomorphic(p, q) {
					return
				}
			}
			out, orders = append(out, t), append(orders, p)
			return
		}
		for s := uint(0); s < 1<<j; s++ {
			closed := true // s must contain everything below its elements
			for i := range j {
				if s>>i&1 == 1 && below[i]&^s != 0 {
					closed = false
				}
			}
			if closed {
				below[j] = s
				rec(j + 1)
			}
		}
	}
	rec(0)
	return out
}

// IsBoundedHom reports whether h, the table of a map of l to m, keeps joins, meets, the least and the largest element.
func IsBoundedHom(l, m *lattices.Table, h []int) bool {
	lb, lt := Bounds(l)
	mb, mt := Bounds(m)
	if h[lb] != mb || h[lt] != mt {
		return false
	}
	for a := range l.N {
		for b := range l.N {
			if h[l.Join[a][b]] != m.Join[h[a]][h[b]] || h[l.Meet[a][b]] != m.Meet[h[a]][h[b]] {
				return false
			}
		}
	}
	return true
}

// DualMap returns the dual map of a bounded homomorphism h of l to m. Entry k is the number, in the list pl of the
// prime filters of l, of the inverse image of the prime filter pm[k] of m; it is -1 if that set is not in pl.
func DualMap(pl, pm []uint, h []int) []int {
	// region dual-map
	index := map[uint]int{}
	for i, f := range pl {
		index[f] = i
	}
	out := make([]int, len(pm))
	for k, g := range pm {
		var f uint // the set of the a with h(a) in g
		for a, ha := range h {
			if g>>ha&1 == 1 {
				f |= 1 << a
			}
		}
		i, ok := index[f]
		if !ok {
			i = -1
		}
		out[k] = i
	}
	return out
	// endregion
}

// Chain returns the chain 0 < 1 < ... < n - 1 as a lattice.
func Chain(n int) *lattices.Table {
	p, _ := lattices.New(n, func(a, b int) bool { return a <= b })
	t, _ := p.Tables()
	return t
}

// Free returns the free bounded distributive lattice on n generators, as the monotone Boolean functions of n
// variables ordered pointwise, and the functions themselves. A function is a bit mask over the 2^n points.
func Free(n int) (*lattices.Table, []uint) {
	var fs []uint
	for _, f := range lattices.MonotoneFunctions(n) {
		fs = append(fs, uint(f))
	}
	t, _ := lattices.SubsetPoset(fs).Tables()
	return t, fs
}

// Cube returns the ordered set 2^n: the subsets of {0, ..., n - 1}, as bit masks, under inclusion.
func Cube(n int) *lattices.Poset {
	p, _ := lattices.New(1<<n, func(a, b int) bool { return a&^b == 0 })
	return p
}
