// Package regions has the programs of D13 Chapter 13. It finds the regions and the faces of a real arrangement
// with exact rational arithmetic, by their sign vectors. A sign vector is kept when its system of strict and weak
// linear inequalities has a solution, and Fourier-Motzkin elimination decides that. The package also tests
// whether a region is relatively bounded, computes the beta invariant of a matroid from its rank function,
// lists parking functions and gives the labels of Pak and Stanley to the regions of the Shi arrangement.
package regions

import (
	"math/big"
	"strings"

	"github.com/tamnd/math3-handbook/examples/D13/arrangement"
)

// ineq is the condition c·x + d > 0 (strict) or c·x + d >= 0 (weak).
type ineq struct {
	c      []*big.Rat
	d      *big.Rat
	strict bool
}

func key(q ineq) string {
	var sb strings.Builder
	for _, r := range q.c {
		sb.WriteString(r.RatString())
		sb.WriteByte(',')
	}
	sb.WriteString(q.d.RatString())
	return sb.String()
}

// scaled divides q by the largest absolute value of its coefficients, so that equal conditions get equal keys.
func scaled(q ineq) ineq {
	m := new(big.Rat)
	for _, r := range q.c {
		if a := new(big.Rat).Abs(r); a.Cmp(m) > 0 {
			m = a
		}
	}
	if m.Sign() == 0 {
		return q
	}
	inv := new(big.Rat).Inv(m)
	out := ineq{c: make([]*big.Rat, len(q.c)), d: new(big.Rat).Mul(q.d, inv), strict: q.strict}
	for i, r := range q.c {
		out.c[i] = new(big.Rat).Mul(r, inv)
	}
	return out
}

// feasible reports whether some x in Q^n satisfies all conditions. It removes the last variable by
// Fourier-Motzkin elimination: a lower and an upper bound for it combine to one condition, which is strict
// when one of the two is strict.
func feasible(sys []ineq, n int) bool {
	seen := map[string]int{}
	var list []ineq
	for _, q := range sys {
		zero := true
		for _, r := range q.c {
			if r.Sign() != 0 {
				zero = false
				break
			}
		}
		if zero {
			if q.d.Sign() < 0 || (q.strict && q.d.Sign() == 0) {
				return false
			}
			continue
		}
		q = scaled(q)
		k := key(q)
		if i, ok := seen[k]; ok {
			list[i].strict = list[i].strict || q.strict
			continue
		}
		seen[k] = len(list)
		list = append(list, q)
	}
	if n == 0 || len(list) == 0 {
		return true
	}
	last := n - 1
	var pos, neg, next []ineq
	for _, q := range list {
		switch q.c[last].Sign() {
		case 1:
			pos = append(pos, q)
		case -1:
			neg = append(neg, q)
		default:
			next = append(next, ineq{c: q.c[:last], d: q.d, strict: q.strict})
		}
	}
	for _, p := range pos {
		for _, q := range neg {
			alpha := p.c[last]
			beta := new(big.Rat).Neg(q.c[last])
			r := ineq{c: make([]*big.Rat, last), strict: p.strict || q.strict}
			for i := range last {
				r.c[i] = new(big.Rat).Add(new(big.Rat).Mul(beta, p.c[i]), new(big.Rat).Mul(alpha, q.c[i]))
			}
			r.d = new(big.Rat).Add(new(big.Rat).Mul(beta, p.d), new(big.Rat).Mul(alpha, q.d))
			next = append(next, r)
		}
	}
	return feasible(next, last)
}

// side is the condition s(a·x - b) > 0 for s = +1 or -1, or a·x - b >= 0 and -(a·x - b) >= 0 for s = 0.
func side(h arrangement.Hyperplane, s int) []ineq {
	pos := ineq{c: h.A, d: new(big.Rat).Neg(h.B), strict: true}
	neg := ineq{c: make([]*big.Rat, len(h.A)), d: new(big.Rat).Set(h.B), strict: true}
	for i, r := range h.A {
		neg.c[i] = new(big.Rat).Neg(r)
	}
	switch s {
	case 1:
		return []ineq{pos}
	case -1:
		return []ineq{neg}
	}
	pos.strict, neg.strict = false, false
	return []ineq{pos, neg}
}

// cells lists the sign vectors s with entries in signs for which the cell {x : sign(a_H·x - b_H) = s_H} is
// not empty. The search fixes one sign at a time and stops as soon as the system has no solution.
func cells(a arrangement.Arr, signs []int) [][]int {
	var out [][]int
	s := make([]int, len(a.H))
	var walk func(k int, sys []ineq)
	walk = func(k int, sys []ineq) {
		if k == len(a.H) {
			out = append(out, append([]int(nil), s...))
			return
		}
		for _, v := range signs {
			next := append(append([]ineq(nil), sys...), side(a.H[k], v)...)
			if feasible(next, a.N) {
				s[k] = v
				walk(k+1, next)
			}
		}
	}
	walk(0, nil)
	return out
}

// Regions returns the sign vectors of the regions of a, one entry +1 or -1 for each hyperplane, in the order
// of a.H and for the equations stored there.
func Regions(a arrangement.Arr) [][]int { return cells(a, []int{1, -1}) }

// Faces returns the sign vectors of the faces of a, with entries +1, 0 and -1.
func Faces(a arrangement.Arr) [][]int { return cells(a, []int{1, 0, -1}) }

// FaceDim is the dimension of the face with the sign vector s: n minus the rank of the hyperplanes with s_H = 0.
func FaceDim(a arrangement.Arr, s []int) int {
	var rows [][]*big.Rat
	for i, h := range a.H {
		if s[i] == 0 {
			rows = append(rows, h.A)
		}
	}
	return a.N - arrangement.Rank(rows)
}

// FVector returns f_0, ..., f_n, the numbers of faces of each dimension.
func FVector(a arrangement.Arr) []int {
	f := make([]int, a.N+1)
	for _, s := range Faces(a) {
		f[FaceDim(a, s)]++
	}
	return f
}

// RelBounded reports whether the region with the sign vector s is relatively bounded. It is not, exactly when
// some direction u has s_H a_H·u >= 0 for all H and s_K a_K·u > 0 for one K: then the ray x + t u stays in the
// region and a_K·x grows without bound.
func RelBounded(a arrangement.Arr, s []int) bool {
	var cone []ineq
	for i, h := range a.H {
		q := side(arrangement.Hyperplane{A: h.A, B: new(big.Rat)}, s[i])[0]
		q.strict = false
		cone = append(cone, q)
	}
	for i := range a.H {
		sys := append([]ineq(nil), cone...)
		sys[i].strict = true
		if feasible(sys, a.N) {
			return false
		}
	}
	return true
}

// Counts returns the number of regions and the number of relatively bounded regions.
func Counts(a arrangement.Arr) (r, b int) {
	for _, s := range Regions(a) {
		r++
		if RelBounded(a, s) {
			b++
		}
	}
	return r, b
}
