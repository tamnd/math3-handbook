// Package kacmoody computes the Kac-Moody algebra g(A) of a generalized Cartan matrix A in low degrees. It builds
// the negative part n_- of g(A) degree by degree: the space of degree -beta is spanned by the brackets [f_i, y]
// with y in the degree -beta + alpha_i, and a combination of them is zero exactly when every e_j kills it. All
// arithmetic is exact, with rational numbers.
package kacmoody

import (
	"fmt"
	"math/big"
	"slices"
)

// This file serves A20, Chapter 2, "Kac-Moody algebras by generators and relations".

// Vec is a vector of rational numbers: the coordinates of an element in the basis of one degree.
type Vec []*big.Rat

func zeroVec(n int) Vec {
	v := make(Vec, n)
	for i := range v {
		v[i] = new(big.Rat)
	}
	return v
}

func (v Vec) isZero() bool {
	for _, x := range v {
		if x.Sign() != 0 {
			return false
		}
	}
	return true
}

// addScaled sets v = v + c w.
func (v Vec) addScaled(c *big.Rat, w Vec) {
	if c.Sign() == 0 {
		return
	}
	t := new(big.Rat)
	for i := range v {
		if w[i].Sign() != 0 {
			v[i].Add(v[i], t.Mul(c, w[i]))
		}
	}
}

// origin records how a basis element was made: as [f_i, b] with b the basis element number b of the degree
// beta - alpha_i, or as f_i itself when b = -1.
type origin struct{ i, b int }

// space is the part of n_- of degree -deg.
type space struct {
	deg []int
	dim int
	org []origin
	// e[b][j] holds the coordinates of [e_j, b] in the degree -deg + alpha_j, or nil when deg_j = 0. In height 1
	// the bracket [e_j, f_i] = delta_ij h_i lies in the Cartan subalgebra, and e[b][j] holds its coordinates in
	// the basis h_1, ..., h_n.
	e [][]Vec
	// f[i][c] holds the coordinates of [f_i, c] in this degree, for c a basis element of the degree deg - alpha_i.
	f map[int][]Vec
}

// Algebra is g(A) in the degrees of height at most MaxHeight. By the Chevalley involution the positive part has
// the same dimensions as the negative part, so the program builds only n_-.
type Algebra struct {
	A         [][]int
	N         int
	MaxHeight int
	spaces    map[string]*space
}

func key(deg []int) string { return fmt.Sprint(deg) }

func height(deg []int) int {
	s := 0
	for _, x := range deg {
		s += x
	}
	return s
}

func shift(deg []int, i, by int) []int {
	d := append([]int(nil), deg...)
	d[i] += by
	return d
}

// compositions lists the vectors of n nonnegative integers with sum h.
func compositions(n, h int) [][]int {
	if n == 1 {
		return [][]int{{h}}
	}
	var out [][]int
	for x := h; x >= 0; x-- {
		for _, rest := range compositions(n-1, h-x) {
			out = append(out, append([]int{x}, rest...))
		}
	}
	return out
}

// New builds g(A) up to the height maxHeight. The matrix must be a generalized Cartan matrix; the program uses
// only the relations [e_i, f_j] = delta_ij h_i and [h_i, f_j] = -a_ij f_j.
func New(a [][]int, maxHeight int) *Algebra { return NewBox(a, maxHeight, maxHeight) }

// NewBox does the same, but only for the degrees whose entries are all at most box. The degrees that build reads
// lie below the degree that it computes, so they are in the box too.
func NewBox(a [][]int, maxHeight, box int) *Algebra {
	n := len(a)
	alg := &Algebra{A: a, N: n, MaxHeight: maxHeight, spaces: map[string]*space{}}
	for i := 0; i < n; i++ { // height 1: the space of f_i
		d := make([]int, n)
		d[i] = 1
		s := &space{deg: d, dim: 1, org: []origin{{i, -1}}, f: map[int][]Vec{}}
		ej := make([]Vec, n)
		h := zeroVec(n)
		h[i].SetInt64(1)
		ej[i] = h
		s.e = [][]Vec{ej}
		alg.spaces[key(d)] = s
	}
	for h := 2; h <= maxHeight; h++ {
		for _, d := range compositions(n, h) {
			if slices.Max(d) <= box {
				alg.spaces[key(d)] = alg.build(d)
			}
		}
	}
	return alg
}

func (alg *Algebra) space(deg []int) *space {
	for _, x := range deg {
		if x < 0 {
			return nil
		}
	}
	if height(deg) == 0 {
		return nil
	}
	return alg.spaces[key(deg)]
}

