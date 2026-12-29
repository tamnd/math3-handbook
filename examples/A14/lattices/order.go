// Package lattices has the programs of A14 Chapters 1 and 2. It stores a finite ordered set by its order relation,
// finds joins and meets, and tests whether the set is a lattice. It builds the lattices of the chapters: the divisors
// of a number, the partitions of a finite set and the subgroups of a small group of permutations. For Chapter 1 it
// counts the closure systems on a small set, finds the fixed points of an order-preserving map, and computes the
// Dedekind-MacNeille completion of a finite ordered set. For Chapter 2 it tests the modular and the distributive law,
// searches for the pentagon and the diamond, counts the small lattices, finds the prime filters and the
// representation by sets, and lists the monotone Boolean functions.
package lattices

import "errors"

// Poset is a finite ordered set on the elements 0, 1, ..., N - 1. Leq[i][j] reports whether i <= j.
type Poset struct {
	N   int
	Leq [][]bool
}

// New builds the ordered set with the relation leq. It returns an error if leq is not reflexive, antisymmetric and
// transitive.
func New(n int, leq func(i, j int) bool) (*Poset, error) {
	p := &Poset{N: n, Leq: make([][]bool, n)}
	for i := range n {
		p.Leq[i] = make([]bool, n)
		for j := range n {
			p.Leq[i][j] = leq(i, j)
		}
	}
	for i := range n {
		if !p.Leq[i][i] {
			return nil, errors.New("lattices: the relation is not reflexive")
		}
		for j := range n {
			if i != j && p.Leq[i][j] && p.Leq[j][i] {
				return nil, errors.New("lattices: the relation is not antisymmetric")
			}
			for k := range n {
				if p.Leq[i][j] && p.Leq[j][k] && !p.Leq[i][k] {
					return nil, errors.New("lattices: the relation is not transitive")
				}
			}
		}
	}
	return p, nil
}

// Join returns the least upper bound of a and b, and false if the two elements have none.
func (p *Poset) Join(a, b int) (int, bool) {
	// region join
	best := -1
	for u := range p.N {
		if !p.Leq[a][u] || !p.Leq[b][u] {
			continue // u is not an upper bound
		}
		if best == -1 || p.Leq[u][best] {
			best = u
		}
	}
	if best == -1 {
		return -1, false
	}
	for u := range p.N {
		if p.Leq[a][u] && p.Leq[b][u] && !p.Leq[best][u] {
			return -1, false // two minimal upper bounds, so no least one
		}
	}
	return best, true
	// endregion
}

// Meet returns the greatest lower bound of a and b, and false if the two elements have none.
func (p *Poset) Meet(a, b int) (int, bool) {
	return p.Dual().Join(a, b)
}

// Dual returns the ordered set with the order turned upside down.
func (p *Poset) Dual() *Poset {
	d := &Poset{N: p.N, Leq: make([][]bool, p.N)}
	for i := range p.N {
		d.Leq[i] = make([]bool, p.N)
		for j := range p.N {
			d.Leq[i][j] = p.Leq[j][i]
		}
	}
	return d
}

// IsLattice reports whether each pair of elements has a join and a meet.
func (p *Poset) IsLattice() bool {
	for a := range p.N {
		for b := range p.N {
			if _, ok := p.Join(a, b); !ok {
				return false
			}
			if _, ok := p.Meet(a, b); !ok {
				return false
			}
		}
	}
	return true
}

// Divisors returns the divisors of n in increasing order and the ordered set of them under divisibility.
func Divisors(n int) ([]int, *Poset) {
	var ds []int
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			ds = append(ds, d)
		}
	}
	p, _ := New(len(ds), func(i, j int) bool { return ds[j]%ds[i] == 0 })
	return ds, p
}

// SubsetPoset returns the ordered set of the given sets, coded as bit masks, under inclusion.
func SubsetPoset(sets []uint) *Poset {
	p, _ := New(len(sets), func(i, j int) bool { return sets[i]&^sets[j] == 0 })
	return p
}
