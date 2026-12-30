// Package symfun computes in the ring of symmetric functions with rational
// coefficients, as in D6, Chapter 2. A symmetric function is a finite sum of
// power sums p_λ with rational coefficients. The package changes it to the
// monomial basis m_λ, applies the involution ω, the exponential and the
// principal specializations, and forms the plethysm f[g].
//
// All arithmetic is exact: coefficients are big.Rat values.
package symfun

import (
	"fmt"
	"math/big"
	"sort"
	"strings"
)

// A Partition is a list of positive parts in weakly decreasing order. The
// empty partition is an empty list.
type Partition []int

// Size returns the sum of the parts.
func (l Partition) Size() int {
	n := 0
	for _, a := range l {
		n += a
	}
	return n
}

// String writes the parts with commas, as in (2,1,1).
func (l Partition) String() string {
	s := make([]string, len(l))
	for i, a := range l {
		s[i] = fmt.Sprint(a)
	}
	return "(" + strings.Join(s, ",") + ")"
}

// Conjugate returns the lengths of the columns of the diagram.
func (l Partition) Conjugate() Partition {
	if len(l) == 0 {
		return Partition{}
	}
	c := make(Partition, l[0])
	for _, a := range l {
		for j := 0; j < a; j++ {
			c[j]++
		}
	}
	return c
}

// Dominates reports whether l ≥ m in the dominance order. Both must have
// the same size.
func (l Partition) Dominates(m Partition) bool {
	a, b := 0, 0
	for i := 0; i < len(l) || i < len(m); i++ {
		if i < len(l) {
			a += l[i]
		}
		if i < len(m) {
			b += m[i]
		}
		if a < b {
			return false
		}
	}
	return true
}

// Z returns z_λ, the product of i^{m_i} m_i! over the part sizes i.
func Z(l Partition) *big.Int {
	z := big.NewInt(1)
	count := map[int]int{}
	for _, a := range l {
		count[a]++
		z.Mul(z, big.NewInt(int64(a)))
		z.Mul(z, big.NewInt(int64(count[a])))
	}
	return z
}

// Sign returns ε_λ = (-1)^{|λ| - ℓ(λ)}.
func Sign(l Partition) int {
	if (l.Size()-len(l))%2 == 0 {
		return 1
	}
	return -1
}

// Partitions returns the partitions of n in decreasing lexicographic order,
// so (n) comes first and (1,...,1) comes last.
func Partitions(n int) []Partition {
	var out []Partition
	var rec func(rest, max int, cur Partition)
	rec = func(rest, max int, cur Partition) {
		if rest == 0 {
			out = append(out, append(Partition{}, cur...))
			return
		}
		for k := min(rest, max); k >= 1; k-- {
			rec(rest-k, k, append(cur, k))
		}
	}
	rec(n, n, Partition{})
	return out
}

func merge(a, b Partition) Partition {
	c := append(append(Partition{}, a...), b...)
	sort.Sort(sort.Reverse(sort.IntSlice(c)))
	return c
}

type term struct {
	part  Partition
	coeff *big.Rat
}

// A Func is a symmetric function with rational coefficients, stored by its
// coordinates in the power-sum basis. The zero value is the zero function.
type Func struct {
	t map[string]term
}

func (f *Func) add(l Partition, c *big.Rat) {
	if c.Sign() == 0 {
		return
	}
	if f.t == nil {
		f.t = map[string]term{}
	}
	k := l.String()
	if old, ok := f.t[k]; ok {
		s := new(big.Rat).Add(old.coeff, c)
		if s.Sign() == 0 {
			delete(f.t, k)
		} else {
			f.t[k] = term{old.part, s}
		}
		return
	}
	f.t[k] = term{append(Partition{}, l...), new(big.Rat).Set(c)}
}

// Const returns the constant function c.
func Const(c *big.Rat) Func {
	var f Func
	f.add(Partition{}, c)
	return f
}

// P returns the power sum p_k. P(0) is the constant 1.
func P(k int) Func {
	if k == 0 {
		return Const(big.NewRat(1, 1))
	}
	return PL(Partition{k})
}

// PL returns the product p_λ.
func PL(l Partition) Func {
	var f Func
	f.add(l, big.NewRat(1, 1))
	return f
}

// H returns the complete function h_n, the sum of p_λ / z_λ.
func H(n int) Func {
	var f Func
	for _, l := range Partitions(n) {
		f.add(l, new(big.Rat).SetFrac(big.NewInt(1), Z(l)))
	}
	return f
}

// E returns the elementary function e_n, the sum of ε_λ p_λ / z_λ.
func E(n int) Func {
	var f Func
	for _, l := range Partitions(n) {
		f.add(l, new(big.Rat).SetFrac(big.NewInt(int64(Sign(l))), Z(l)))
	}
	return f
}

// Product returns the product of b(λ_1), b(λ_2), ..., as for e_λ = Product(E, λ).
func Product(b func(int) Func, l Partition) Func {
	f := Const(big.NewRat(1, 1))
	for _, a := range l {
		f = f.Mul(b(a))
	}
	return f
}

