// Package majorize tests majorization of lists of rational numbers, finds the
// transfers that lead from one list to another, and writes a doubly
// stochastic matrix as a combination of permutation matrices.
//
// A17, Chapter 3: Majorization and doubly stochastic matrices. Majorized and
// WeaklyMajorized are the tests of Sections 3.2 and 3.7. Transfers follows
// the proof of the lemma on transfers (Section 3.3), and Birkhoff follows the
// proof of Birkhoff's theorem (Section 3.4), with a matching found by
// augmenting paths. All arithmetic is exact, with math/big. Each region
// "// region <name>" ends at the next line "// endregion".
package majorize

import (
	"errors"
	"math/big"
	"sort"
)

// Vec is a list of rational numbers.
type Vec []*big.Rat

// Matrix is a square matrix of rational numbers, stored by rows.
type Matrix [][]*big.Rat

// R returns the rational number a/b.
func R(a, b int64) *big.Rat { return big.NewRat(a, b) }

// Ints returns the list of the given integers.
func Ints(a ...int64) Vec {
	v := make(Vec, len(a))
	for i, t := range a {
		v[i] = R(t, 1)
	}
	return v
}

// Copy returns a deep copy of v.
func (v Vec) Copy() Vec {
	w := make(Vec, len(v))
	for i, t := range v {
		w[i] = new(big.Rat).Set(t)
	}
	return w
}

// Equal reports whether v and w have the same entries in the same places.
func (v Vec) Equal(w Vec) bool {
	if len(v) != len(w) {
		return false
	}
	for i := range v {
		if v[i].Cmp(w[i]) != 0 {
			return false
		}
	}
	return true
}

// region order

// order returns the places of v sorted so that the entries decrease. Equal
// entries keep their order.
func order(v Vec) []int {
	p := make([]int, len(v))
	for i := range p {
		p[i] = i
	}
	sort.SliceStable(p, func(a, b int) bool { return v[p[a]].Cmp(v[p[b]]) > 0 })
	return p
}

// Down returns the entries of v in decreasing order, the list v^down.
func Down(v Vec) Vec {
	w := make(Vec, len(v))
	for i, p := range order(v) {
		w[i] = new(big.Rat).Set(v[p])
	}
	return w
}

// PartialSums returns S_0(v), ..., S_n(v), where S_k(v) is the sum of the k
// largest entries of v.
func PartialSums(v Vec) Vec {
	d := Down(v)
	s := make(Vec, len(v)+1)
	s[0] = new(big.Rat)
	for k, t := range d {
		s[k+1] = new(big.Rat).Add(s[k], t)
	}
	return s
}

// WeaklyMajorized reports whether x is weakly majorized by y: S_k(x) <= S_k(y)
// for k = 1, ..., n. Lists of different lengths are never comparable.
func WeaklyMajorized(x, y Vec) bool {
	if len(x) != len(y) {
		return false
	}
	sx, sy := PartialSums(x), PartialSums(y)
	for k := 1; k < len(sx); k++ {
		if sx[k].Cmp(sy[k]) > 0 {
			return false
		}
	}
	return true
}

// Majorized reports whether x is majorized by y: x is weakly majorized by y,
// and the totals are equal.
func Majorized(x, y Vec) bool {
	if !WeaklyMajorized(x, y) {
		return false
	}
	n := len(x)
	return PartialSums(x)[n].Cmp(PartialSums(y)[n]) == 0
}

// endregion

// region transfers

// Transfer is the T-transform T = tI + (1 - t)P, where P exchanges the places
// J and K, with 0 <= t <= 1. For t = 0 it is the exchange itself.
type Transfer struct {
	J, K int
	T    *big.Rat
}

// Apply returns T v. It leaves v as it is.
func (tr Transfer) Apply(v Vec) Vec {
	w := v.Copy()
	s := new(big.Rat).Sub(R(1, 1), tr.T)
	for _, p := range [2][2]int{{tr.J, tr.K}, {tr.K, tr.J}} {
		a := new(big.Rat).Mul(tr.T, v[p[0]])
		w[p[0]] = a.Add(a, new(big.Rat).Mul(s, v[p[1]]))
	}
	return w
}