// pairing returns <gamma, alpha_i^vee> = sum_k a_ik gamma_k, so that [h_i, y] = -pairing y for y of degree -gamma.
func (alg *Algebra) pairing(gamma []int, i int) int64 {
	var s int64
	for k, g := range gamma {
		s += int64(alg.A[i][k] * g)
	}
	return s
}

// applyF returns the coordinates of [f_i, y] for y of degree -gamma.
func (alg *Algebra) applyF(i int, gamma []int, y Vec) Vec {
	t := alg.space(shift(gamma, i, 1))
	out := zeroVec(t.dim)
	for c, yc := range y {
		out.addScaled(yc, t.f[i][c])
	}
	return out
}

// eImage computes the coordinates of [e_j, [f_i, c]] for c the basis element number c of the degree -gamma, by
// [e_j, [f_i, c]] = delta_ij [h_i, c] + [f_i, [e_j, c]], for each j with (gamma + alpha_i)_j > 0.
func (alg *Algebra) eImage(i int, gamma []int, c int) []Vec {
	beta := shift(gamma, i, 1)
	src := alg.space(gamma)
	out := make([]Vec, alg.N)
	for j := 0; j < alg.N; j++ {
		if beta[j] == 0 {
			continue
		}
		low := shift(beta, j, -1)
		v := zeroVec(alg.space(low).dim)
		if j == i { // delta_ij [h_i, c] = -<gamma, alpha_i^vee> c, in the degree -gamma = -beta + alpha_i
			v[c].SetInt64(-alg.pairing(gamma, i))
		}
		if gamma[j] > 0 {
			z := src.e[c][j]
			if height(gamma) == 1 { // [e_j, f_m] = delta_jm h_m and [f_i, h_m] = a_mi f_i
				m := alg.index(gamma)
				if z[m].Sign() != 0 { // then low = alpha_i, a space of dimension 1
					v[0].Add(v[0], new(big.Rat).Mul(z[m], big.NewRat(int64(alg.A[m][i]), 1)))
				}
			} else {
				v.addScaled(big.NewRat(1, 1), alg.applyF(i, shift(gamma, j, -1), z))
			}
		}
		out[j] = v
	}
	return out
}

func (alg *Algebra) index(simple []int) int {
	for i, x := range simple {
		if x == 1 {
			return i
		}
	}
	panic("not a simple root")
}

// flatten joins the images [e_j, x] into one new vector.
func flatten(parts []Vec) Vec {
	var v Vec
	for _, p := range parts {
		for _, x := range p {
			v = append(v, new(big.Rat).Set(x))
		}
	}
	return v
}

// build makes the space of degree -beta from the spaces of smaller height.
func (alg *Algebra) build(beta []int) *space {
	s := &space{deg: beta, f: map[int][]Vec{}}
	type row struct {
		v     Vec // reduced vector, with pivot entry 1
		piv   int
		combo Vec // the reduced vector as a combination of the basis elements chosen so far
	}
	var rows []row
	var candOrg []origin
	var coords []Vec // coordinates of each candidate in the basis
	for i := 0; i < alg.N; i++ {
		if beta[i] == 0 {
			continue
		}
		gamma := shift(beta, i, -1)
		src := alg.space(gamma)
		for c := 0; c < src.dim; c++ {
			img := alg.eImage(i, gamma, c)
			candOrg = append(candOrg, origin{i, c})
			v := flatten(img)
			combo := zeroVec(s.dim)
			for _, r := range rows {
				if x := v[r.piv]; x.Sign() != 0 {
					m := new(big.Rat).Neg(x)
					v.addScaled(m, r.v)
					for len(r.combo) < len(combo) {
						r.combo = append(r.combo, new(big.Rat))
					}
					combo.addScaled(m, r.combo)
				}
			}
			if v.isZero() { // the candidate is the combination -combo of the basis
				for k := range combo {
					combo[k].Neg(combo[k])
				}
				coords = append(coords, combo)
				continue
			}
			s.dim++ // a new basis element: the candidate itself
			s.org = append(s.org, origin{i, c})
			s.e = append(s.e, img)
			combo = append(combo, big.NewRat(1, 1))
			piv := 0
			for v[piv].Sign() == 0 {
				piv++
			}
			inv := new(big.Rat).Inv(v[piv])
			for k := range v {
				v[k].Mul(v[k], inv)
			}
			for k := range combo {
				combo[k].Mul(combo[k], inv)
			}
			rows = append(rows, row{v, piv, combo})
			e := zeroVec(s.dim)
			e[s.dim-1].SetInt64(1)
			coords = append(coords, e)
		}
	}
	for k, o := range candOrg {
		x := coords[k]
		for len(x) < s.dim {
			x = append(x, new(big.Rat))
		}
		s.f[o.i] = append(s.f[o.i], x)
	}
	return s
}

