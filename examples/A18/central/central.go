// Package central has the programs of A18 Chapter 9. It builds Formanek's central polynomial G_n, the sum of the
// basic polynomial g over the n rotations of y_1, ..., y_n, evaluates it on matrices over Z and over Z/m, and
// counts the lists of matrix units on which it is not zero. The polynomial is linear in y_1, ..., y_n, so its
// values on matrix units decide its values on all matrices for a fixed x.
package central

import (
	"fmt"
	"sort"
)

// Mat is an n x n matrix with integer entries. A[i*N+j] is the entry in row i+1 and column j+1.
type Mat struct {
	N int
	A []int64
}

// Zero returns the zero matrix of size n.
func Zero(n int) Mat { return Mat{N: n, A: make([]int64, n*n)} }

// Identity returns the identity matrix of size n.
func Identity(n int) Mat {
	m := Zero(n)
	for i := 0; i < n; i++ {
		m.A[i*n+i] = 1
	}
	return m
}

// Unit returns the matrix unit E_{ij} of size n, with 0-based indices i and j.
func Unit(n, i, j int) Mat {
	m := Zero(n)
	m.A[i*n+j] = 1
	return m
}

// Ring is Z/M for M >= 1, and Z for M = 0. The value M = 1 gives the zero ring.
type Ring struct{ M int64 }

// Red reduces v into the range 0, ..., M-1 when M >= 1, and leaves v as it is for Z.
func (r Ring) Red(v int64) int64 {
	if r.M == 0 {
		return v
	}
	v %= r.M
	if v < 0 {
		v += r.M
	}
	return v
}

// Reduce reduces every entry of a.
func (r Ring) Reduce(a Mat) Mat {
	b := Zero(a.N)
	for i, v := range a.A {
		b.A[i] = r.Red(v)
	}
	return b
}

// Mul returns the product ab over the ring.
func (r Ring) Mul(a, b Mat) Mat {
	n := a.N
	c := Zero(n)
	for i := 0; i < n; i++ {
		for l := 0; l < n; l++ {
			x := a.A[i*n+l]
			if x == 0 {
				continue
			}
			for j := 0; j < n; j++ {
				c.A[i*n+j] += x * b.A[l*n+j]
			}
		}
	}
	return r.Reduce(c)
}

// Add returns a + b over the ring.
func (r Ring) Add(a, b Mat) Mat {
	c := Zero(a.N)
	for i := range a.A {
		c.A[i] = a.A[i] + b.A[i]
	}
	return r.Reduce(c)
}

// Scale returns v a over the ring.
func (r Ring) Scale(v int64, a Mat) Mat {
	c := Zero(a.N)
	for i := range a.A {
		c.A[i] = v * a.A[i]
	}
	return r.Reduce(c)
}

// Comm returns the commutator [a, b] = ab - ba.
func (r Ring) Comm(a, b Mat) Mat { return r.Add(r.Mul(a, b), r.Scale(-1, r.Mul(b, a))) }

// IsZero says whether every entry is 0 in the ring.
func (r Ring) IsZero(a Mat) bool {
	for _, v := range a.A {
		if r.Red(v) != 0 {
			return false
		}
	}
	return true
}

// IsScalar says whether a is a scalar matrix cI in the ring, and returns c.
func (r Ring) IsScalar(a Mat) (bool, int64) {
	n := a.N
	if n == 0 {
		return true, 0
	}
	c := r.Red(a.A[0])
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			v := r.Red(a.A[i*n+j])
			if (i == j && v != c) || (i != j && v != 0) {
				return false, 0
			}
		}
	}
	return true, c
}

// Poly is a polynomial with integer coefficients in commuting variables t_1, ..., t_V. The key is the list of
// exponents, written as a string by Key, and the value is the coefficient.
type Poly struct {
	V int
	C map[string]int64
	E map[string][]int
}

// Key writes a list of exponents as a string.
func Key(e []int) string { return fmt.Sprint(e) }

// Const returns the constant polynomial c in v variables.
func Const(v int, c int64) Poly {
	p := Poly{V: v, C: map[string]int64{}, E: map[string][]int{}}
	e := make([]int, v)
	p.C[Key(e)] = c
	p.E[Key(e)] = e
	return p
}

