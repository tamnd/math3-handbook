// Package invform computes the standard invariant form of the Kac-Moody algebra g(A) of a symmetrizable generalized
// Cartan matrix A = diag(eps) B in low degrees. It builds n_- degree by degree as the package kacmoody does, then it
// gets the form on g_beta x g_{-beta} from the rule (omega(c) | [f_i, b]) = (omega([e_i, c]) | b), where omega is the
// Chevalley involution. It also computes brackets between n_+, h and n_-, so that a test can check the invariance
// ([x, y] | z) = (x | [y, z]) on all triples of small height. All arithmetic is exact, with rational numbers.
//
// This file serves A20, Chapter 3, "The invariant bilinear form".
package invform

import (
	"fmt"
	"math/big"
)

// Vec is a vector of rational numbers.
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
	t := new(big.Rat)
	for k := range w {
		v[k].Add(v[k], t.Mul(c, w[k]))
	}
}

func rat(a int64) *big.Rat { return big.NewRat(a, 1) }

// origin records how a basis element was made: as [f_i, b] with b the basis element number b of the degree
// beta - alpha_i, or as f_i itself when b = -1.
type origin struct{ i, b int }

// space is the part of n_- of degree -deg.
type space struct {
	deg  []int
	org  []origin
	e    [][]Vec        // e[b][j]: coordinates of [e_j, b] in the degree -(deg - alpha_j); unused for height 1
	f    map[origin]Vec // f[{i, c}]: coordinates of [f_i, c] for c in the degree -(deg - alpha_i)
	gram [][]*big.Rat   // gram[p][q] = -(omega(b_p) | b_q), computed when needed
}

// Algebra is g(A) in the degrees of height at most MaxHeight, with the realization of h of Section 3.2: the basis
// alpha_1^vee, ..., alpha_n^vee, d_1, ..., d_m of h, with m = n - rank A, and <alpha_j, d_k> = Ext[j][k].
type Algebra struct {
	N, M      int
	A         [][]int
	Eps       []*big.Rat
	Ext       [][]*big.Rat
	MaxHeight int
	spaces    map[string]*space
	g, ginv   [][]*big.Rat // the form on h in the basis above, and its inverse
}

func key(deg []int) string { return fmt.Sprint(deg) }

func height(deg []int) int {
	h := 0
	for _, k := range deg {
		h += k
	}
	return h
}

func shift(deg []int, i, by int) []int {
	out := append([]int(nil), deg...)
	out[i] += by
	return out
}

func compositions(n, h int) [][]int {
	if n == 1 {
		return [][]int{{h}}
	}
	var out [][]int
	for k := 0; k <= h; k++ {
		for _, rest := range compositions(n-1, h-k) {
			out = append(out, append([]int{k}, rest...))
		}
	}
	return out
}

// New builds g(A) up to the height maxHeight. The numbers eps must be positive with eps_j a_ij = eps_i a_ji, which
// says that A = diag(eps) B with B symmetric.
func New(a [][]int, eps []*big.Rat, maxHeight int) (*Algebra, error) {
	n := len(a)
	for i := 0; i < n; i++ {
		if eps[i].Sign() <= 0 {
			return nil, fmt.Errorf("eps_%d is not positive", i)
		}
		for j := 0; j < n; j++ {
			l := new(big.Rat).Mul(eps[j], rat(int64(a[i][j])))
			r := new(big.Rat).Mul(eps[i], rat(int64(a[j][i])))
			if l.Cmp(r) != 0 {
				return nil, fmt.Errorf("eps_%d a_%d%d != eps_%d a_%d%d", j, i, j, i, j, i)
			}
		}
	}
	alg := &Algebra{N: n, A: a, Eps: eps, MaxHeight: maxHeight, spaces: map[string]*space{}}
	alg.realize()
	for i := 0; i < n; i++ {
		deg := make([]int, n)
		deg[i] = 1
		alg.spaces[key(deg)] = &space{deg: deg, org: []origin{{i, -1}}, f: map[origin]Vec{}}
	}
	for h := 2; h <= maxHeight; h++ {
		for _, beta := range compositions(n, h) {
			alg.build(beta)
		}
	}
	return alg, nil
}

