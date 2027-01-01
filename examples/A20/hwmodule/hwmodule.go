// Package hwmodule computes the irreducible highest weight module L(Λ) of a
// Kac-Moody algebra g(A) on a finite set of weights.
//
// The weight Λ is given by its values ⟨Λ, α_i^∨⟩, and a weight Λ - β with
// β = Σ β_i α_i in Q_+ is given by the vector β. The module is built one
// weight at a time, by increasing height of β. In L(Λ) a vector u of weight
// Λ - β with β ≠ 0 is zero exactly when e_i u = 0 for all i, so u is stored as
// the list of the coordinates of the vectors e_i u. The space L(Λ)_{Λ-β} is
// spanned by the vectors f_j b, b in L(Λ)_{Λ-β+α_j}, and the relation
// e_i f_j = f_j e_i + δ_ij α_i^∨ gives their images under the e_i. A basis is
// a maximal independent set of these candidates, taken in order.
//
// The contravariant form H, with H(v, v) = 1 and H(f_j u, w) = H(u, e_j w),
// is computed on the same basis. Its Gram matrices are rational.
//
// This file serves A20, Chapter 6, "Integrable highest weight modules".
package hwmodule

import (
	"errors"
	"math/big"
	"sort"
)

// Matrix is a dense matrix of rationals, stored by rows.
type Matrix [][]*big.Rat

