// Package quasi computes quasisymmetric functions, as in D6, Chapter 5. An
// element of QSym of degree n is stored by its coefficients in the monomial
// basis M_α. The package builds the fundamental functions F_{n,D}, multiplies
// by overlapping shuffles, and counts P-partitions, standard tableaux by
// their descents, ribbons and proper colorings of a graph.
//
// A quasisymmetric function is fixed by its coefficients of the monomials
// x_1^{α_1} ··· x_k^{α_k}, one for each composition α. So every function here
// computes exactly these coefficients. All arithmetic is exact, with int64
// coefficients; the sizes in the tests stay far below the limit.
package quasi

import (
	"sort"
	"strconv"
	"strings"
)

// A Composition is a list of positive parts. The empty composition is the
// one composition of 0.
type Composition []int

// Size returns the sum of the parts.
func (a Composition) Size() int {
	s := 0
	for _, p := range a {
		s += p
	}
	return s
}

// Key returns the parts joined by commas, as a map key.
func (a Composition) Key() string {
	s := make([]string, len(a))
	for i, p := range a {
		s[i] = strconv.Itoa(p)
	}
	return strings.Join(s, ",")
}

// ParseKey is the inverse of Key.
func ParseKey(k string) Composition {
	if k == "" {
		return Composition{}
	}
	var a Composition
	for _, s := range strings.Split(k, ",") {
		p, _ := strconv.Atoi(s)
		a = append(a, p)
	}
	return a
}

// Set returns D(α), the partial sums α_1, α_1 + α_2, ... below n.
func (a Composition) Set() []int {
	var d []int
	s := 0
	for i := 0; i+1 < len(a); i++ {
		s += a[i]
		d = append(d, s)
	}
	return d
}

// FromSet returns the composition of n with D(α) = D.
func FromSet(n int, d []int) Composition {
	if n == 0 {
		return Composition{}
	}
	var a Composition
	prev := 0
	for _, j := range d {
		a = append(a, j-prev)
		prev = j
	}
	return append(a, n-prev)
}

// Compositions lists the compositions of n, one for each subset of
// {1, ..., n-1}, encoded by the bits of a counter.
func Compositions(n int) []Composition {
	if n == 0 {
		return []Composition{{}}
	}
	var out []Composition
	for mask := 0; mask < 1<<(n-1); mask++ {
		var d []int
		for j := 1; j < n; j++ {
			if mask&(1<<(j-1)) != 0 {
				d = append(d, j)
			}
		}
		out = append(out, FromSet(n, d))
	}
	return out
}

// subset reports whether every element of d lies in e.
func subset(d, e []int) bool {
	in := map[int]bool{}
	for _, j := range e {
		in[j] = true
	}
	for _, j := range d {
		if !in[j] {
			return false
		}
	}
	return true
}

// QSym holds the coefficients of a quasisymmetric function in the basis M_α,
// keyed by Composition.Key. Zero coefficients are not stored.
type QSym map[string]int64

// M returns the monomial quasisymmetric function M_α.
func M(a Composition) QSym { return QSym{a.Key(): 1} }

// Add returns f + c·g.
func (f QSym) Add(g QSym, c int64) QSym {
	r := QSym{}
	for k, v := range f {
		r[k] = v
	}
	for k, v := range g {
		r[k] += c * v
		if r[k] == 0 {
			delete(r, k)
		}
	}
	return r
}

// Equal reports whether f and g have the same coefficients.
func (f QSym) Equal(g QSym) bool { return len(f.Add(g, -1)) == 0 }

// F returns the fundamental function F_{n,D} = Σ M_β over the β of n with
// D ⊆ D(β).
func F(n int, d []int) QSym {
	r := QSym{}
	for _, b := range Compositions(n) {
		if subset(d, b.Set()) {
			r[b.Key()]++
		}
	}
	return r
}

// quasiShuffles lists the overlapping shuffles of a and b with multiplicity:
// the first part of the result comes from a, from b, or from both.
func quasiShuffles(a, b Composition) map[string]int64 {
	if len(a) == 0 || len(b) == 0 {
		return map[string]int64{append(append(Composition{}, a...), b...).Key(): 1}
	}
	r := map[string]int64{}
	add := func(first int, rest map[string]int64) {
		for k, v := range rest {
			c := append(Composition{first}, ParseKey(k)...)
			r[c.Key()] += v
		}
	}
	// region quasi-shuffle
	add(a[0], quasiShuffles(a[1:], b))
	add(b[0], quasiShuffles(a, b[1:]))
	add(a[0]+b[0], quasiShuffles(a[1:], b[1:]))
	// endregion
	return r
}

