// Package interactive has the programs of Chapter 10 of D14: the sum-check protocol, Shen's protocol
// for quantified formulas, the set lower bound protocol, and the pairs of a graph and a symmetry.
package interactive

import "math/rand/v2"

// Field is the field with p elements, for a prime p below 2^31. Its elements are the numbers from 0 to p-1.
type Field int64

// Norm is the residue of a, also for a negative a.
func (p Field) Norm(a int64) int64 { return (a%int64(p) + int64(p)) % int64(p) }

// Inverse is a^(p-2), the inverse of a if a is not 0.
func (p Field) Inverse(a int64) int64 {
	out, base := int64(1), p.Norm(a)
	for e := int64(p) - 2; e > 0; e >>= 1 {
		if e&1 == 1 {
			out = out * base % int64(p)
		}
		base = base * base % int64(p)
	}
	return out
}

// At is the value at x of the polynomial of degree less than len(s) with the values s[0], s[1], ... at
// the points 0, 1, ..., by the formula of Lagrange.
func (p Field) At(s []int64, x int64) int64 {
	var sum int64
	for i, v := range s {
		for j := range s {
			if j != i {
				v = p.Norm(v*p.Norm(x-int64(j))) * p.Inverse(int64(i-j)) % int64(p)
			}
		}
		sum += v
	}
	return p.Norm(sum)
}

// region sumcheck

// Poly is a polynomial in len(Deg) variables over F_p. Deg[i] bounds its degree in the variable i.
type Poly struct {
	Deg []int
	At  func(point []int64) int64
}

// Prover returns the message of a round: the values at 0, 1, ..., Deg[i] of a polynomial. The number of
// the round is i = len(r), and r has the points of the rounds before. The present claim is c.
type Prover func(r []int64, c int64) []int64

// SumCheck checks the claim that the values of g at all points with coordinates 0 and 1 have the sum c.
// It returns the answer, the points and the claims, the first claim included.
func SumCheck(p Field, g Poly, c int64, prove Prover, rng *rand.Rand) (ok bool, r, claims []int64) {
	claims = []int64{c}
	for _, d := range g.Deg {
		s := prove(r, c)
		if len(s) != d+1 || p.Norm(s[0]+s[1]) != c {
			return false, r, claims
		}
		x := rng.Int64N(int64(p)) // the coins of this round
		c = p.At(s, x)
		r, claims = append(r, x), append(claims, c)
	}
	return g.At(r) == c, r, claims
}

// endregion sumcheck

// Honest is the prover that sends the true partial sums. Each degree must be at least 1.
func Honest(p Field, g Poly) Prover {
	return func(r []int64, _ int64) []int64 {
		i := len(r)
		s := make([]int64, g.Deg[i]+1)
		x := make([]int64, len(g.Deg))
		copy(x, r)
		for v := range s {
			x[i] = int64(v)
			for w := range 1 << (len(x) - i - 1) {
				for j := i + 1; j < len(x); j++ {
					x[j] = int64(w >> (j - i - 1) & 1)
				}
				s[v] += g.At(x)
			}
			s[v] = p.Norm(s[v])
		}
		return s
	}
}

// Liar is a prover for a false claim. It adds to the true message a polynomial that corrects the sum of
// the values at 0 and 1 and has as many zeros as the degree allows, at random places. After a lucky point
// it is honest.
func Liar(p Field, g Poly, rng *rand.Rand) Prover {
	honest := Honest(p, g)
	return func(r []int64, c int64) []int64 {
		s := honest(r, c)
		gap := p.Norm(c - s[0] - s[1])
		if gap == 0 {
			return s
		}
		for {
			e := make([]int64, len(s))
			for i := range e {
				e[i] = 1
			}
			for range len(s) - 1 {
				zero := rng.Int64N(int64(p))
				for i := range e {
					e[i] = p.Norm(e[i] * p.Norm(int64(i)-zero))
				}
			}
			if sum := p.Norm(e[0] + e[1]); sum != 0 {
				scale := gap * p.Inverse(sum) % int64(p)
				for i := range s {
					s[i] = p.Norm(s[i] + e[i]*scale)
				}
				return s
			}
		}
	}
}

// Literal is a variable with the number Var, counted from 0. Neg says that it is negated.
type Literal struct {
	Var int
	Neg bool
}

// Arithmetize is the polynomial of a conjunction of clauses in n variables. The degree in a variable is
// the number of its occurrences.
func Arithmetize(p Field, n int, clauses [][]Literal) Poly {
	deg := make([]int, n)
	for _, cl := range clauses {
		for _, l := range cl {
			deg[l.Var]++
		}
	}
	return Poly{deg, func(x []int64) int64 {
		prod := int64(1)
		for _, cl := range clauses {
			miss := int64(1) // the product of 1 - l over the literals l
			for _, l := range cl {
				if l.Neg {
					miss = miss * x[l.Var] % int64(p)
				} else {
					miss = miss * p.Norm(1-x[l.Var]) % int64(p)
				}
			}
			prod = prod * p.Norm(1-miss) % int64(p)
		}
		return prod
	}}
}