// realize chooses d_1, ..., d_m: it adds unit vectors to the values <alpha_j, alpha_i^vee> = a_ij until the roots
// alpha_1, ..., alpha_n are independent on h. Then it builds the form on h:
// (alpha_i^vee | h) = eps_i <alpha_i, h> and (d_k | d_l) = 0.
func (alg *Algebra) realize() {
	n := alg.N
	cols := []Vec{} // column c: the values <alpha_j, c-th basis vector of h>, j = 1..n
	for i := 0; i < n; i++ {
		v := zeroVec(n)
		for j := 0; j < n; j++ {
			v[j].SetInt64(int64(alg.A[i][j]))
		}
		cols = append(cols, v)
	}
	r := rank(cols)
	alg.Ext = make([][]*big.Rat, n)
	for t := 0; t < n && r < n; t++ {
		u := zeroVec(n)
		u[t].SetInt64(1)
		if rank(append(append([]Vec(nil), cols...), u)) > r {
			cols = append(cols, u)
			r++
		}
	}
	alg.M = len(cols) - n
	for j := 0; j < n; j++ {
		alg.Ext[j] = make([]*big.Rat, alg.M)
		for k := 0; k < alg.M; k++ {
			alg.Ext[j][k] = new(big.Rat).Set(cols[n+k][j])
		}
	}
	dim := n + alg.M
	alg.g = make([][]*big.Rat, dim)
	for p := range alg.g {
		alg.g[p] = zeroVec(dim)
	}
	for i := 0; i < n; i++ {
		for c := 0; c < dim; c++ {
			x := new(big.Rat).Mul(alg.Eps[i], cols[c][i])
			alg.g[i][c].Set(x)
			alg.g[c][i].Set(x)
		}
	}
	alg.ginv = inverse(alg.g)
}

func (alg *Algebra) space(deg []int) *space {
	if height(deg) < 1 || height(deg) > alg.MaxHeight {
		return nil
	}
	for _, k := range deg {
		if k < 0 {
			return nil
		}
	}
	return alg.spaces[key(deg)]
}

func (alg *Algebra) dim(deg []int) int {
	if s := alg.space(deg); s != nil {
		return len(s.org)
	}
	return 0
}

// pairing returns <gamma, alpha_i^vee> = sum_k a_ik gamma_k.
func (alg *Algebra) pairing(gamma []int, i int) int64 {
	var s int64
	for k, g := range gamma {
		s += int64(alg.A[i][k] * g)
	}
	return s
}

// applyF returns the coordinates of [f_i, y] for y of degree -gamma.
func (alg *Algebra) applyF(i int, gamma []int, y Vec) Vec {
	t := shift(gamma, i, 1)
	s := alg.space(t)
	if s == nil {
		panic(fmt.Sprintf("invform: degree %v is above the height %d", t, alg.MaxHeight))
	}
	out := zeroVec(len(s.org))
	for r, c := range y {
		if c.Sign() != 0 {
			out.addScaled(c, s.f[origin{i, r}])
		}
	}
	return out
}