// Mul returns the product fg, with M_α M_β = Σ M_γ over the overlapping
// shuffles γ of α and β.
func (f QSym) Mul(g QSym) QSym {
	r := QSym{}
	for ka, u := range f {
		for kb, v := range g {
			for kc, w := range quasiShuffles(ParseKey(ka), ParseKey(kb)) {
				r[kc] += u * v * w
			}
		}
	}
	for k, v := range r {
		if v == 0 {
			delete(r, k)
		}
	}
	return r
}

// Des returns the descent set of a word of distinct integers: the places
// j with w_j > w_{j+1}, counted from 1.
func Des(w []int) []int {
	var d []int
	for j := 1; j < len(w); j++ {
		if w[j-1] > w[j] {
			d = append(d, j)
		}
	}
	return d
}

// byWeight calls visit for the maps v from {0, ..., n-1} to {1, ..., k},
// k = 1, ..., n, whose values are all of 1, ..., k, with the composition of
// the numbers of times each value occurs. ok decides which maps count.
func byWeight(n int, ok func(v []int) bool) QSym {
	r := QSym{}
	v := make([]int, n)
	for k := 1; k <= n; k++ {
		var rec func(i int)
		rec = func(i int) {
			if i == n {
				w := make(Composition, k)
				for _, x := range v {
					w[x-1]++
				}
				for _, c := range w {
					if c == 0 {
						return
					}
				}
				if ok(v) {
					r[w.Key()]++
				}
				return
			}
			for x := 1; x <= k; x++ {
				v[i] = x
				rec(i + 1)
			}
		}
		rec(0)
	}
	if n == 0 {
		r[""] = 1
	}
	return r
}

// A Poset on {0, ..., n-1} is given by its strict order: Less[s][t] is true
// if s < t.
type Poset struct {
	N    int
	Less [][]bool
}

// LinearExtensions lists the orders t_1, ..., t_n of the elements in which
// s < t implies that s comes first.
func (p Poset) LinearExtensions() [][]int {
	var out [][]int
	used := make([]bool, p.N)
	cur := []int{}
	var rec func()
	rec = func() {
		if len(cur) == p.N {
			out = append(out, append([]int{}, cur...))
			return
		}
		for t := 0; t < p.N; t++ {
			if used[t] {
				continue
			}
			free := true
			for s := 0; s < p.N; s++ {
				if p.Less[s][t] && !used[s] {
					free = false
					break
				}
			}
			if free {
				used[t] = true
				cur = append(cur, t)
				rec()
				cur = cur[:len(cur)-1]
				used[t] = false
			}
		}
	}
	rec()
	return out
}

// PPartitions returns K_{P,θ}, the sum of the monomials of the
// (P, θ)-partitions, by direct count. theta[t] is the label of t.
func (p Poset) PPartitions(theta []int) QSym {
	return byWeight(p.N, func(v []int) bool {
		for s := 0; s < p.N; s++ {
			for t := 0; t < p.N; t++ {
				if !p.Less[s][t] {
					continue
				}
				if v[s] > v[t] || (v[s] == v[t] && theta[s] > theta[t]) {
					return false
				}
			}
		}
		return true
	})
}

// ByLinearExtensions returns Σ F_{n,Des(w)} over the words w of the linear
// extensions of (P, θ), the right side of the fundamental lemma.
func (p Poset) ByLinearExtensions(theta []int) QSym {
	r := QSym{}
	// region fundamental-lemma
	for _, ext := range p.LinearExtensions() {
		w := make([]int, len(ext))
		for j, t := range ext {
			w[j] = theta[t]
		}
		r = r.Add(F(p.N, Des(w)), 1)
	}
	// endregion
	return r
}

// A Cell is a pair (row, column), both counted from 0.
type Cell [2]int

// SkewCells lists the cells of λ/μ row by row.
func SkewCells(lam, mu []int) []Cell {
	var cs []Cell
	for i, l := range lam {
		m := 0
		if i < len(mu) {
			m = mu[i]
		}
		for j := m; j < l; j++ {
			cs = append(cs, Cell{i, j})
		}
	}
	return cs
}

