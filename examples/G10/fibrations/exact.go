// Package fibrations fills in the long exact sequences of homotopy groups of
// the bundles of G10 Chapter 2. The groups are finitely generated abelian
// groups, and Solve applies the rules of alg:fibr-exact-solve: a term between
// two zeros is zero, a term between 0 -> . -> . -> 0 is an isomorphic copy of
// its neighbour, an extension by a free group splits, and in a stretch between
// two zeros the ranks and the orders fit (lem:fibr-ranks-orders). The file
// bundles.go writes down the sequences of the bundles of Sections 2.4 and 2.9.
package fibrations

import (
	"errors"
	"fmt"
	"sort"
	"strings"
)

// A Group is Z^Rank x Z/d_1 x ... x Z/d_t with invariant factors d_1 | d_2 |
// ... | d_t, each at least 2. Use NewGroup to build one from any list of
// cyclic orders.
type Group struct {
	Rank    int
	Torsion []int
}

// Zero is the trivial group, and Z is the group of integers.
var (
	Zero = Group{}
	Z    = Group{Rank: 1}
)

// Cyclic returns Z/n for n >= 1.
func Cyclic(n int) Group { return NewGroup(0, n) }

// NewGroup returns Z^rank x Z/n_1 x ... x Z/n_k in the normal form of
// invariant factors. Orders 1 are dropped.
func NewGroup(rank int, orders ...int) Group {
	// region normal-form
	powers := map[int][]int{} // prime -> prime powers
	for _, n := range orders {
		if n < 1 {
			panic(fmt.Sprintf("fibrations: order %d of a cyclic group", n))
		}
		for p := 2; n > 1; p++ {
			if p*p > n {
				p = n
			}
			q := 1
			for n%p == 0 {
				n /= p
				q *= p
			}
			if q > 1 {
				powers[p] = append(powers[p], q)
			}
		}
	}
	// The largest invariant factor takes the largest power of each prime, the
	// next one the second largest, and so on.
	t := 0
	for _, qs := range powers {
		sort.Sort(sort.Reverse(sort.IntSlice(qs)))
		t = max(t, len(qs))
	}
	d := make([]int, t)
	for i := range d {
		d[i] = 1
	}
	for _, qs := range powers {
		for i, q := range qs {
			d[t-1-i] *= q
		}
	}
	// endregion
	if t == 0 {
		d = nil
	}
	return Group{Rank: rank, Torsion: d}
}

// Product returns g x h.
func Product(g, h Group) Group {
	return NewGroup(g.Rank+h.Rank, append(append([]int{}, g.Torsion...), h.Torsion...)...)
}

// IsZero reports whether g is trivial.
func (g Group) IsZero() bool { return g.Rank == 0 && len(g.Torsion) == 0 }

// IsFree reports whether g has no torsion.
func (g Group) IsFree() bool { return len(g.Torsion) == 0 }

// IsFinite reports whether g has rank 0.
func (g Group) IsFinite() bool { return g.Rank == 0 }

// Order returns the order of a finite group.
func (g Group) Order() int {
	if !g.IsFinite() {
		panic("fibrations: the order of an infinite group")
	}
	n := 1
	for _, d := range g.Torsion {
		n *= d
	}
	return n
}

// Equal reports whether g and h are isomorphic.
func (g Group) Equal(h Group) bool {
	if g.Rank != h.Rank || len(g.Torsion) != len(h.Torsion) {
		return false
	}
	for i := range g.Torsion {
		if g.Torsion[i] != h.Torsion[i] {
			return false
		}
	}
	return true
}

func (g Group) String() string {
	var parts []string
	switch {
	case g.Rank == 1:
		parts = append(parts, "Z")
	case g.Rank > 1:
		parts = append(parts, fmt.Sprintf("Z^%d", g.Rank))
	}
	for _, d := range g.Torsion {
		parts = append(parts, fmt.Sprintf("Z/%d", d))
	}
	if len(parts) == 0 {
		return "0"
	}
	return strings.Join(parts, " x ")
}

// A Term is one term of an exact sequence. If Known is false, RankKnown and
// OrderKnown record what rule (d) found about the term.
type Term struct {
	Name       string
	Known      bool
	G          Group
	RankKnown  bool
	Rank       int
	OrderKnown bool
	Order      int
}

// KnownTerm and UnknownTerm build terms.
func KnownTerm(name string, g Group) Term { return Term{Name: name, Known: true, G: g} }

// UnknownTerm returns a term with no information.
func UnknownTerm(name string) Term { return Term{Name: name} }

func (t Term) String() string {
	if t.Known {
		return t.Name + " = " + t.G.String()
	}
	s := t.Name + " = ?"
	if t.RankKnown {
		s += fmt.Sprintf(" (rank %d", t.Rank)
		if t.OrderKnown {
			s += fmt.Sprintf(", order %d", t.Order)
		}
		s += ")"
	}
	return s
}