// build makes the space of degree -beta: the candidates [f_i, c], their images [e_j, [f_i, c]] by
// [e_j, [f_i, c]] = delta_ij [alpha_i^vee, c] + [f_i, [e_j, c]], and a basis among them by exact elimination.
func (alg *Algebra) build(beta []int) {
	n := alg.N
	var js []int
	for j := 0; j < n; j++ {
		if beta[j] > 0 {
			js = append(js, j)
		}
	}
	type row struct {
		piv int
		v   Vec
		rc  map[int]*big.Rat
	}
	var rows []row
	var chosen [][]Vec
	coords := map[origin]Vec{}
	var orgs []origin
	coefs := map[origin]map[int]*big.Rat{}
	for i := 0; i < n; i++ {
		if beta[i] == 0 {
			continue
		}
		gamma := shift(beta, i, -1)
		for c := 0; c < alg.dim(gamma); c++ {
			parts := make([]Vec, len(js))
			for t, j := range js {
				v := zeroVec(alg.dim(shift(beta, j, -1)))
				if j == i {
					v[c].Sub(v[c], rat(alg.pairing(gamma, i)))
				}
				if height(gamma) == 1 {
					if gamma[j] == 1 { // [f_i, alpha_j^vee] = a_ji f_i
						v[0].Add(v[0], rat(int64(alg.A[j][i])))
					}
				} else if gamma[j] > 0 && alg.dim(shift(gamma, j, -1)) > 0 {
					v.addScaled(rat(1), alg.applyF(i, shift(gamma, j, -1), alg.space(gamma).e[c][j]))
				}
				parts[t] = v
			}
			var flat Vec // a copy: the elimination below must not change parts
			for _, p := range parts {
				for _, x := range p {
					flat = append(flat, new(big.Rat).Set(x))
				}
			}
			coef := map[int]*big.Rat{}
			for _, r := range rows {
				if flat[r.piv].Sign() != 0 {
					m := new(big.Rat).Quo(flat[r.piv], r.v[r.piv])
					flat.addScaled(new(big.Rat).Neg(m), r.v)
					for t, y := range r.rc {
						if coef[t] == nil {
							coef[t] = new(big.Rat)
						}
						coef[t].Add(coef[t], new(big.Rat).Mul(m, y))
					}
				}
			}
			if !flat.isZero() {
				m := len(chosen)
				full := make([]Vec, n)
				for t, j := range js {
					full[j] = parts[t]
				}
				chosen = append(chosen, full)
				orgs = append(orgs, origin{i, c})
				rc := map[int]*big.Rat{m: rat(1)}
				for t, y := range coef {
					rc[t] = new(big.Rat).Neg(y)
				}
				piv := 0
				for flat[piv].Sign() == 0 {
					piv++
				}
				rows = append(rows, row{piv, flat, rc})
				coef = map[int]*big.Rat{m: rat(1)}
			}
			coefs[origin{i, c}] = coef
		}
	}
	for o, coef := range coefs {
		v := zeroVec(len(chosen))
		for t, y := range coef {
			v[t].Set(y)
		}
		coords[o] = v
	}
	alg.spaces[key(beta)] = &space{deg: beta, org: orgs, e: chosen, f: coords}
}

// Dim returns the dimension of g(A) in the degree deg, that is, the multiplicity of sum_i deg_i alpha_i.
func (alg *Algebra) Dim(deg ...int) int { return alg.dim(deg) }

// Gram returns the matrix P with P[p][q] = -(omega(b_p) | b_q) on the basis b_1, b_2, ... of g_{-beta}. It uses
// P(f_i, f_i) = eps_i and P(c, [f_i, b]) = P([e_i, c], b), which is invariance together with omega(e_i) = -f_i.
func (alg *Algebra) Gram(beta []int) [][]*big.Rat {
	s := alg.space(beta)
	if s == nil {
		return nil
	}
	if s.gram != nil {
		return s.gram
	}
	d := len(s.org)
	p := make([][]*big.Rat, d)
	for x := 0; x < d; x++ {
		p[x] = zeroVec(d)
		for y := 0; y < d; y++ {
			o := s.org[y]
			if o.b == -1 {
				p[x][y].Set(alg.Eps[o.i]) // beta = alpha_i and b_x = b_y = f_i
				continue
			}
			lower := alg.Gram(shift(beta, o.i, -1))
			for r, c := range s.e[x][o.i] {
				p[x][y].Add(p[x][y], new(big.Rat).Mul(c, lower[r][o.b]))
			}
		}
	}
	s.gram = p
	return p
}

// Elem is an element of g(A): Neg[k] holds coordinates in the basis of g_{-beta}, Pos[k] coordinates in the basis
// omega(b_1), omega(b_2), ... of g_beta, with k = key(beta), and H holds coordinates in alpha_1^vee, ..., d_m.
type Elem struct {
	Neg, Pos map[string]Vec
	H        Vec
}

// Zero returns the element 0.
func (alg *Algebra) Zero() Elem {
	return Elem{Neg: map[string]Vec{}, Pos: map[string]Vec{}, H: zeroVec(alg.N + alg.M)}
}

func (alg *Algebra) part(m map[string]Vec, deg []int) Vec {
	k := key(deg)
	if m[k] == nil {
		s := alg.space(deg)
		if s == nil {
			panic(fmt.Sprintf("invform: degree %v is above the height %d", deg, alg.MaxHeight))
		}
		m[k] = zeroVec(len(s.org))
	}
	return m[k]
}

