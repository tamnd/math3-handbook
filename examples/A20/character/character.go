// Package character computes characters of Kac-Moody algebras from the Weyl-Kac formula. A weight Λ - β with
// β = Σ β_i α_i in Q_+ is given by the vector β, and a formal sum with support in Λ - Q_+ is stored, after the
// factor e^Λ is taken out, as a finite map from the degrees β of height at most a bound to integer coefficients.
// The Weyl group enters only through the vectors Λ + ρ - w(Λ + ρ), which the program finds by a search in the
// Cayley graph. All arithmetic is with int64, and every addition and product is checked for overflow.
//
// This file serves A20, Chapter 7, "The Weyl-Kac character formula".
package character

import (
	"fmt"
	"math/bits"
	"sort"
)

// MaxRank is the largest number of simple roots that the package accepts.
const MaxRank = 4

// Deg is a degree β = (β_1, ..., β_n) in Q_+, padded with zeros.
type Deg [MaxRank]int

// Height returns β_1 + ... + β_n.
func (d Deg) Height() int {
	h := 0
	for _, x := range d {
		h += x
	}
	return h
}

func degOf(b []int) Deg {
	var d Deg
	if len(b) > MaxRank {
		panic("character: rank too large")
	}
	copy(d[:], b)
	return d
}

func add64(a, b int64) int64 {
	s := a + b
	if (a > 0 && b > 0 && s < 0) || (a < 0 && b < 0 && s >= 0) {
		panic("character: int64 overflow in a sum")
	}
	return s
}

func mul64(a, b int64) int64 {
	neg := (a < 0) != (b < 0)
	ua, ub := uint64(a), uint64(b)
	if a < 0 {
		ua = uint64(-a)
	}
	if b < 0 {
		ub = uint64(-b)
	}
	hi, lo := bits.Mul64(ua, ub)
	if hi != 0 || lo > 1<<62 {
		panic("character: int64 overflow in a product")
	}
	if neg {
		return -int64(lo)
	}
	return int64(lo)
}

// Series is a formal sum Σ c_β e^{-β} over the degrees β in Q_+ of height at most MaxHeight.
type Series struct {
	Rank, MaxHeight int
	coef            map[Deg]int64
}

// NewSeries returns the zero series.
func NewSeries(rank, maxHeight int) *Series {
	if rank < 1 || rank > MaxRank {
		panic("character: bad rank")
	}
	return &Series{Rank: rank, MaxHeight: maxHeight, coef: map[Deg]int64{}}
}

// Coef returns the coefficient of e^{-β}.
func (s *Series) Coef(beta ...int) int64 { return s.coef[degOf(beta)] }

func (s *Series) addAt(d Deg, c int64) {
	if c == 0 || d.Height() > s.MaxHeight {
		return
	}
	v := add64(s.coef[d], c)
	if v == 0 {
		delete(s.coef, d)
	} else {
		s.coef[d] = v
	}
}

// Degrees returns all degrees of height at most MaxHeight, by height and then in lexicographic order.
func Degrees(rank, maxHeight int) []Deg {
	var out []Deg
	var rec func(i, left int, d Deg)
	rec = func(i, left int, d Deg) {
		if i == rank {
			out = append(out, d)
			return
		}
		for x := 0; x <= left; x++ {
			d[i] = x
			rec(i+1, left-x, d)
		}
	}
	rec(0, maxHeight, Deg{})
	sort.Slice(out, func(p, q int) bool {
		hp, hq := out[p].Height(), out[q].Height()
		if hp != hq {
			return hp < hq
		}
		for k := range out[p] {
			if out[p][k] != out[q][k] {
				return out[p][k] < out[q][k]
			}
		}
		return false
	})
	return out
}

// Support returns the degrees with a nonzero coefficient, in the order of Degrees.
func (s *Series) Support() []Deg {
	var out []Deg
	for _, d := range Degrees(s.Rank, s.MaxHeight) {
		if s.coef[d] != 0 {
			out = append(out, d)
		}
	}
	return out
}

// Div returns s / t. The series t must have the constant term 1.
func (s *Series) Div(t *Series) *Series {
	if t.coef[Deg{}] != 1 {
		panic("character: the divisor must have the constant term 1")
	}
	q := NewSeries(s.Rank, s.MaxHeight)
	tsup := t.Support()[1:]
	for _, b := range Degrees(s.Rank, s.MaxHeight) {
		c := s.coef[b]
		for _, g := range tsup {
			if r, ok := sub(b, g); ok {
				if qv := q.coef[r]; qv != 0 {
					c = add64(c, -mul64(t.coef[g], qv))
				}
			}
		}
		q.addAt(b, c)
	}
	return q
}

