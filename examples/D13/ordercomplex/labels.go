package ordercomplex

import (
	"math/bits"

	"github.com/tamnd/math3-handbook/examples/D13/lattice"
)

// Labelling gives an integer label to each cover x < y.
type Labelling func(x, y int) int

// FromLattice returns the lattice l as a poset.
func FromLattice(l *lattice.Lattice) *Poset {
	return NewPoset(l.N, func(x, y int) bool { return x != y && l.Leq[x][y] })
}

// MaximalChains returns the maximal chains x = x_0 < x_1 < ... < x_k = y of the interval [x, y], as lists of elements.
func (p *Poset) MaximalChains(x, y int) [][]int {
	var out [][]int
	var walk func(c []int)
	walk = func(c []int) {
		top := c[len(c)-1]
		if top == y {
			out = append(out, append([]int(nil), c...))
			return
		}
		for z := range p.N {
			if p.Covers(top, z) && (z == y || p.Less[z][y]) {
				walk(append(c, z))
			}
		}
	}
	walk([]int{x})
	return out
}

// Word returns the labels of the covers of the chain c, from the bottom up.
func Word(c []int, lab Labelling) []int {
	w := make([]int, len(c)-1)
	for i := range w {
		w[i] = lab(c[i], c[i+1])
	}
	return w
}

// region falling
// Increasing reports whether the word is strictly increasing, and Falling whether it is weakly decreasing.
func Increasing(w []int) bool {
	for i := 1; i < len(w); i++ {
		if w[i-1] >= w[i] {
			return false
		}
	}
	return true
}

func Falling(w []int) bool {
	for i := 1; i < len(w); i++ {
		if w[i-1] < w[i] {
			return false
		}
	}
	return true
}

// endregion

// lexLess reports whether the word u comes strictly before the word v of the same length.
func lexLess(u, v []int) bool {
	for i := range u {
		if u[i] != v[i] {
			return u[i] < v[i]
		}
	}
	return false
}

// IsEL reports whether lab is an EL-labelling of p: each interval [x, y] with x < y has exactly one maximal chain
// with a strictly increasing word, and that word comes strictly before the words of all other maximal chains.
func IsEL(p *Poset, lab Labelling) bool {
	for x := range p.N {
		for y := range p.N {
			if !p.Less[x][y] {
				continue
			}
			cs := p.MaximalChains(x, y)
			inc := -1
			for k, c := range cs {
				if Increasing(Word(c, lab)) {
					if inc >= 0 {
						return false
					}
					inc = k
				}
			}
			if inc < 0 {
				return false
			}
			for k, c := range cs {
				if k != inc && !lexLess(Word(cs[inc], lab), Word(c, lab)) {
					return false
				}
			}
		}
	}
	return true
}

// CountFalling counts the maximal chains of [x, y] with a weakly decreasing word.
func (p *Poset) CountFalling(x, y int, lab Labelling) int {
	n := 0
	for _, c := range p.MaximalChains(x, y) {
		if Falling(Word(c, lab)) {
			n++
		}
	}
	return n
}

// region semimodular
// SemimodularLabels returns the labelling of a finite semimodular lattice l by the list irr of its join-irreducible
// elements in the order of a linear extension: the label of x < y is the least index a with x v irr[a] = y.
func SemimodularLabels(l *lattice.Lattice, irr []int) Labelling {
	return func(x, y int) int {
		for a, j := range irr {
			if l.Join(x, j) == y {
				return a + 1
			}
		}
		return 0
	}
}

// endregion

// IrrExtension returns the join-irreducible elements of l in an order in which each comes after those below it.
func IrrExtension(l *lattice.Lattice) []int {
	irr := l.JoinIrreducible()
	q := NewPoset(len(irr), func(a, b int) bool { return a != b && l.Leq[irr[a]][irr[b]] })
	var out []int
	for _, a := range Extension(q) {
		out = append(out, irr[a])
	}
	return out
}

// Descents returns the set of the positions i in 1, ..., len(w)-1 with w[i-1] >= w[i], as a bit mask with bit i.
func Descents(w []int) uint64 {
	var d uint64
	for i := 1; i < len(w); i++ {
		if w[i-1] >= w[i] {
			d |= 1 << uint(i)
		}
	}
	return d
}

// RankSelected returns alpha(S) and beta(S) for each set S of ranks in 1, ..., n-1, as maps from bit masks, for a
// graded poset with bottom bot, top top and rank function rho. Here alpha(S) counts the maximal chains of the
// elements with rank in S, together with bot and top, and beta(S) is the sum of (-1)^|S - T| alpha(T) over T in S.
func (p *Poset) RankSelected(bot, top int, rho []int) (alpha, beta map[uint64]int) {
	n := rho[top]
	alpha, beta = map[uint64]int{}, map[uint64]int{}
	for s := uint64(0); s < 1<<uint(n); s += 2 {
		// bot first, top last, and the elements with rank in S between them
		elems := []int{bot}
		for z := range p.N {
			if z != bot && z != top && s>>uint(rho[z])&1 == 1 {
				elems = append(elems, z)
			}
		}
		elems = append(elems, top)
		q := p.Sub(elems)
		alpha[s] = len(q.MaximalChains(0, len(elems)-1))
	}
	for s := range alpha {
		for t := range alpha {
			if t&^s == 0 {
				if bits.OnesCount64(s&^t)%2 == 0 {
					beta[s] += alpha[t]
				} else {
					beta[s] -= alpha[t]
				}
			}
		}
	}
	return alpha, beta
}

// region partitions
// FallingPartitions returns the number of falling chains of the partition lattice of {1, ..., n}, for the labels
// of SemimodularLabels with the join-irreducible elements in the order of IrrExtension.
func FallingPartitions(n int) int {
	l, _ := lattice.Partitions(n)
	p := FromLattice(l)
	lab := SemimodularLabels(l, IrrExtension(l))
	return p.CountFalling(l.Bottom(), l.Top(), lab)
}

// endregion