// AddScaled sets x = x + c y.
func (alg *Algebra) AddScaled(x Elem, c *big.Rat, y Elem) {
	for k, v := range y.Neg {
		alg.part(x.Neg, alg.spaces[k].deg).addScaled(c, v)
	}
	for k, v := range y.Pos {
		alg.part(x.Pos, alg.spaces[k].deg).addScaled(c, v)
	}
	x.H.addScaled(c, y.H)
}

// NegBasis, PosBasis and HBasis return basis elements: b_b of g_{-beta}, omega(b_b) in g_beta, and the basis vector
// number k of h (k < n gives alpha_{k+1}^vee).
func (alg *Algebra) NegBasis(beta []int, b int) Elem {
	x := alg.Zero()
	alg.part(x.Neg, beta)[b].SetInt64(1)
	return x
}

func (alg *Algebra) PosBasis(beta []int, b int) Elem {
	x := alg.Zero()
	alg.part(x.Pos, beta)[b].SetInt64(1)
	return x
}

func (alg *Algebra) HBasis(k int) Elem {
	x := alg.Zero()
	x.H[k].SetInt64(1)
	return x
}

// rootValue returns <alpha_i, h> for h in coordinates.
func (alg *Algebra) rootValue(i int, h Vec) *big.Rat {
	s := new(big.Rat)
	for k := 0; k < alg.N; k++ {
		s.Add(s, new(big.Rat).Mul(h[k], rat(int64(alg.A[k][i]))))
	}
	for k := 0; k < alg.M; k++ {
		s.Add(s, new(big.Rat).Mul(h[alg.N+k], alg.Ext[i][k]))
	}
	return s
}

// AdE returns [e_i, x]. It uses e_i = -omega(f_i), so that [e_i, omega(c)] = -omega([f_i, c]).
func (alg *Algebra) AdE(i int, x Elem) Elem {
	out := alg.Zero()
	for k, v := range x.Neg {
		beta := alg.spaces[k].deg
		if height(beta) == 1 {
			if beta[i] == 1 {
				out.H[i].Add(out.H[i], v[0]) // [e_i, f_i] = alpha_i^vee
			}
			continue
		}
		low := shift(beta, i, -1)
		if beta[i] == 0 || alg.dim(low) == 0 {
			continue
		}
		w := alg.part(out.Neg, low)
		for b, c := range v {
			w.addScaled(c, alg.spaces[k].e[b][i])
		}
	}
	unit := make([]int, alg.N)
	unit[i] = 1
	if a := alg.rootValue(i, x.H); a.Sign() != 0 { // [e_i, h] = -<alpha_i, h> e_i = <alpha_i, h> omega(f_i)
		w := alg.part(out.Pos, unit)
		w[0].Add(w[0], a)
	}
	for k, v := range x.Pos {
		beta := alg.spaces[k].deg
		y := alg.applyF(i, beta, v)
		alg.part(out.Pos, shift(beta, i, 1)).addScaled(rat(-1), y)
	}
	return out
}

// AdF returns [f_i, x]. It uses f_i = -omega(e_i), so that [f_i, omega(c)] = -omega([e_i, c]).
func (alg *Algebra) AdF(i int, x Elem) Elem {
	out := alg.Zero()
	for k, v := range x.Neg {
		beta := alg.spaces[k].deg
		alg.part(out.Neg, shift(beta, i, 1)).addScaled(rat(1), alg.applyF(i, beta, v))
	}
	unit := make([]int, alg.N)
	unit[i] = 1
	if a := alg.rootValue(i, x.H); a.Sign() != 0 { // [f_i, h] = <alpha_i, h> f_i
		w := alg.part(out.Neg, unit)
		w[0].Add(w[0], a)
	}
	for k, v := range x.Pos {
		beta := alg.spaces[k].deg
		if height(beta) == 1 {
			if beta[i] == 1 {
				out.H[i].Add(out.H[i], v[0]) // [f_i, omega(f_i)] = -omega(alpha_i^vee) = alpha_i^vee
			}
			continue
		}
		low := shift(beta, i, -1)
		if beta[i] == 0 || alg.dim(low) == 0 {
			continue
		}
		w := alg.part(out.Pos, low)
		for b, c := range v {
			w.addScaled(new(big.Rat).Neg(c), alg.spaces[k].e[b][i])
		}
	}
	return out
}