// ErrInconsistent reports input that no exact sequence can have.
var ErrInconsistent = errors.New("fibrations: the terms cannot form an exact sequence")

func isZero(seq []Term, k int) bool {
	return k >= 0 && k < len(seq) && seq[k].Known && seq[k].G.IsZero()
}

// set makes seq[k] the group g and reports whether this changed the term.
func set(seq []Term, k int, g Group) (bool, error) {
	if seq[k].Known {
		if !seq[k].G.Equal(g) {
			return false, fmt.Errorf("%w: %s is %s and %s", ErrInconsistent, seq[k].Name, seq[k].G, g)
		}
		return false, nil
	}
	if seq[k].RankKnown && seq[k].Rank != g.Rank ||
		seq[k].OrderKnown && (!g.IsFinite() || g.Order() != seq[k].Order) {
		return false, fmt.Errorf("%w: %s cannot be %s", ErrInconsistent, seq[k].Name, g)
	}
	seq[k] = Term{Name: seq[k].Name, Known: true, G: g}
	return true, nil
}

// Solve fills in the terms of the exact sequence seq by the rules of
// alg:fibr-exact-solve and returns a new slice. Exactness is assumed at each
// term except the first and the last.
func Solve(seq []Term) ([]Term, error) {
	out := append([]Term(nil), seq...)
	for {
		changed := false
		for k := 1; k+1 < len(out); k++ {
			// region rules
			var c bool
			var err error
			// (a) 0 -> G_k -> 0.
			if isZero(out, k-1) && isZero(out, k+1) {
				if c, err = set(out, k, Zero); err != nil {
					return nil, err
				}
				changed = changed || c
			}
			// (b) 0 -> G_k -> G_{k+1} -> 0.
			if isZero(out, k-1) && isZero(out, k+2) {
				switch {
				case out[k].Known:
					c, err = set(out, k+1, out[k].G)
				case out[k+1].Known:
					c, err = set(out, k, out[k+1].G)
				}
				if err != nil {
					return nil, err
				}
				changed = changed || c
			}
			// (c) 0 -> G_k -> G_{k+1} -> G_{k+2} -> 0 with G_{k+2} free.
			if isZero(out, k-1) && isZero(out, k+3) && out[k].Known && out[k+2].Known && out[k+2].G.IsFree() {
				if c, err = set(out, k+1, Product(out[k].G, out[k+2].G)); err != nil {
					return nil, err
				}
				changed = changed || c
			}
			// endregion
		}
		c, err := countRule(out)
		if err != nil {
			return nil, err
		}
		if !changed && !c {
			return out, nil
		}
	}
}

// countRule is rule (d): in each stretch between two consecutive zero terms
// with one unknown term, the ranks and the orders fit.
func countRule(out []Term) (bool, error) {
	// region count
	changed := false
	var zeros []int
	for k := range out {
		if isZero(out, k) {
			zeros = append(zeros, k)
		}
	}
	for z := 0; z+1 < len(zeros); z++ {
		a, b := zeros[z]+1, zeros[z+1]-1
		x, unknown := -1, 0
		for k := a; k <= b; k++ {
			if !out[k].Known {
				x, unknown = k, unknown+1
			}
		}
		if unknown != 1 {
			continue
		}
		sign := func(k int) int {
			if (k-a)%2 == 0 {
				return 1
			}
			return -1
		}
		// sum of sign(k) rank G_k = 0, so rank X = -sign(x) times the rest.
		rest, finite := 0, true
		num, den := 1, 1 // |X| = num/den
		for k := a; k <= b; k++ {
			if k == x {
				continue
			}
			g := out[k].G
			rest += sign(k) * g.Rank
			if !g.IsFinite() {
				finite = false
				continue
			}
			// prod |G_k|^sign(k) = 1.
			if sign(k) == sign(x) {
				den *= g.Order()
			} else {
				num *= g.Order()
			}
		}
		rank := -sign(x) * rest
		if rank < 0 {
			return false, fmt.Errorf("%w: rank %d for %s", ErrInconsistent, rank, out[x].Name)
		}
		if !out[x].RankKnown {
			out[x].RankKnown, out[x].Rank = true, rank
			changed = true
		}
		if rank != 0 || !finite {
			continue
		}
		if num%den != 0 {
			return false, fmt.Errorf("%w: order %d/%d for %s", ErrInconsistent, num, den, out[x].Name)
		}
		order := num / den
		if !out[x].OrderKnown {
			out[x].OrderKnown, out[x].Order = true, order
			changed = true
		}
		if order == 1 || isPrime(order) {
			if _, err := set(out, x, Cyclic(order)); err != nil {
				return false, err
			}
			changed = true
		}
	}
	// endregion
	return changed, nil
}

func isPrime(n int) bool {
	if n < 2 {
		return false
	}
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			return false
		}
	}
	return true
}