func sub(b, g Deg) (Deg, bool) {
	var r Deg
	for k := range b {
		r[k] = b[k] - g[k]
		if r[k] < 0 {
			return r, false
		}
	}
	return r, true
}

// Term is one element w of the Weyl group: Beta is Λ + ρ - w(Λ + ρ), and Length is ℓ(w).
type Term struct {
	Beta   Deg
	Length int
}

// Sign returns ε(w) = (-1)^ℓ(w).
func (t Term) Sign() int64 {
	if t.Length%2 == 0 {
		return 1
	}
	return -1
}

// CheckGCM returns an error if a is not a generalized Cartan matrix of rank at most MaxRank.
func CheckGCM(a [][]int) error {
	n := len(a)
	if n < 1 || n > MaxRank {
		return fmt.Errorf("character: rank %d is not between 1 and %d", n, MaxRank)
	}
	for i := range a {
		if len(a[i]) != n {
			return fmt.Errorf("character: row %d has length %d", i, len(a[i]))
		}
		for j := range a[i] {
			switch {
			case i == j && a[i][j] != 2:
				return fmt.Errorf("character: a[%d][%d] = %d, not 2", i, j, a[i][j])
			case i != j && a[i][j] > 0:
				return fmt.Errorf("character: a[%d][%d] = %d > 0", i, j, a[i][j])
			case i != j && (a[i][j] == 0) != (a[j][i] == 0):
				return fmt.Errorf("character: a[%d][%d] and a[%d][%d] are not both zero", i, j, j, i)
			}
		}
	}
	return nil
}

// Orbit returns the w in W with ht(Λ + ρ - w(Λ + ρ)) ≤ maxHeight, where m[i] = ⟨Λ + ρ, α_i^∨⟩ ≥ 1. It uses
// Λ + ρ - r_i w(Λ + ρ) = m_i α_i + r_i(Λ + ρ - w(Λ + ρ)), with r_i(β) = β - ⟨β, α_i^∨⟩ α_i and
// ⟨β, α_i^∨⟩ = Σ_j a_ij β_j. The height goes up exactly when the length goes up, so a search by length that
// drops the vectors above maxHeight finds them all.
func Orbit(a [][]int, m []int, maxHeight int) []Term {
	if err := CheckGCM(a); err != nil {
		panic(err)
	}
	n := len(a)
	for _, x := range m {
		if x < 1 {
			panic("character: <Λ + ρ, α_i^∨> must be at least 1")
		}
	}
	seen := map[Deg]bool{{}: true}
	level := []Deg{{}}
	out := []Term{{Deg{}, 0}}
	for length := 1; len(level) > 0; length++ {
		var next []Deg
		for _, x := range level {
			for i := 0; i < n; i++ {
				pair := 0
				for j := 0; j < n; j++ {
					pair += a[i][j] * x[j]
				}
				y := x
				y[i] = m[i] + x[i] - pair
				if y.Height() <= x.Height() || y.Height() > maxHeight || seen[y] {
					continue
				}
				for k := 0; k < n; k++ {
					if y[k] < 0 {
						panic("character: a vector left Q_+")
					}
				}
				seen[y] = true
				next = append(next, y)
				out = append(out, Term{y, length})
			}
		}
		level = next
	}
	return out
}

func orbitSeries(a [][]int, m []int, maxHeight int) *Series {
	s := NewSeries(len(a), maxHeight)
	for _, t := range Orbit(a, m, maxHeight) {
		s.addAt(t.Beta, t.Sign())
	}
	return s
}

func shifted(lambda []int) []int {
	m := make([]int, len(lambda))
	for i, x := range lambda {
		if x < 0 {
			panic("character: Λ must be dominant")
		}
		m[i] = x + 1
	}
	return m
}

func ones(n int) []int {
	m := make([]int, n)
	for i := range m {
		m[i] = 1
	}
	return m
}

// Denominator returns Σ_w ε(w) e^{w(ρ) - ρ}, the sum side of the denominator identity.
func Denominator(a [][]int, maxHeight int) *Series { return orbitSeries(a, ones(len(a)), maxHeight) }