// adH returns [h, x] for h in coordinates.
func (alg *Algebra) adH(h Vec, x Elem) Elem {
	out := alg.Zero()
	val := func(beta []int) *big.Rat {
		s := new(big.Rat)
		for j, b := range beta {
			s.Add(s, new(big.Rat).Mul(rat(int64(b)), alg.rootValue(j, h)))
		}
		return s
	}
	for k, v := range x.Neg {
		alg.part(out.Neg, alg.spaces[k].deg).addScaled(new(big.Rat).Neg(val(alg.spaces[k].deg)), v)
	}
	for k, v := range x.Pos {
		alg.part(out.Pos, alg.spaces[k].deg).addScaled(val(alg.spaces[k].deg), v)
	}
	return out
}

// adNeg returns [b, x] for the basis element b number b of g_{-beta}, written as [f_i, b'] as it was made.
func (alg *Algebra) adNeg(beta []int, b int, x Elem) Elem {
	o := alg.spaces[key(beta)].org[b]
	if o.b == -1 {
		return alg.AdF(o.i, x)
	}
	low := shift(beta, o.i, -1)
	out := alg.AdF(o.i, alg.adNeg(low, o.b, x))
	alg.AddScaled(out, rat(-1), alg.adNeg(low, o.b, alg.AdF(o.i, x)))
	return out
}

// adPos returns [omega(b), x], with omega([f_i, b']) = [-e_i, omega(b')].
func (alg *Algebra) adPos(beta []int, b int, x Elem) Elem {
	o := alg.spaces[key(beta)].org[b]
	if o.b == -1 { // omega(f_i) = -e_i
		out := alg.Zero()
		alg.AddScaled(out, rat(-1), alg.AdE(o.i, x))
		return out
	}
	low := shift(beta, o.i, -1)
	out := alg.adPos(low, o.b, alg.AdE(o.i, x))
	alg.AddScaled(out, rat(-1), alg.AdE(o.i, alg.adPos(low, o.b, x)))
	return out
}

// Bracket returns [x, y].
func (alg *Algebra) Bracket(x, y Elem) Elem {
	out := alg.Zero()
	for k, v := range x.Neg {
		for b, c := range v {
			if c.Sign() != 0 {
				alg.AddScaled(out, c, alg.adNeg(alg.spaces[k].deg, b, y))
			}
		}
	}
	for k, v := range x.Pos {
		for b, c := range v {
			if c.Sign() != 0 {
				alg.AddScaled(out, c, alg.adPos(alg.spaces[k].deg, b, y))
			}
		}
	}
	alg.AddScaled(out, rat(1), alg.adH(x.H, y))
	return out
}

// pair returns the sum of u[a] m[a][b] v[b].
func pair(u, v Vec, m [][]*big.Rat) *big.Rat {
	s := new(big.Rat)
	for a := range u {
		for b := range v {
			s.Add(s, new(big.Rat).Mul(new(big.Rat).Mul(u[a], v[b]), m[a][b]))
		}
	}
	return s
}

// region form
// Form returns (x | y): the form of h on the parts in h, and -P on the parts in g_beta and g_{-beta}.
func (alg *Algebra) Form(x, y Elem) *big.Rat {
	s := pair(x.H, y.H, alg.g)
	cross := func(pos, neg map[string]Vec) {
		for k, u := range pos {
			if v, ok := neg[k]; ok {
				s.Sub(s, pair(u, v, alg.Gram(alg.spaces[k].deg)))
			}
		}
	}
	cross(x.Pos, y.Neg)
	cross(y.Pos, x.Neg)
	return s
}

// endregion

// Dual returns the basis of g_beta dual to the basis b_1, b_2, ... of g_{-beta}: (Dual[s] | b_q) = delta_sq.
// Since (omega(b_p) | b_q) = -P[p][q], the coordinates are the rows of -P^{-1}.
func (alg *Algebra) Dual(beta []int) []Elem {
	inv := inverse(alg.Gram(beta))
	out := make([]Elem, len(inv))
	for s := range inv {
		out[s] = alg.Zero()
		v := alg.part(out[s].Pos, beta)
		for p := range inv[s] {
			v[p].Neg(inv[s][p])
		}
	}
	return out
}