// Dim returns the dimension of g(A) in the degree deg (or -deg), that is, the multiplicity of the root
// sum_i deg_i alpha_i, or 0 when it is not a root. The degree 0 is not handled: it is the Cartan subalgebra.
func (alg *Algebra) Dim(deg ...int) int {
	if len(deg) != alg.N || height(deg) == 0 || height(deg) > alg.MaxHeight {
		panic("degree outside the computed range")
	}
	if s := alg.space(deg); s != nil {
		return s.dim
	}
	return 0
}

// Elem is an element of n_- of one degree -Deg, given by its coordinates.
type Elem struct {
	Deg []int
	C   Vec
}

// Basis returns the basis element number b of the degree -deg.
func (alg *Algebra) Basis(deg []int, b int) Elem {
	s := alg.space(deg)
	c := zeroVec(s.dim)
	c[b].SetInt64(1)
	return Elem{append([]int(nil), deg...), c}
}

// Bracket returns [x, y] for x and y in n_-. It writes each basis element of x as [f_i, b], as it was made, and
// uses [[f_i, b], y] = [f_i, [b, y]] - [b, [f_i, y]].
func (alg *Algebra) Bracket(x, y Elem) Elem {
	deg := make([]int, alg.N)
	for i := range deg {
		deg[i] = x.Deg[i] + y.Deg[i]
	}
	if height(deg) > alg.MaxHeight {
		panic("bracket outside the computed range")
	}
	out := zeroVec(alg.space(deg).dim)
	for b, xb := range x.C {
		if xb.Sign() != 0 {
			out.addScaled(xb, alg.bracketBasis(x.Deg, b, y.Deg, y.C))
		}
	}
	return Elem{deg, out}
}

func (alg *Algebra) bracketBasis(beta []int, b int, gamma []int, y Vec) Vec {
	o := alg.space(beta).org[b]
	if o.b < 0 {
		return alg.applyF(o.i, gamma, y)
	}
	low := shift(beta, o.i, -1)
	inner := alg.bracketBasis(low, o.b, gamma, y)
	sum := make([]int, alg.N)
	for k := range sum {
		sum[k] = low[k] + gamma[k]
	}
	t1 := alg.applyF(o.i, sum, inner)
	t2 := alg.bracketBasis(low, o.b, shift(gamma, o.i, 1), alg.applyF(o.i, gamma, y))
	t1.addScaled(big.NewRat(-1, 1), t2)
	return t1
}

// ERank returns the rank of the map x -> ([e_1, x], ..., [e_n, x]) on the degree -deg. By the vacuum lemma of
// Section 2.4 it equals the dimension.
func (alg *Algebra) ERank(deg []int) int {
	s := alg.space(deg)
	var m []Vec
	for b := 0; b < s.dim; b++ {
		m = append(m, flatten(s.e[b]))
	}
	return rank(m)
}

func rank(m []Vec) int {
	var rows []Vec
	var pivs []int
	for _, v0 := range m {
		v := make(Vec, len(v0))
		for k := range v0 {
			v[k] = new(big.Rat).Set(v0[k])
		}
		for r, p := range pivs {
			if v[p].Sign() != 0 {
				v.addScaled(new(big.Rat).Neg(v[p]), rows[r])
			}
		}
		if v.isZero() {
			continue
		}
		p := 0
		for v[p].Sign() == 0 {
			p++
		}
		inv := new(big.Rat).Inv(v[p])
		for k := range v {
			v[k].Mul(v[k], inv)
		}
		rows, pivs = append(rows, v), append(pivs, p)
	}
	return len(rows)
}

// FreeDim returns the dimension of the free Lie algebra on n letters in the multidegree deg, by Witt's formula
// (1/N) sum_{d | gcd} mu(d) (N/d)! / prod_k (deg_k/d)!, where N is the total degree.
func FreeDim(deg []int) int64 {
	tot, g := 0, 0
	for _, x := range deg {
		tot += x
		g = gcd(g, x)
	}
	sum := new(big.Int)
	for d := 1; d <= g; d++ {
		if g%d != 0 {
			continue
		}
		mu := mobius(d)
		if mu == 0 {
			continue
		}
		t := factorial(tot / d)
		for _, x := range deg {
			t.Div(t, factorial(x/d))
		}
		t.Mul(t, big.NewInt(int64(mu)))
		sum.Add(sum, t)
	}
	return sum.Div(sum, big.NewInt(int64(tot))).Int64()
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func mobius(d int) int {
	mu := 1
	for p := 2; p*p <= d; p++ {
		if d%p == 0 {
			d /= p
			if d%p == 0 {
				return 0
			}
			mu = -mu
		}
	}
	if d > 1 {
		mu = -mu
	}
	return mu
}

func factorial(n int) *big.Int { return new(big.Int).MulRange(1, int64(n)) }