// Terms returns the power-sum coordinates in decreasing order of degree,
// and inside a degree in decreasing lexicographic order.
func (f Func) Terms() ([]Partition, []*big.Rat) {
	var ls []Partition
	for _, t := range f.t {
		ls = append(ls, t.part)
	}
	sort.Slice(ls, func(i, j int) bool { return less(ls[j], ls[i]) })
	cs := make([]*big.Rat, len(ls))
	for i, l := range ls {
		cs[i] = new(big.Rat).Set(f.t[l.String()].coeff)
	}
	return ls, cs
}

// less orders by size, then lexicographically.
func less(a, b Partition) bool {
	if a.Size() != b.Size() {
		return a.Size() < b.Size()
	}
	for i := 0; i < len(a) && i < len(b); i++ {
		if a[i] != b[i] {
			return a[i] < b[i]
		}
	}
	return len(a) < len(b)
}

// Add returns f + g.
func (f Func) Add(g Func) Func {
	var s Func
	for _, t := range f.t {
		s.add(t.part, t.coeff)
	}
	for _, t := range g.t {
		s.add(t.part, t.coeff)
	}
	return s
}

// Scale returns c f.
func (f Func) Scale(c *big.Rat) Func {
	var s Func
	for _, t := range f.t {
		s.add(t.part, new(big.Rat).Mul(c, t.coeff))
	}
	return s
}

// Sub returns f - g.
func (f Func) Sub(g Func) Func { return f.Add(g.Scale(big.NewRat(-1, 1))) }

// Mul returns f g. In the power-sum basis p_λ p_μ is p of the union.
func (f Func) Mul(g Func) Func {
	var s Func
	for _, a := range f.t {
		for _, b := range g.t {
			s.add(merge(a.part, b.part), new(big.Rat).Mul(a.coeff, b.coeff))
		}
	}
	return s
}

// IsZero reports whether f = 0.
func (f Func) IsZero() bool { return len(f.t) == 0 }

// Equal reports whether f = g.
func (f Func) Equal(g Func) bool { return f.Sub(g).IsZero() }

// Omega returns ω(f). It multiplies the coordinate of p_λ by ε_λ.
func (f Func) Omega() Func {
	var s Func
	for _, t := range f.t {
		s.add(t.part, new(big.Rat).Mul(big.NewRat(int64(Sign(t.part)), 1), t.coeff))
	}
	return s
}

// Pleth returns the plethysm f[g]. It sends p_k to p_k[g], the function g
// with each p_μ changed to p_{kμ}; constants stay fixed.
func (f Func) Pleth(g Func) Func {
	pk := map[int]Func{}
	var s Func
	for _, t := range f.t {
		prod := Const(big.NewRat(1, 1))
		for _, k := range t.part {
			if _, ok := pk[k]; !ok {
				// region pleth
				var r Func
				for _, u := range g.t {
					ku := make(Partition, len(u.part))
					for i, a := range u.part {
						ku[i] = k * a
					}
					r.add(ku, u.coeff)
				}
				// endregion
				pk[k] = r
			}
			prod = prod.Mul(pk[k])
		}
		s = s.Add(prod.Scale(t.coeff))
	}
	return s
}

// Ex returns the exponential specialization: ex(f) = sum of c_n t^n, where
// c_n is the coordinate of p_1^n. The slice holds c_0, c_1, ..., c_d.
func (f Func) Ex() []*big.Rat {
	var out []*big.Rat
	for _, t := range f.t {
		ones := true
		for _, a := range t.part {
			ones = ones && a == 1
		}
		if !ones {
			continue
		}
		for len(out) <= len(t.part) {
			out = append(out, new(big.Rat))
		}
		out[len(t.part)].Add(out[len(t.part)], t.coeff)
	}
	return out
}

// Principal returns f(1, q, ..., q^{n-1}) as the list of its coefficients
// in q, from q^0 up.
func (f Func) Principal(n int) []*big.Rat {
	out := []*big.Rat{}
	for _, t := range f.t {
		poly := []*big.Rat{big.NewRat(1, 1)}
		for _, k := range t.part {
			pk := make([]*big.Rat, k*(n-1)+1)
			for i := range pk {
				pk[i] = new(big.Rat)
			}
			for i := 0; i < n; i++ {
				pk[i*k].Add(pk[i*k], big.NewRat(1, 1))
			}
			poly = polyMul(poly, pk)
		}
		for len(out) < len(poly) {
			out = append(out, new(big.Rat))
		}
		for i, c := range poly {
			out[i].Add(out[i], new(big.Rat).Mul(c, t.coeff))
		}
	}
	for len(out) > 0 && out[len(out)-1].Sign() == 0 {
		out = out[:len(out)-1]
	}
	return out
}

func polyMul(a, b []*big.Rat) []*big.Rat {
	c := make([]*big.Rat, len(a)+len(b)-1)
	for i := range c {
		c[i] = new(big.Rat)
	}
	for i, x := range a {
		for j, y := range b {
			c[i+j].Add(c[i+j], new(big.Rat).Mul(x, y))
		}
	}
	return c
}