// MulDiff returns p (t_a - t_b), with 0-based variable indices a and b.
func (p Poly) MulDiff(a, b int) Poly {
	q := Poly{V: p.V, C: map[string]int64{}, E: map[string][]int{}}
	for k, c := range p.C {
		for s, idx := range [2]int{a, b} {
			e := append([]int(nil), p.E[k]...)
			e[idx]++
			kk := Key(e)
			sign := int64(1)
			if s == 1 {
				sign = -1
			}
			q.C[kk] += sign * c
			q.E[kk] = e
			if q.C[kk] == 0 {
				delete(q.C, kk)
				delete(q.E, kk)
			}
		}
	}
	return q
}

// Keys returns the keys of the monomials with a nonzero coefficient, in a fixed order.
func (p Poly) Keys() []string {
	ks := make([]string, 0, len(p.C))
	for k := range p.C {
		ks = append(ks, k)
	}
	sort.Strings(ks)
	return ks
}

// Value returns p(lambda) in the ring.
func (p Poly) Value(r Ring, lambda []int64) int64 {
	var s int64
	for _, k := range p.Keys() {
		t := p.C[k]
		for i, d := range p.E[k] {
			for j := 0; j < d; j++ {
				t = r.Red(t * lambda[i])
			}
		}
		s = r.Red(s + r.Red(t))
	}
	return s
}

// FormanekP returns the commutative polynomial of Section 9.3 in t_1, ..., t_{n+1}:
// p = prod_{i=2}^{n} (t_1 - t_i)(t_{n+1} - t_i) * prod_{2 <= i < j <= n} (t_i - t_j)^2.
// With 0-based indices t_1 is variable 0 and t_{n+1} is variable n.
func FormanekP(n int) Poly {
	p := Const(n+1, 1)
	for i := 1; i < n; i++ {
		p = p.MulDiff(0, i).MulDiff(n, i)
	}
	for i := 1; i < n; i++ {
		for j := i + 1; j < n; j++ {
			p = p.MulDiff(i, j).MulDiff(i, j)
		}
	}
	return p
}

// Discriminant returns prod_{i<j} (lambda_i - lambda_j)^2 in the ring.
func Discriminant(r Ring, lambda []int64) int64 {
	d := int64(1)
	for i := range lambda {
		for j := i + 1; j < len(lambda); j++ {
			v := r.Red(lambda[i] - lambda[j])
			d = r.Red(d * r.Red(v*v))
		}
	}
	return d
}

// Powers returns x^0, ..., x^m.
func Powers(r Ring, x Mat, m int) []Mat {
	ps := []Mat{r.Reduce(Identity(x.N))}
	for i := 1; i <= m; i++ {
		ps = append(ps, r.Mul(ps[i-1], x))
	}
	return ps
}

// Term is one monomial c t^e of a polynomial.
type Term struct {
	E []int
	C int64
}

// Terms returns the monomials of p in a fixed order.
func (p Poly) Terms() []Term {
	var ts []Term
	for _, k := range p.Keys() {
		ts = append(ts, Term{E: p.E[k], C: p.C[k]})
	}
	return ts
}

// Rotate returns the list ys read from place j on, cyclically: y_{j+1}, ..., y_n, y_1, ..., y_j in 1-based terms.
func Rotate[T any](ys []T, j int) []T {
	n := len(ys)
	out := make([]T, n)
	for i := 0; i < n; i++ {
		out[i] = ys[(i+j)%n]
	}
	return out
}

// EvalBasic returns g(x; y_1, ..., y_n) = sum_e c_e x^{e_1} y_1 x^{e_2} y_2 ... y_n x^{e_{n+1}}, where p = sum_e
// c_e t^e. The argument pw holds the powers of x, from Powers.
func EvalBasic(r Ring, ts []Term, pw []Mat, ys []Mat) Mat {
	s := Zero(pw[0].N)
	for _, tm := range ts {
		t := pw[tm.E[0]]
		for j, y := range ys {
			t = r.Mul(r.Mul(t, y), pw[tm.E[j+1]])
		}
		s = r.Add(s, r.Scale(tm.C, t))
	}
	return s
}

// EvalG returns Formanek's polynomial G(x; y_1, ..., y_n), the sum of g over the n rotations of the list ys, for
// the rotations in the list rots. The full polynomial uses rots = 0, ..., n-1; the tests leave one out.
func EvalG(r Ring, ts []Term, pw []Mat, ys []Mat, rots []int) Mat {
	s := Zero(pw[0].N)
	for _, j := range rots {
		s = r.Add(s, EvalBasic(r, ts, pw, Rotate(ys, j)))
	}
	return s
}

// AllRots returns 0, ..., n-1.
func AllRots(n int) []int {
	rs := make([]int, n)
	for i := range rs {
		rs[i] = i
	}
	return rs
}