// StandardTableaux lists the standard tableaux of shape λ/μ. A tableau is
// given by pos, where pos[k-1] is the cell that holds k.
func StandardTableaux(lam, mu []int) [][]Cell {
	cs := SkewCells(lam, mu)
	in := map[Cell]bool{}
	for _, c := range cs {
		in[c] = true
	}
	filled := map[Cell]bool{}
	var out [][]Cell
	var cur []Cell
	var rec func()
	rec = func() {
		if len(cur) == len(cs) {
			out = append(out, append([]Cell{}, cur...))
			return
		}
		for _, c := range cs {
			left, up := Cell{c[0], c[1] - 1}, Cell{c[0] - 1, c[1]}
			if filled[c] || (in[left] && !filled[left]) || (in[up] && !filled[up]) {
				continue
			}
			filled[c] = true
			cur = append(cur, c)
			rec()
			cur = cur[:len(cur)-1]
			filled[c] = false
		}
	}
	rec()
	return out
}

// TableauDes returns the descents of a standard tableau: the i such that
// i + 1 lies in a lower row than i.
func TableauDes(pos []Cell) []int {
	var d []int
	for i := 1; i < len(pos); i++ {
		if pos[i][0] > pos[i-1][0] {
			d = append(d, i)
		}
	}
	return d
}

// SkewSchur returns s_{λ/μ} from the semistandard tableaux: the coefficient
// of M_α is the number K_{λ/μ,α} of tableaux of weight α.
func SkewSchur(lam, mu []int) QSym {
	cs := SkewCells(lam, mu)
	idx := map[Cell]int{}
	for i, c := range cs {
		idx[c] = i
	}
	return byWeight(len(cs), func(v []int) bool {
		for i, c := range cs {
			if j, ok := idx[Cell{c[0], c[1] + 1}]; ok && v[i] > v[j] {
				return false
			}
			if j, ok := idx[Cell{c[0] + 1, c[1]}]; ok && v[i] >= v[j] {
				return false
			}
		}
		return true
	})
}

// ByDescents returns Σ F_{n,Des(T)} over the standard tableaux T of shape
// λ/μ.
func ByDescents(lam, mu []int) QSym {
	cs := SkewCells(lam, mu)
	r := QSym{}
	for _, pos := range StandardTableaux(lam, mu) {
		r = r.Add(F(len(cs), TableauDes(pos)), 1)
	}
	return r
}

// Standardize numbers the cells of a semistandard tableau u: first the cells
// with the least entry from left to right, then the next entry, and so on.
// It returns pos, as for StandardTableaux.
func Standardize(u map[Cell]int) []Cell {
	var cs []Cell
	for c := range u {
		cs = append(cs, c)
	}
	// region standardize
	sort.Slice(cs, func(a, b int) bool {
		if u[cs[a]] != u[cs[b]] {
			return u[cs[a]] < u[cs[b]]
		}
		return cs[a][1] < cs[b][1]
	})
	// endregion
	return cs
}

// HProduct returns h_{α_1} ··· h_{α_k}, with h_m = F_{m,∅}.
func HProduct(a Composition) QSym {
	r := M(Composition{})
	for _, p := range a {
		r = r.Mul(F(p, nil))
	}
	return r
}

// EProduct returns e_{λ_1} ··· e_{λ_k}, with e_m = M_{(1, ..., 1)}.
func EProduct(lam []int) QSym {
	r := M(Composition{})
	for _, p := range lam {
		ones := make(Composition, p)
		for i := range ones {
			ones[i] = 1
		}
		r = r.Mul(M(ones))
	}
	return r
}

// RibbonShape returns λ and μ of the ribbon of α: its rows have, from the top
// to the bottom, the lengths α_k, ..., α_1, and consecutive rows share one
// column.
func RibbonShape(a Composition) (lam, mu []int) {
	k := len(a)
	lam, mu = make([]int, k), make([]int, k)
	col := 0
	for i, p := range a {
		r := k - 1 - i
		mu[r], lam[r] = col, col+p
		col += p - 1
	}
	return lam, mu
}

// Ribbon returns the ribbon function r_α, the skew Schur function of the
// ribbon of α.
func Ribbon(a Composition) QSym {
	lam, mu := RibbonShape(a)
	return SkewSchur(lam, mu)
}
