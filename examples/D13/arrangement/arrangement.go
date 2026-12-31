// Package arrangement has the programs of D13 Chapter 12. An arrangement is a finite set of different affine
// hyperplanes a·x = b in Q^n, with exact rational arithmetic. The package builds the intersection poset L(A),
// ordered by reverse inclusion, and computes the characteristic polynomial χ(A, t) in three ways: by the Möbius
// function of L(A), by the recursion of deletion and restriction, and by counting the points of F_p^n off the
// hyperplanes. It also has Whitney's sum over the central subsets, the cone, the essential arrangement for a
// chosen complement, and the arrangements of the chapter: graphs, braid, Shi, Catalan and their relatives.
package arrangement

import (
	"fmt"
	"math/big"
	"slices"
	"strings"
)

// Hyperplane is the set of the x in Q^n with A·x = B. The vector A is not zero.
type Hyperplane struct {
	A []*big.Rat
	B *big.Rat
}

// Arr is an arrangement of different hyperplanes in Q^N.
type Arr struct {
	N int
	H []Hyperplane
}

func rat(v int64) *big.Rat { return new(big.Rat).SetInt64(v) }

// NewHyperplane makes the hyperplane a·x = b from integers. It returns an error if a is zero.
func NewHyperplane(a []int64, b int64) (Hyperplane, error) {
	h := Hyperplane{A: make([]*big.Rat, len(a)), B: rat(b)}
	zero := true
	for i, v := range a {
		h.A[i] = rat(v)
		if v != 0 {
			zero = false
		}
	}
	if zero {
		return h, fmt.Errorf("the normal vector is zero")
	}
	return h, nil
}

// normal returns the same hyperplane with the first nonzero coefficient equal to 1.
func (h Hyperplane) normal() Hyperplane {
	k := slices.IndexFunc(h.A, func(r *big.Rat) bool { return r.Sign() != 0 })
	inv := new(big.Rat).Inv(h.A[k])
	g := Hyperplane{A: make([]*big.Rat, len(h.A)), B: new(big.Rat).Mul(h.B, inv)}
	for i, r := range h.A {
		g.A[i] = new(big.Rat).Mul(r, inv)
	}
	return g
}

// Key is a string that is the same for two equations exactly when they define the same hyperplane.
func (h Hyperplane) Key() string {
	g := h.normal()
	var sb strings.Builder
	for _, r := range g.A {
		sb.WriteString(r.RatString())
		sb.WriteByte(',')
	}
	sb.WriteString("=")
	sb.WriteString(g.B.RatString())
	return sb.String()
}

// New makes an arrangement in Q^n. Equations that define the same hyperplane give one hyperplane, since an
// arrangement is a set.
func New(n int, hs []Hyperplane) Arr {
	a := Arr{N: n}
	seen := map[string]bool{}
	for _, h := range hs {
		if len(h.A) != n {
			panic("wrong length of a normal vector")
		}
		k := h.Key()
		if !seen[k] {
			seen[k] = true
			a.H = append(a.H, h)
		}
	}
	return a
}

// Key is a string that is the same for two arrangements with the same set of hyperplanes.
func (a Arr) Key() string {
	ks := make([]string, len(a.H))
	for i, h := range a.H {
		ks[i] = h.Key()
	}
	slices.Sort(ks)
	return fmt.Sprintf("%d|%s", a.N, strings.Join(ks, ";"))
}

// rref brings the rows to reduced echelon form and returns the nonzero rows and the pivot columns.
func rref(rows [][]*big.Rat) ([][]*big.Rat, []int) {
	m := make([][]*big.Rat, len(rows))
	for i, r := range rows {
		m[i] = make([]*big.Rat, len(r))
		for j, v := range r {
			m[i][j] = new(big.Rat).Set(v)
		}
	}
	if len(m) == 0 {
		return m, nil
	}
	cols := len(m[0])
	var piv []int
	r := 0
	for c := 0; c < cols && r < len(m); c++ {
		p := -1
		for i := r; i < len(m); i++ {
			if m[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		m[r], m[p] = m[p], m[r]
		inv := new(big.Rat).Inv(m[r][c])
		for j := range cols {
			m[r][j].Mul(m[r][j], inv)
		}
		for i := range m {
			if i != r && m[i][c].Sign() != 0 {
				f := new(big.Rat).Set(m[i][c])
				for j := range cols {
					m[i][j].Sub(m[i][j], new(big.Rat).Mul(f, m[r][j]))
				}
			}
		}
		piv = append(piv, c)
		r++
	}
	return m[:r], piv
}

// Rank is the rank of the rows over Q.
func Rank(rows [][]*big.Rat) int {
	_, piv := rref(rows)
	return len(piv)
}

// row is the row (a | b) of the hyperplane.
func (h Hyperplane) row() []*big.Rat {
	return append(slices.Clone(h.A), h.B)
}

// Rank of the arrangement: the dimension of the span of the normal vectors.
func (a Arr) Rank() int {
	rows := make([][]*big.Rat, len(a.H))
	for i, h := range a.H {
		rows[i] = h.A
	}
	return Rank(rows)
}

// Meet returns whether the hyperplanes with the indices in s have a common point, and the dimension of their
// intersection. The empty set gives Q^n.
func (a Arr) Meet(s []int) (bool, int) {
	rows := make([][]*big.Rat, len(s))
	for i, k := range s {
		rows[i] = a.H[k].row()
	}
	_, piv := rref(rows)
	if len(piv) > 0 && piv[len(piv)-1] == a.N {
		return false, -1
	}
	return true, a.N - len(piv)
}

// Central reports whether all hyperplanes have a common point. The empty arrangement is central.
func (a Arr) Central() bool {
	s := make([]int, len(a.H))
	for i := range s {
		s[i] = i
	}
	ok, _ := a.Meet(s)
	return ok
}