// Matrix returns the n by n matrix of the T-transform.
func (tr Transfer) Matrix(n int) Matrix {
	m := Identity(n)
	s := new(big.Rat).Sub(R(1, 1), tr.T)
	m[tr.J][tr.J], m[tr.K][tr.K] = new(big.Rat).Set(tr.T), new(big.Rat).Set(tr.T)
	m[tr.J][tr.K], m[tr.K][tr.J] = s, new(big.Rat).Set(s)
	return m
}

// ErrNotMajorized says that the first list is not majorized by the second.
var ErrNotMajorized = errors.New("majorize: x is not majorized by y")

// ErrNotDecreasing says that a list is not in decreasing order.
var ErrNotDecreasing = errors.New("majorize: a list is not decreasing")

func decreasing(v Vec) bool {
	for i := 1; i < len(v); i++ {
		if v[i-1].Cmp(v[i]) < 0 {
			return false
		}
	}
	return true
}

// TransfersDown returns T-transforms T_1, ..., T_r with r <= n - 1 and
// x = T_r ... T_1 y, for decreasing lists x and y with x majorized by y. It
// follows part 1 of the lemma: j is the largest place with y_j > x_j, k is
// the first place after j with y_k < x_k, and the step moves
// delta = min(y_j - x_j, x_k - y_k) from place j to place k.
func TransfersDown(x, y Vec) ([]Transfer, error) {
	if !decreasing(x) || !decreasing(y) {
		return nil, ErrNotDecreasing
	}
	if !Majorized(x, y) {
		return nil, ErrNotMajorized
	}
	var out []Transfer
	cur := y.Copy()
	for !cur.Equal(x) {
		j := -1
		for i := range cur {
			if cur[i].Cmp(x[i]) > 0 {
				j = i
			}
		}
		k := j + 1
		for cur[k].Cmp(x[k]) >= 0 {
			k++
		}
		d := new(big.Rat).Sub(cur[j], x[j])
		if e := new(big.Rat).Sub(x[k], cur[k]); e.Cmp(d) < 0 {
			d = e
		}
		gap := new(big.Rat).Sub(cur[j], cur[k])
		t := new(big.Rat).Sub(R(1, 1), new(big.Rat).Quo(d, gap))
		tr := Transfer{J: j, K: k, T: t}
		out = append(out, tr)
		cur = tr.Apply(cur)
	}
	return out, nil
}

// Transfers returns T-transforms T_1, ..., T_r with r <= 2n - 2 and
// x = T_r ... T_1 y, for any lists with x majorized by y, as in part 2 of the
// lemma. The first steps are exchanges (t = 0) that sort y; the others are
// the steps of TransfersDown, moved to the places of x.
func Transfers(x, y Vec) ([]Transfer, error) {
	if !Majorized(x, y) {
		return nil, ErrNotMajorized
	}
	// x has its i-th largest entry at the place qx[i]. The exchanges move the
	// i-th largest entry of y to the same place, for i = 0, ..., n - 1. The
	// places qx[0], ..., qx[i-1] are then right, so the entry dy[i] lies at
	// some place qx[p] with p >= i, and the last place needs no exchange.
	qx := order(x)
	var out []Transfer
	cur := y.Copy()
	dy := Down(y)
	for i := 0; i < len(cur); i++ {
		want := qx[i]
		if cur[want].Cmp(dy[i]) == 0 {
			continue
		}
		for p := i + 1; p < len(cur); p++ {
			if q := qx[p]; cur[q].Cmp(dy[i]) == 0 {
				tr := Transfer{J: want, K: q, T: new(big.Rat)}
				out = append(out, tr)
				cur = tr.Apply(cur)
				break
			}
		}
	}
	steps, err := TransfersDown(Down(x), dy)
	if err != nil {
		return nil, err
	}
	for _, s := range steps {
		out = append(out, Transfer{J: qx[s.J], K: qx[s.K], T: s.T})
	}
	return out, nil
}

// Product returns T_r ... T_1 for the T-transforms T_1, ..., T_r of size n.
func Product(trs []Transfer, n int) Matrix {
	m := Identity(n)
	for _, tr := range trs {
		m = Mul(tr.Matrix(n), m)
	}
	return m
}

// endregion

// region matrices

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]*big.Rat, n)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
		m[i][i].SetInt64(1)
	}
	return m
}