// Weight is an element of h^*, given by its values on alpha_1^vee, ..., alpha_n^vee, d_1, ..., d_m.
type Weight Vec

// Root returns sum_j beta_j alpha_j as a weight.
func (alg *Algebra) Root(beta []int) Weight {
	w := zeroVec(alg.N + alg.M)
	for j, b := range beta {
		for k := 0; k < alg.N; k++ {
			w[k].Add(w[k], rat(int64(b*alg.A[k][j])))
		}
		for k := 0; k < alg.M; k++ {
			w[alg.N+k].Add(w[alg.N+k], new(big.Rat).Mul(rat(int64(b)), alg.Ext[j][k]))
		}
	}
	return Weight(w)
}

// NuInv returns the element h of h with (h | .) = lambda, in coordinates.
func (alg *Algebra) NuInv(lambda Weight) Vec {
	d := alg.N + alg.M
	h := zeroVec(d)
	for a := 0; a < d; a++ {
		for b := 0; b < d; b++ {
			h[a].Add(h[a], new(big.Rat).Mul(alg.ginv[a][b], lambda[b]))
		}
	}
	return h
}

// FormDual returns (lambda | mu) = <lambda, nu^{-1}(mu)>, the form carried to h^*.
func (alg *Algebra) FormDual(lambda, mu Weight) *big.Rat {
	h := alg.NuInv(mu)
	s := new(big.Rat)
	for a := range h {
		s.Add(s, new(big.Rat).Mul(lambda[a], h[a]))
	}
	return s
}

// Rho returns the choice of rho with <rho, alpha_i^vee> = 1 and <rho, d_k> = 0.
func (alg *Algebra) Rho() Weight {
	w := zeroVec(alg.N + alg.M)
	for k := 0; k < alg.N; k++ {
		w[k].SetInt64(1)
	}
	return Weight(w)
}

// region casimir
// CasimirValue returns (Lambda | Lambda + 2 rho), the scalar by which the Casimir operator acts on a vector of
// weight Lambda that every e_i kills, for the given choice of rho.
func (alg *Algebra) CasimirValue(lambda, rho Weight) *big.Rat {
	mu := make(Weight, len(lambda))
	for k := range lambda {
		mu[k] = new(big.Rat).Add(lambda[k], new(big.Rat).Mul(rat(2), rho[k]))
	}
	return alg.FormDual(lambda, mu)
}

// endregion

func rank(cols []Vec) int {
	if len(cols) == 0 {
		return 0
	}
	m := make([]Vec, len(cols))
	for i, c := range cols {
		m[i] = append(Vec(nil), zeroVec(len(c))...)
		m[i].addScaled(rat(1), c)
	}
	r := 0
	for col := 0; col < len(m[0]) && r < len(m); col++ {
		p := -1
		for i := r; i < len(m); i++ {
			if m[i][col].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		m[r], m[p] = m[p], m[r]
		for i := r + 1; i < len(m); i++ {
			if m[i][col].Sign() != 0 {
				m[i].addScaled(new(big.Rat).Neg(new(big.Rat).Quo(m[i][col], m[r][col])), m[r])
			}
		}
		r++
	}
	return r
}

// inverse returns the inverse of a square matrix, or panics when it is singular.
func inverse(a [][]*big.Rat) [][]*big.Rat {
	d := len(a)
	m := make([]Vec, d)
	for i := range a {
		m[i] = zeroVec(2 * d)
		for j := range a[i] {
			m[i][j].Set(a[i][j])
		}
		m[i][d+i].SetInt64(1)
	}
	for col := 0; col < d; col++ {
		p := -1
		for i := col; i < d; i++ {
			if m[i][col].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			panic("invform: singular matrix")
		}
		m[col], m[p] = m[p], m[col]
		piv := new(big.Rat).Inv(m[col][col])
		for j := range m[col] {
			m[col][j].Mul(m[col][j], piv)
		}
		for i := 0; i < d; i++ {
			if i != col && m[i][col].Sign() != 0 {
				m[i].addScaled(new(big.Rat).Neg(m[i][col]), m[col])
			}
		}
	}
	out := make([][]*big.Rat, d)
	for i := range m {
		out[i] = m[i][d:]
	}
	return out
}
