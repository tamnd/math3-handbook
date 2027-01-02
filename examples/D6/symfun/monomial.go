package symfun

import (
	"math/big"

	"sync"
)

// pm(λ, μ) is the coefficient of m_μ in p_λ: the number of ways to put the
// parts of λ into ℓ(μ) labelled boxes so that box j holds the sum μ_j.
func pm(l, m Partition) *big.Int {
	if l.Size() != m.Size() {
		return new(big.Int)
	}
	room := append(Partition{}, m...)
	var rec func(i int) *big.Int
	rec = func(i int) *big.Int {
		if i == len(l) {
			for _, r := range room {
				if r != 0 {
					return new(big.Int)
				}
			}
			return big.NewInt(1)
		}
		s := new(big.Int)
		for j := range room {
			if room[j] >= l[i] {
				room[j] -= l[i]
				s.Add(s, rec(i+1))
				room[j] += l[i]
			}
		}
		return s
	}
	return rec(0)
}

var (
	mu     sync.Mutex
	mCache = map[string]Func{}
)

// M returns the monomial symmetric function m_λ in the power-sum basis. It
// solves the triangular system p_λ = sum over μ ≥ λ of pm(λ, μ) m_μ.
func M(l Partition) Func {
	mu.Lock()
	f, ok := mCache[l.String()]
	mu.Unlock()
	if ok {
		return f
	}
	f = PL(l)
	for _, m := range Partitions(l.Size()) {
		if m.String() == l.String() {
			break
		}
		if c := pm(l, m); c.Sign() != 0 {
			f = f.Sub(M(m).Scale(new(big.Rat).SetInt(c)))
		}
	}
	f = f.Scale(new(big.Rat).SetFrac(big.NewInt(1), pm(l, l)))
	mu.Lock()
	mCache[l.String()] = f
	mu.Unlock()
	return f
}

// Monomial returns the coordinates of f in the monomial basis, in the order
// of Terms.
func (f Func) Monomial() ([]Partition, []*big.Rat) {
	var g Func
	for _, t := range f.t {
		for _, m := range Partitions(t.part.Size()) {
			if c := pm(t.part, m); c.Sign() != 0 {
				g.add(m, new(big.Rat).Mul(t.coeff, new(big.Rat).SetInt(c)))
			}
		}
	}
	return g.Terms()
}

// MonomialCoeff returns the coefficient of m_μ in f.
func (f Func) MonomialCoeff(m Partition) *big.Rat {
	s := new(big.Rat)
	for _, t := range f.t {
		if c := pm(t.part, m); c.Sign() != 0 {
			s.Add(s, new(big.Rat).Mul(t.coeff, new(big.Rat).SetInt(c)))
		}
	}
	return s
}

// IsIntegral reports whether all the monomial coordinates of f are
// integers, that is, whether f lies in the ring Λ over the integers.
func (f Func) IsIntegral() bool {
	_, cs := f.Monomial()
	for _, c := range cs {
		if !c.IsInt() {
			return false
		}
	}
	return true
}

// FromMonomial builds the function with the given monomial coordinates.
func FromMonomial(ls []Partition, cs []*big.Rat) Func {
	var f Func
	for i, l := range ls {
		f = f.Add(M(l).Scale(cs[i]))
	}
	return f
}