// Mul returns the product ab of two n by n matrices.
func Mul(a, b Matrix) Matrix {
	n := len(a)
	c := Identity(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			s := new(big.Rat)
			for k := 0; k < n; k++ {
				s.Add(s, new(big.Rat).Mul(a[i][k], b[k][j]))
			}
			c[i][j] = s
		}
	}
	return c
}

// MulVec returns the product mv.
func MulVec(m Matrix, v Vec) Vec {
	w := make(Vec, len(m))
	for i := range m {
		s := new(big.Rat)
		for j := range v {
			s.Add(s, new(big.Rat).Mul(m[i][j], v[j]))
		}
		w[i] = s
	}
	return w
}

// DoublyStochastic reports whether m has entries >= 0 and all its row and
// column sums equal to 1.
func DoublyStochastic(m Matrix) bool {
	n := len(m)
	one := R(1, 1)
	for i := 0; i < n; i++ {
		r, c := new(big.Rat), new(big.Rat)
		for j := 0; j < n; j++ {
			if m[i][j].Sign() < 0 {
				return false
			}
			r.Add(r, m[i][j])
			c.Add(c, m[j][i])
		}
		if r.Cmp(one) != 0 || c.Cmp(one) != 0 {
			return false
		}
	}
	return true
}

// endregion

// region birkhoff

// Term is the matrix Weight times P, where P is the permutation matrix with
// the entries 1 at the places (i, Perm[i]).
type Term struct {
	Weight *big.Rat
	Perm   []int
}

// ErrNotDoublyStochastic says that Birkhoff got a matrix that is not doubly
// stochastic.
var ErrNotDoublyStochastic = errors.New("majorize: the matrix is not doubly stochastic")

// matching returns a permutation sigma with m[i][sigma(i)] > 0 for all i, or
// nil if there is none. It grows the matching one row at a time along
// augmenting paths.
func matching(m Matrix) []int {
	n := len(m)
	owner := make([]int, n) // owner[j] is the row matched to the column j, or -1
	for j := range owner {
		owner[j] = -1
	}
	var try func(i int, seen []bool) bool
	try = func(i int, seen []bool) bool {
		for j := 0; j < n; j++ {
			if m[i][j].Sign() > 0 && !seen[j] {
				seen[j] = true
				if owner[j] < 0 || try(owner[j], seen) {
					owner[j] = i
					return true
				}
			}
		}
		return false
	}
	for i := 0; i < n; i++ {
		if !try(i, make([]bool, n)) {
			return nil
		}
	}
	sigma := make([]int, n)
	for j, i := range owner {
		sigma[i] = j
	}
	return sigma
}

// Birkhoff writes a doubly stochastic matrix d as a sum of terms
// theta_k P_k with theta_k > 0 and sum 1, as in the proof of Birkhoff's
// theorem. Each step removes at least one positive entry, so there are at most
// z - n + 1 <= n^2 - n + 1 terms, where z is the number of positive entries.
func Birkhoff(d Matrix) ([]Term, error) {
	if !DoublyStochastic(d) {
		return nil, ErrNotDoublyStochastic
	}
	n := len(d)
	m := make(Matrix, n)
	for i := range d {
		m[i] = Vec(d[i]).Copy()
	}
	left := R(1, 1)
	var out []Term
	for left.Sign() > 0 {
		sigma := matching(m)
		if sigma == nil {
			return nil, errors.New("majorize: no positive diagonal, against Hall's theorem")
		}
		theta := new(big.Rat).Set(m[0][sigma[0]])
		for i := 1; i < n; i++ {
			if m[i][sigma[i]].Cmp(theta) < 0 {
				theta.Set(m[i][sigma[i]])
			}
		}
		for i := 0; i < n; i++ {
			m[i][sigma[i]].Sub(m[i][sigma[i]], theta)
		}
		left.Sub(left, theta)
		out = append(out, Term{Weight: theta, Perm: sigma})
	}
	return out, nil
}

// Combine returns the sum of the terms as an n by n matrix.
func Combine(terms []Term, n int) Matrix {
	m := Identity(n)
	for i := range m {
		m[i][i].SetInt64(0)
	}
	for _, t := range terms {
		for i, j := range t.Perm {
			m[i][j].Add(m[i][j], t.Weight)
		}
	}
	return m
}

// endregion