// Numerator returns Σ_w ε(w) e^{w(Λ + ρ) - (Λ + ρ)}, where lambda[i] = ⟨Λ, α_i^∨⟩.
func Numerator(a [][]int, lambda []int, maxHeight int) *Series {
	return orbitSeries(a, shifted(lambda), maxHeight)
}

// Character returns e^{-Λ} ch L(Λ), that is, the series Σ dim L(Λ)_{Λ-β} e^{-β}, by the Weyl-Kac formula.
func Character(a [][]int, lambda []int, maxHeight int) *Series {
	return Numerator(a, lambda, maxHeight).Div(Denominator(a, maxHeight))
}

// Partition returns Σ K(β) e^{-β}, the Kostant partition function with multiplicities, as the inverse of the
// denominator.
func Partition(a [][]int, maxHeight int) *Series {
	one := NewSeries(len(a), maxHeight)
	one.addAt(Deg{}, 1)
	return one.Div(Denominator(a, maxHeight))
}

// Kostant returns dim L(Λ)_{Λ-β} by the formula Σ_w ε(w) K(β - (Λ + ρ - w(Λ + ρ))).
func Kostant(a [][]int, lambda []int, beta []int) int64 {
	b := degOf(beta)
	h := b.Height()
	k := Partition(a, h)
	var s int64
	for _, t := range Orbit(a, shifted(lambda), h) {
		if r, ok := sub(b, t.Beta); ok {
			s = add64(s, mul64(t.Sign(), k.coef[r]))
		}
	}
	return s
}

// Multiplicities returns mult α for all α in Q_+ of height 1 to maxHeight with mult α > 0. It reads them off
// the denominator identity, one height at a time: if Q is the sum side divided by the factors of all roots of
// height < k, then Q = 1 - Σ_{ht α = k} mult(α) e^{-α} + (terms of height > k).
func Multiplicities(a [][]int, maxHeight int) map[Deg]int64 {
	q := Denominator(a, maxHeight)
	degs := Degrees(len(a), maxHeight)
	mult := map[Deg]int64{}
	for k := 1; k <= maxHeight; k++ {
		var layer []Deg
		for _, d := range degs {
			if d.Height() == k && q.coef[d] != 0 {
				layer = append(layer, d)
			}
		}
		for _, b := range layer {
			m := -q.coef[b]
			if m < 0 {
				panic(fmt.Sprintf("character: negative multiplicity at %v", b))
			}
			mult[b] = m
			for r := int64(0); r < m; r++ {
				// Divide q by (1 - e^{-b}): in increasing order, q[g] += q[g - b].
				for _, g := range degs {
					if p, ok := sub(g, b); ok {
						if v := q.coef[p]; v != 0 {
							q.addAt(g, v)
						}
					}
				}
			}
		}
	}
	return mult
}

// Transpose returns the transpose of a.
func Transpose(a [][]int) [][]int {
	t := make([][]int, len(a))
	for i := range a {
		t[i] = make([]int, len(a))
		for j := range a {
			t[i][j] = a[j][i]
		}
	}
	return t
}

// Specialize returns the principal specialization e^{-α_i} -> q of s, as the coefficients of q^0, ..., q^N
// with N = s.MaxHeight. It is defined because Q_+ has finitely many elements of each height.
func Specialize(s *Series) []int64 {
	out := make([]int64, s.MaxHeight+1)
	for d, c := range s.coef {
		out[d.Height()] = add64(out[d.Height()], c)
	}
	return out
}

// PrincipalProduct returns Π ((1 - q^{⟨Λ+ρ, γ⟩}) / (1 - q^{⟨ρ, γ⟩}))^{mult γ} up to q^N, with γ over the positive
// roots of the transpose matrix, written as γ = Σ γ_i α_i^∨. Here ⟨ρ, γ⟩ = ht γ and ⟨Λ+ρ, γ⟩ = Σ γ_i (lambda[i]+1).
func PrincipalProduct(a [][]int, lambda []int, n int) []int64 {
	m := shifted(lambda)
	p := make([]int64, n+1)
	p[0] = 1
	for g, mult := range Multiplicities(Transpose(a), n) {
		e := 0
		for i := range m {
			e += g[i] * m[i]
		}
		h := g.Height()
		for r := int64(0); r < mult; r++ {
			for k := n; k >= e; k-- { // multiply by 1 - q^e
				p[k] = add64(p[k], -p[k-e])
			}
			for k := h; k <= n; k++ { // divide by 1 - q^h
				p[k] = add64(p[k], p[k-h])
			}
		}
	}
	return p
}
