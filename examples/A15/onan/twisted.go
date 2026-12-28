package onan

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A15/fitting"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// A TwistedWreath is the twisted wreath product N x| K, where N is the group
// of the functions f from K to T with f(ab) = phi(b)^{-1}(f(a)) for all b in
// the subgroup L of K.
type TwistedWreath struct {
	T, K *fitting.Group
	phi  map[int]perm.Perm // phi[b] is an automorphism of T, for b in L
	reps []int             // representatives r_i of the cosets r_iL, the first is 1
	at   []int             // the element c of K lies in the coset reps[at[c]]L
}

// An Elem is the product of f in N and a in K. Of f only the values at the
// representatives are kept.
type Elem struct {
	F []int
	A int
}

// NewTwisted builds the twisted wreath product. The keys of phi are the
// elements of L.
func NewTwisted(t, k *fitting.Group, phi map[int]perm.Perm) *TwistedWreath {
	w := &TwistedWreath{T: t, K: k, phi: phi, at: make([]int, len(k.Elems))}
	for c := range w.at {
		w.at[c] = -1
	}
	for c := range w.at {
		if w.at[c] < 0 {
			for b := range phi {
				w.at[k.Mul(c, b)] = len(w.reps)
			}
			w.reps = append(w.reps, c)
		}
	}
	return w
}

// region twisted

// Value returns f(c) for any c in K. It writes c = rb with b in L.
func (w *TwistedWreath) Value(f []int, c int) int {
	i := w.at[c]
	b := w.K.Mul(w.K.Inv(w.reps[i]), c)
	return w.phi[b].Inv()[f[i]]
}

// Act returns the function c -> f(a^{-1}c).
func (w *TwistedWreath) Act(a int, f []int) []int {
	out := make([]int, len(f))
	for i, r := range w.reps {
		out[i] = w.Value(f, w.K.Mul(w.K.Inv(a), r))
	}
	return out
}

// Mul returns the product (f, a)(g, b) = (f * a(g), ab).
func (w *TwistedWreath) Mul(x, y Elem) Elem {
	g := w.Act(x.A, y.F)
	for i := range g {
		g[i] = w.T.Mul(x.F[i], g[i])
	}
	return Elem{g, w.K.Mul(x.A, y.A)}
}

// endregion

// Degree returns |T|^k, the number of points, and Order the order |T|^k |K|.
func (w *TwistedWreath) Degree() *big.Int {
	return new(big.Int).Exp(big.NewInt(int64(len(w.T.Elems))), big.NewInt(int64(len(w.reps))), nil)
}

// Order returns the order of the group.
func (w *TwistedWreath) Order() *big.Int {
	return new(big.Int).Mul(w.Degree(), big.NewInt(int64(len(w.K.Elems))))
}

// OnCopies returns f in N as a permutation of k copies of the points of T. On
// the copy i it acts as f(r_i).
func (w *TwistedWreath) OnCopies(f []int) perm.Perm {
	m := len(w.T.Elems[0])
	p := make(perm.Perm, m*len(f))
	for i, u := range f {
		for x := range m {
			p[i*m+x] = i*m + w.T.Elems[u][x]
		}
	}
	return p
}
