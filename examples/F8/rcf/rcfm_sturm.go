package rcf

import "math/big"

// SturmChain returns the chain of Section 6.4: p_0 = p, p_1 = p', and
// p_{i+1} = -(the remainder of p_{i-1} after division by p_i), up to the
// last polynomial that is not zero. It returns nil for the zero polynomial.
func SturmChain(p Poly) []Poly {
	if len(p) == 0 {
		return nil
	}
	// region chain
	chain := []Poly{p}
	next := p.Deriv()
	for len(next) > 0 {
		chain = append(chain, next)
		r := chain[len(chain)-2].Rem(next)
		next = r.Scale(big.NewRat(-1, 1))
	}
	return chain
	// endregion
}

// Changes returns the number of sign changes in the list s of signs, where
// the zeros are left out.
func Changes(s []int) int {
	n, last := 0, 0
	for _, v := range s {
		if v == 0 {
			continue
		}
		if last != 0 && v != last {
			n++
		}
		last = v
	}
	return n
}

// V returns the number of sign changes of the chain at the point a.
func V(chain []Poly, a *big.Rat) int {
	s := make([]int, len(chain))
	for i, q := range chain {
		s[i] = q.SignAt(a)
	}
	return Changes(s)
}

// VInf returns the number of sign changes of the chain for all large x if
// e = 1, and for all small x if e = -1.
func VInf(chain []Poly, e int) int {
	s := make([]int, len(chain))
	for i, q := range chain {
		s[i] = q.SignInf(e)
	}
	return Changes(s)
}

// CountRoots returns the number of different roots of p in the open
// interval (a, b), by Sturm's theorem. It panics unless p is not zero,
// a < b, p(a) is not zero and p(b) is not zero.
func CountRoots(p Poly, a, b *big.Rat) int {
	if len(p) == 0 || a.Cmp(b) >= 0 || p.SignAt(a) == 0 || p.SignAt(b) == 0 {
		panic("rcf: CountRoots needs p != 0, a < b, p(a) != 0 and p(b) != 0")
	}
	c := SturmChain(p)
	return V(c, a) - V(c, b)
}

// CountAllRoots returns the number of different roots of p != 0 in a real
// closed field.
func CountAllRoots(p Poly) int {
	c := SturmChain(p)
	return VInf(c, -1) - VInf(c, 1)
}

// RootBound returns M = 1 + |c_0/c_n| + ... + |c_{n-1}/c_n| for p of degree
// n >= 1. By the lemma on large arguments, p has no root outside (-M, M).
func RootBound(p Poly) *big.Rat {
	m := big.NewRat(1, 1)
	for i := 0; i < p.Deg(); i++ {
		t := new(big.Rat).Quo(p[i], p.Lead())
		m.Add(m, t.Abs(t))
	}
	return m
}

// An Interval is the open interval (Lo, Hi) with rational end points.
type Interval struct{ Lo, Hi *big.Rat }

// Isolate returns open intervals in increasing order such that each one
// contains exactly one root of p, and each root of p lies in one of them.
// The end points are not roots of p. The polynomial p must not be zero.
func Isolate(p Poly) []Interval {
	if p.Deg() < 1 {
		return nil
	}
	c := SturmChain(p)
	m := RootBound(p)
	var out []Interval
	var walk func(a, b *big.Rat, va, vb int)
	walk = func(a, b *big.Rat, va, vb int) {
		switch va - vb {
		case 0:
		case 1:
			out = append(out, Interval{a, b})
		default:
			d := cut(p, a, b)
			vd := V(c, d)
			walk(a, d, va, vd)
			walk(d, b, vd, vb)
		}
	}
	lo := new(big.Rat).Neg(m)
	walk(lo, m, V(c, lo), V(c, m))
	return out
}

// cut returns a point of (a, b) that is not a root of p. It tries the points
// a + (b - a)/k for k = 2, 3, ..., and at most deg p of them are roots.
func cut(p Poly, a, b *big.Rat) *big.Rat {
	d := new(big.Rat).Sub(b, a)
	for k := int64(2); ; k++ {
		x := new(big.Rat).Mul(d, big.NewRat(1, k))
		x.Add(x, a)
		if p.SignAt(x) != 0 {
			return x
		}
	}
}