// BasicUnits returns g at x and y_j = E_{a_j b_j}, computed entry by entry from the powers of x: the entry (i, l)
// is sum_e c_e (x^{e_1})_{i a_1} (x^{e_2})_{b_1 a_2} ... (x^{e_{n+1}})_{b_n l}. It adds the value to out.
func BasicUnits(r Ring, ts []Term, pw []Mat, a, b []int, out Mat) {
	size := pw[0].N
	last := len(a)
	for _, tm := range ts {
		mid := r.Red(tm.C)
		for j := 1; j < last && mid != 0; j++ {
			mid = r.Red(mid * pw[tm.E[j]].A[b[j-1]*size+a[j]])
		}
		if mid == 0 {
			continue
		}
		for i := 0; i < size; i++ {
			left := r.Red(mid * pw[tm.E[0]].A[i*size+a[0]])
			if left == 0 {
				continue
			}
			row := pw[tm.E[last]].A[b[last-1]*size:]
			for l := 0; l < size; l++ {
				out.A[i*size+l] = r.Red(out.A[i*size+l] + left*row[l])
			}
		}
	}
}

// GUnits returns G at x and y_j = E_{a_j b_j}, summed over the rotations in rots.
func GUnits(r Ring, ts []Term, pw []Mat, a, b []int, rots []int) Mat {
	out := Zero(pw[0].N)
	for _, j := range rots {
		BasicUnits(r, ts, pw, Rotate(a, j), Rotate(b, j), out)
	}
	return out
}

// UnitTuples calls f for every list of n matrix units E_{a_1 b_1}, ..., E_{a_n b_n} of size m.
func UnitTuples(m, n int, f func(a, b []int)) {
	a, b := make([]int, n), make([]int, n)
	var rec func(j int)
	rec = func(j int) {
		if j == n {
			f(a, b)
			return
		}
		for u := 0; u < m; u++ {
			for v := 0; v < m; v++ {
				a[j], b[j] = u, v
				rec(j + 1)
			}
		}
	}
	rec(0)
}

// Companion returns the companion matrix of t^n + c_{n-1} t^{n-1} + ... + c_0: ones below the diagonal and the
// last column -c_0, ..., -c_{n-1}. The list c has n entries.
func Companion(r Ring, c []int64) Mat {
	n := len(c)
	x := Zero(n)
	for i := 1; i < n; i++ {
		x.A[i*n+i-1] = 1
	}
	for i := 0; i < n; i++ {
		x.A[i*n+n-1] = -c[i]
	}
	return r.Reduce(x)
}

// SeparableCompanion returns the companion matrix of Section 9.2 over F_p: of t^n - 1 when p does not divide n,
// and of t^n - t when p divides n.
func SeparableCompanion(p int64, n int) Mat {
	c := make([]int64, n)
	if int64(n)%p != 0 {
		c[0] = -1
	} else {
		c[1%n] = -1
	}
	return Companion(Ring{M: p}, c)
}

// NonzeroUnitCount returns the number of lists of n matrix units of size n on which G_n(x; ...) is not 0, and
// the number of all lists.
func NonzeroUnitCount(r Ring, x Mat, n int) (int, int) {
	ts := FormanekP(n).Terms()
	pw := Powers(r, x, n*(n-1))
	rots := AllRots(n)
	cnt, all := 0, 0
	UnitTuples(x.N, n, func(a, b []int) {
		all++
		if !r.IsZero(GUnits(r, ts, pw, a, b, rots)) {
			cnt++
		}
	})
	return cnt, all
}

// CentralOnUnits says whether G_n(x; E_{a_1 b_1}, ..., E_{a_n b_n}) is a scalar matrix for every list of matrix
// units of the size of x, where G_n sums g over the rotations in rots. By linearity in the y_j this says that
// G_n(x; y) is scalar for all y.
func CentralOnUnits(r Ring, p Poly, x Mat, n int, rots []int) bool {
	pw := Powers(r, x, n*(n-1))
	ts := p.Terms()
	ok := true
	UnitTuples(x.N, n, func(a, b []int) {
		if !ok {
			return
		}
		if s, _ := r.IsScalar(GUnits(r, ts, pw, a, b, rots)); !s {
			ok = false
		}
	})
	return ok
}

// AllMatrices calls f for every n x n matrix over Z/m.
func AllMatrices(m int64, n int, f func(x Mat)) {
	x := Zero(n)
	var rec func(i int)
	rec = func(i int) {
		if i == n*n {
			f(x)
			return
		}
		for v := int64(0); v < m; v++ {
			x.A[i] = v
			rec(i + 1)
		}
	}
	rec(0)
}