func zeros(r, c int) Matrix {
	m := make(Matrix, r)
	for i := range m {
		m[i] = make([]*big.Rat, c)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

type space struct {
	dim  int
	e    []Matrix // e[i] has dim(β-α_i) rows and dim columns, nil when β_i = 0
	f    []Matrix // f[j] has dim rows and dim(β-α_j) columns, nil when β_j = 0
	gram Matrix
	word [][]int // word[p] is a word j_1 ... j_k with basis vector p = f_{j_1} ... f_{j_k} v
}

// Module is L(Λ) on the weights Λ - β with 0 ≤ β_i ≤ box[i].
type Module struct {
	a      [][]int64
	lambda []int64
	box    []int
	stride []int
	spaces []*space
}

// CheckGCM reports an error unless a is a generalized Cartan matrix.
func CheckGCM(a [][]int64) error {
	n := len(a)
	if n == 0 {
		return errors.New("hwmodule: empty matrix")
	}
	for i := range a {
		if len(a[i]) != n {
			return errors.New("hwmodule: matrix is not square")
		}
		if a[i][i] != 2 {
			return errors.New("hwmodule: a diagonal entry is not 2")
		}
		for j := range a[i] {
			if i != j && (a[i][j] > 0 || (a[i][j] == 0) != (a[j][i] == 0)) {
				return errors.New("hwmodule: off-diagonal entries break the rules")
			}
		}
	}
	return nil
}

// New builds L(Λ) for ⟨Λ, α_i^∨⟩ = lambda[i] on the weights Λ - β, β in the box.
func New(a [][]int64, lambda []int64, box []int) (*Module, error) {
	if err := CheckGCM(a); err != nil {
		return nil, err
	}
	n := len(a)
	if len(lambda) != n || len(box) != n {
		return nil, errors.New("hwmodule: lengths do not fit the matrix")
	}
	m := &Module{a: a, lambda: lambda, box: append([]int(nil), box...), stride: make([]int, n)}
	size := 1
	for k := n - 1; k >= 0; k-- {
		if box[k] < 0 {
			return nil, errors.New("hwmodule: negative box")
		}
		m.stride[k] = size
		size *= box[k] + 1
	}
	m.spaces = make([]*space, size)
	order := make([]int, size)
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(x, y int) bool { return m.height(order[x]) < m.height(order[y]) })
	for _, idx := range order {
		m.spaces[idx] = m.compute(m.beta(idx))
	}
	return m, nil
}

func (m *Module) beta(idx int) []int {
	b := make([]int, len(m.box))
	for k := range b {
		b[k] = idx / m.stride[k]
		idx %= m.stride[k]
	}
	return b
}

func (m *Module) height(idx int) int {
	h := 0
	for _, x := range m.beta(idx) {
		h += x
	}
	return h
}

func (m *Module) index(beta []int) (int, bool) {
	if len(beta) != len(m.box) {
		return 0, false
	}
	idx := 0
	for k, x := range beta {
		if x < 0 || x > m.box[k] {
			return 0, false
		}
		idx += x * m.stride[k]
	}
	return idx, true
}

func (m *Module) at(beta []int) *space {
	idx, ok := m.index(beta)
	if !ok {
		return nil
	}
	return m.spaces[idx]
}

func minus(beta []int, k int) []int {
	b := append([]int(nil), beta...)
	b[k]--
	return b
}

// Pair returns ⟨Λ - β, α_i^∨⟩.
func (m *Module) Pair(beta []int, i int) int64 {
	c := m.lambda[i]
	for k, x := range beta {
		c -= int64(x) * m.a[i][k]
	}
	return c
}

func (m *Module) compute(beta []int) *space {
	n := len(m.box)
	h := 0
	for _, x := range beta {
		h += x
	}
	if h == 0 {
		g := zeros(1, 1)
		g[0][0].SetInt64(1)
		return &space{dim: 1, e: make([]Matrix, n), f: make([]Matrix, n), gram: g, word: [][]int{{}}}
	}
	// The candidates f_j b_p, with their images under all e_i, concatenated.
	type cand struct{ j, p int }
	var cands []cand
	var images [][]*big.Rat
	seg := make([]int, n) // start of the block of e_i in an image
	length := 0
	for i := 0; i < n; i++ {
		seg[i] = length
		if beta[i] > 0 {
			length += m.at(minus(beta, i)).dim
		}
	}
	for j := 0; j < n; j++ {
		if beta[j] == 0 {
			continue
		}
		src := m.at(minus(beta, j))
		for p := 0; p < src.dim; p++ {
			img := make([]*big.Rat, length)
			for k := range img {
				img[k] = new(big.Rat)
			}
			for i := 0; i < n; i++ {
				if beta[i] == 0 {
					continue
				}
				bi := minus(beta, i)
				tgt := m.at(bi)
				if bij := minus(bi, j); bij[j] >= 0 && bij[i] >= 0 {
					// e_i b_p lies in L_{β-α_j-α_i}; apply f_j of the space β - α_i.
					u := src.e[i]
					fj := tgt.f[j]
					for r := 0; r < tgt.dim; r++ {
						s := new(big.Rat)
						for q := range u {
							s.Add(s, new(big.Rat).Mul(fj[r][q], u[q][p]))
						}
						img[seg[i]+r].Add(img[seg[i]+r], s)
					}
				}
				if i == j {
					c := m.Pair(beta, i) + m.a[i][j]
					img[seg[i]+p].Add(img[seg[i]+p], new(big.Rat).SetInt64(c))
				}
			}
			cands = append(cands, cand{j, p})
			images = append(images, img)
		}
	}
	// Elimination with the record of each reduced vector in the basis chosen so far.
	type row struct {
		vec   []*big.Rat
		combo []*big.Rat
		pivot int
	}
	var ech []row
	var basis []int
	coords := make([][]*big.Rat, len(cands))
	nc := len(cands)
	for c, img := range images {
		r := make([]*big.Rat, length)
		for k := range r {
			r[k] = new(big.Rat).Set(img[k])
		}
		x := make([]*big.Rat, nc)
		for k := range x {
			x[k] = new(big.Rat)
		}
		for _, e := range ech {
			if r[e.pivot].Sign() == 0 {
				continue
			}
			fac := new(big.Rat).Quo(r[e.pivot], e.vec[e.pivot])
			for k := range r {
				r[k].Sub(r[k], new(big.Rat).Mul(fac, e.vec[k]))
			}
			for k := range x {
				x[k].Add(x[k], new(big.Rat).Mul(fac, e.combo[k]))
			}
		}
		piv := -1
		for k := range r {
			if r[k].Sign() != 0 {
				piv = k
				break
			}
		}
		if piv < 0 {
			coords[c] = x
			continue
		}
		d := len(basis)
		basis = append(basis, c)
		combo := make([]*big.Rat, nc)
		for k := range combo {
			combo[k] = new(big.Rat).Neg(x[k])
		}
		combo[d].Add(combo[d], big.NewRat(1, 1))
		ech = append(ech, row{r, combo, piv})
		y := make([]*big.Rat, nc)
		for k := range y {
			y[k] = new(big.Rat)
		}
		y[d].SetInt64(1)
		coords[c] = y
	}
	d := len(basis)
	sp := &space{dim: d, e: make([]Matrix, n), f: make([]Matrix, n)}
	for j := 0; j < n; j++ {
		if beta[j] > 0 {
			sp.f[j] = zeros(d, m.at(minus(beta, j)).dim)
		}
	}
	for c, cd := range cands {
		for r := 0; r < d; r++ {
			sp.f[cd.j][r][cd.p].Set(coords[c][r])
		}
	}
	for i := 0; i < n; i++ {
		if beta[i] == 0 {
			continue
		}
		t := m.at(minus(beta, i)).dim
		sp.e[i] = zeros(t, d)
		for q, c := range basis {
			for r := 0; r < t; r++ {
				sp.e[i][r][q].Set(images[c][seg[i]+r])
			}
		}
	}
	// H(f_j b_p, u_q) = H(b_p, e_j u_q).
	sp.gram = zeros(d, d)
	sp.word = make([][]int, d)
	for a, c := range basis {
		j, p := cands[c].j, cands[c].p
		src := m.at(minus(beta, j))
		sp.word[a] = append([]int{j}, src.word[p]...)
		for q := 0; q < d; q++ {
			s := new(big.Rat)
			for r := 0; r < src.dim; r++ {
				s.Add(s, new(big.Rat).Mul(src.gram[p][r], sp.e[j][r][q]))
			}
			sp.gram[a][q] = s
		}
	}
	return sp
}

// Dim returns dim L(Λ)_{Λ-β}, or -1 when β is outside the box.
func (m *Module) Dim(beta ...int) int {
	sp := m.at(beta)
	if sp == nil {
		return -1
	}
	return sp.dim
}

// Box returns a copy of the box.
func (m *Module) Box() []int { return append([]int(nil), m.box...) }

// Weights returns the β in the box with L(Λ)_{Λ-β} ≠ 0, by increasing height.
func (m *Module) Weights() [][]int {
	var out [][]int
	for idx, sp := range m.spaces {
		if sp.dim > 0 {
			out = append(out, m.beta(idx))
		}
	}
	sort.SliceStable(out, func(x, y int) bool {
		hx, hy := 0, 0
		for k := range out[x] {
			hx += out[x][k]
			hy += out[y][k]
		}
		return hx < hy
	})
	return out
}

// Gram returns the Gram matrix of the contravariant form on the basis of L(Λ)_{Λ-β}.
func (m *Module) Gram(beta []int) Matrix {
	sp := m.at(beta)
	if sp == nil {
		return nil
	}
	g := zeros(sp.dim, sp.dim)
	for i := range g {
		for j := range g[i] {
			g[i][j].Set(sp.gram[i][j])
		}
	}
	return g
}

// Words returns the words j_1 ... j_k of the basis vectors f_{j_1} ... f_{j_k} v of L(Λ)_{Λ-β}.
func (m *Module) Words(beta []int) [][]int {
	sp := m.at(beta)
	if sp == nil {
		return nil
	}
	out := make([][]int, len(sp.word))
	for i, w := range sp.word {
		out[i] = append([]int(nil), w...)
	}
	return out
}

// Pivots returns the pivots of the symmetric elimination of g, with no row
// exchange. All are positive exactly when g is positive definite; if a pivot
// is 0 or negative, the list stops there.
func Pivots(g Matrix) []*big.Rat {
	n := len(g)
	w := zeros(n, n)
	for i := range g {
		for j := range g[i] {
			w[i][j].Set(g[i][j])
		}
	}
	var out []*big.Rat
	for k := 0; k < n; k++ {
		p := new(big.Rat).Set(w[k][k])
		out = append(out, p)
		if p.Sign() <= 0 {
			return out
		}
		for i := k + 1; i < n; i++ {
			fac := new(big.Rat).Quo(w[i][k], p)
			for j := k; j < n; j++ {
				w[i][j].Sub(w[i][j], new(big.Rat).Mul(fac, w[k][j]))
			}
		}
	}
	return out
}

// PositiveDefinite reports whether the symmetric matrix g is positive definite.
func PositiveDefinite(g Matrix) bool {
	for i := range g {
		for j := range g {
			if g[i][j].Cmp(g[j][i]) != 0 {
				return false
			}
		}
	}
	for _, p := range Pivots(g) {
		if p.Sign() <= 0 {
			return false
		}
	}
	return true
}

// Det returns the determinant of a square matrix.
func Det(g Matrix) *big.Rat {
	n := len(g)
	w := zeros(n, n)
	for i := range g {
		for j := range g[i] {
			w[i][j].Set(g[i][j])
		}
	}
	det := big.NewRat(1, 1)
	for k := 0; k < n; k++ {
		p := -1
		for i := k; i < n; i++ {
			if w[i][k].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			return new(big.Rat)
		}
		if p != k {
			w[p], w[k] = w[k], w[p]
			det.Neg(det)
		}
		det.Mul(det, w[k][k])
		for i := k + 1; i < n; i++ {
			fac := new(big.Rat).Quo(w[i][k], w[k][k])
			for j := k; j < n; j++ {
				w[i][j].Sub(w[i][j], new(big.Rat).Mul(fac, w[k][j]))
			}
		}
	}
	return det
}

// Summand is a summand L(Λ + Λ' - γ) of a tensor product, with its multiplicity.
type Summand struct {
	Gamma []int
	Mult  int
}

// Decompose finds the summands L(Λ + Λ' - γ) of L(Λ) ⊗ L(Λ') with γ in the box.
// It subtracts characters from the top down; the highest weight of each
// summand must be dominant, and no coefficient may become negative.
func Decompose(a [][]int64, l1, l2 []int64, box []int) ([]Summand, error) {
	m1, err := New(a, l1, box)
	if err != nil {
		return nil, err
	}
	m2, err := New(a, l2, box)
	if err != nil {
		return nil, err
	}
	n := len(a)
	rem := make([]int, len(m1.spaces))
	for i1, s1 := range m1.spaces {
		if s1.dim == 0 {
			continue
		}
		b1 := m1.beta(i1)
		for i2, s2 := range m2.spaces {
			if s2.dim == 0 {
				continue
			}
			b2 := m2.beta(i2)
			sum := make([]int, n)
			for k := range sum {
				sum[k] = b1[k] + b2[k]
			}
			if idx, ok := m1.index(sum); ok {
				rem[idx] += s1.dim * s2.dim
			}
		}
	}
	lam := make([]int64, n)
	for k := range lam {
		lam[k] = l1[k] + l2[k]
	}
	order := make([]int, len(rem))
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(x, y int) bool { return m1.height(order[x]) < m1.height(order[y]) })
	var out []Summand
	for _, idx := range order {
		c := rem[idx]
		if c < 0 {
			return nil, errors.New("hwmodule: negative coefficient")
		}
		if c == 0 {
			continue
		}
		g := m1.beta(idx)
		mu := make([]int64, n)
		sub := make([]int, n)
		for i := 0; i < n; i++ {
			mu[i] = lam[i]
			for k := 0; k < n; k++ {
				mu[i] -= m1.a[i][k] * int64(g[k])
			}
			if mu[i] < 0 {
				return nil, errors.New("hwmodule: a summand is not dominant")
			}
			sub[i] = box[i] - g[i]
		}
		lm, err := New(a, mu, sub)
		if err != nil {
			return nil, err
		}
		for j, sp := range lm.spaces {
			b := lm.beta(j)
			for k := range b {
				b[k] += g[k]
			}
			t, _ := m1.index(b)
			rem[t] -= c * sp.dim
		}
		out = append(out, Summand{Gamma: g, Mult: c})
	}
	return out, nil
}
