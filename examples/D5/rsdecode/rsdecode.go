// Package rsdecode holds the programs of D5 Coding Theory, Chapter 8 (decoding Reed-Solomon codes). The letters are
// elements of a field of the package gf, and a polynomial is its list of coefficients, lowest first.
//
// The interface:
//
//   - codes given by points: Welch, Erasures
//   - codes given by a run of zeros (Reed-Solomon and BCH codes): Code with Syndromes, PGZ, Sugiyama and Massey
//   - sequences: Shortest, Profile
//
// Every decoder returns a codeword at distance at most t from the received word, or reports a failure. A Counter counts
// the multiplications and inversions of the field.
//
// The text prints the parts of this file between a line "// region <name>" and the next line "// endregion".
package rsdecode

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
)

// Counter computes in the field F and counts its multiplications and inversions in Ops. Additions are not counted.
type Counter struct {
	F   *gf.Field
	Ops int
}

func (c *Counter) mul(a, b int) int { c.Ops++; return c.F.Mul(a, b) }
func (c *Counter) inv(a int) int    { c.Ops++; return c.F.Inv(a) }

// eval returns p(x), by Horner's rule.
func (c *Counter) eval(p []int, x int) int {
	y := 0
	for i := len(p) - 1; i >= 0; i-- {
		y = c.F.Add(c.mul(y, x), p[i])
	}
	return y
}

func trim(p []int) []int {
	for len(p) > 0 && p[len(p)-1] == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// divMod returns the quotient and the remainder of a by b, which has a nonzero last coefficient.
func (c *Counter) divMod(a, b []int) (quo, rem []int) {
	rem = trim(slices.Clone(a))
	if len(rem) < len(b) {
		return nil, rem
	}
	quo = make([]int, len(rem)-len(b)+1)
	lead := c.inv(b[len(b)-1])
	for e := len(quo) - 1; e >= 0; e-- {
		q := c.mul(rem[e+len(b)-1], lead)
		quo[e] = q
		if q == 0 {
			continue
		}
		for i, x := range b {
			rem[e+i] = c.F.Sub(rem[e+i], c.mul(q, x))
		}
	}
	return quo, trim(rem)
}

// subMul returns a - qb.
func (c *Counter) subMul(a, q, b []int) []int {
	if len(q) == 0 || len(b) == 0 {
		return trim(slices.Clone(a))
	}
	out := make([]int, max(len(a), len(q)+len(b)-1))
	copy(out, a)
	for i, x := range q {
		if x == 0 {
			continue
		}
		for j, z := range b {
			out[i+j] = c.F.Sub(out[i+j], c.mul(x, z))
		}
	}
	return trim(out)
}

// solve returns a solution of the linear system whose rows are the coefficients and then the right side, with 0 for
// each free unknown. The flag unique is true when no unknown is free. It works in the rows of m.
func (c *Counter) solve(m [][]int, unknowns int) (x []int, ok, unique bool) {
	pivots, r := []int{}, 0
	for col := 0; col < unknowns && r < len(m); col++ {
		p := r
		for p < len(m) && m[p][col] == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[r], m[p] = m[p], m[r]
		inv := c.inv(m[r][col])
		for j := col; j <= unknowns; j++ {
			m[r][j] = c.mul(m[r][j], inv)
		}
		for i := r + 1; i < len(m); i++ {
			if q := m[i][col]; q != 0 {
				for j := col; j <= unknowns; j++ {
					m[i][j] = c.F.Sub(m[i][j], c.mul(q, m[r][j]))
				}
			}
		}
		pivots, r = append(pivots, col), r+1
	}
	for i := r; i < len(m); i++ {
		if m[i][unknowns] != 0 {
			return nil, false, false
		}
	}
	x = make([]int, unknowns)
	for i := r - 1; i >= 0; i-- {
		s := m[i][unknowns]
		for j := pivots[i] + 1; j < unknowns; j++ {
			if x[j] != 0 {
				s = c.F.Sub(s, c.mul(m[i][j], x[j]))
			}
		}
		x[pivots[i]] = s
	}
	return x, true, r == unknowns
}

// WelchPair returns a solution (E, N) of the system of Berlekamp and Welch for the points a: E is monic of degree t,
// N has degree less than t+k, and N(a_i) = y_i E(a_i) for all i. The flag is false when there is none.
func (c *Counter) WelchPair(a []int, k, t int, y []int) (e, n []int, ok bool) {
	rows := make([][]int, len(a))
	for i, x := range a {
		row := make([]int, 2*t+k+1) // the unknowns N_0, ..., N_(t+k-1), E_0, ..., E_(t-1)
		p := 1
		for j := range t + k {
			row[j] = p
			if j < t {
				row[t+k+j] = c.F.Neg(c.mul(y[i], p))
			}
			if j == t {
				row[2*t+k] = c.mul(y[i], p) // the term y_i a_i^t of the monic E
			}
			p = c.mul(p, x)
		}
		rows[i] = row
	}
	x, ok, _ := c.solve(rows, 2*t+k)
	if !ok {
		return nil, nil, false
	}
	return append(slices.Clone(x[t+k:]), 1), trim(slices.Clone(x[:t+k])), true
}

// Welch decodes y with the Reed-Solomon code of dimension k >= 1 at the points a, up to t = (n-k)/2 errors, rounded
// down. It returns the message polynomial and the codeword.
func (c *Counter) Welch(a []int, k int, y []int) (f, word []int, ok bool) {
	t := (len(a) - k) / 2
	e, n, ok := c.WelchPair(a, k, t, y)
	if !ok {
		return nil, nil, false
	}
	f, rem := c.divMod(n, e)
	if len(rem) > 0 || len(trim(f)) > k {
		return nil, nil, false
	}
	word = make([]int, len(a))
	wrong := 0
	for i, x := range a {
		word[i] = c.eval(f, x)
		if word[i] != y[i] {
			wrong++
		}
	}
	return trim(f), word, wrong <= t
}

// Erasures decodes y with the Reed-Solomon code of dimension k at the points a. The positions listed in erased hold no
// information. It deletes them and calls Welch, so it corrects e errors besides s erasures when 2e+s <= n-k.
func (c *Counter) Erasures(a []int, k int, y, erased []int) (f, word []int, ok bool) {
	var b, z []int
	for i := range a {
		if !slices.Contains(erased, i) {
			b, z = append(b, a[i]), append(z, y[i])
		}
	}
	if len(b) < k {
		return nil, nil, false
	}
	f, _, ok = c.Welch(b, k, z)
	if !ok {
		return nil, nil, false
	}
	word = make([]int, len(a))
	for i, x := range a {
		word[i] = c.eval(f, x)
	}
	return f, word, true
}

// Code is a cyclic code of length N, the order of Alpha: all words with letters in the subfield with Q elements and
// the zeros Alpha^1, ..., Alpha^R. For Q = |F| it is a Reed-Solomon code with R = N-K, else a BCH code with R = delta-1.
type Code struct {
	Counter
	Alpha, N, R, Q int
}

// NewRS returns the cyclic Reed-Solomon code of length q-1 and dimension k over f.
func NewRS(f *gf.Field, k int) *Code {
	return &Code{Counter{F: f}, f.Generator(), f.Q - 1, f.Q - 1 - k, f.Q}
}

// NewBCH returns the BCH code over the subfield with q elements whose length is the order of alpha, with the first zero
// alpha and the designed distance delta.
func NewBCH(f *gf.Field, alpha, q, delta int) *Code {
	return &Code{Counter{F: f}, alpha, f.Order(alpha), delta - 1, q}
}

// T returns the number of errors that the decoders correct.
func (c *Code) T() int { return c.R / 2 }

// Syndromes returns y(alpha^j) for j = 1, ..., r.
func (c *Code) Syndromes(y []int, r int) []int {
	s := make([]int, r)
	x := 1
	for j := range s {
		x = c.mul(x, c.Alpha)
		s[j] = c.eval(y, x)
	}
	return s
}

// PGZLocator returns the error locator polynomial for the syndromes s = (S_1, ..., S_2t): it tries v = t, t-1, ...
// until the v x v matrix of the S_(i+j-1) is nonsingular.
func (c *Counter) PGZLocator(s []int) []int {
	for v := len(s) / 2; v >= 1; v-- {
		m := make([][]int, v)
		for i := range m {
			m[i] = append(slices.Clone(s[i:i+v]), c.F.Neg(s[i+v]))
		}
		if x, _, unique := c.solve(m, v); unique {
			slices.Reverse(x) // the unknowns are Lambda_v, ..., Lambda_1
			return trim(append([]int{1}, x...))
		}
	}
	return []int{1}
}

// SugiyamaPair returns the pair (t_i, r_i) of Euclid's algorithm on x^(2t) and S(x) at the first remainder of degree
// less than t. The syndromes s have the even length 2t. For s = 0 it returns (1, 0).
func (c *Counter) SugiyamaPair(s []int) (lambda, omega []int) {
	t := len(s) / 2
	if len(trim(s)) == 0 {
		return []int{1}, nil
	}
	// region sugiyama
	r0, r1 := append(make([]int, 2*t), 1), trim(s) // x^(2t) and S(x)
	t0, t1 := []int(nil), []int{1}
	for len(r1) > t { // the degree of r1 is at least t
		quo, rem := c.divMod(r0, r1)
		r0, r1 = r1, rem
		t0, t1 = t1, c.subMul(t0, quo, t1)
	}
	// endregion
	return t1, r1
}

// Shortest returns the length and the connection polynomial (1, c_1, ..., c_L) of a shortest register that generates
// s. The list has no zeros at its end, so it can be shorter than L+1.
func (c *Counter) Shortest(s []int) (length int, conn []int) {
	l, conn, _ := c.massey(s)
	return l, conn
}

// Profile returns the linear complexity of s_0, ..., s_(N-1) for N = 1, ..., len(s).
func (c *Counter) Profile(s []int) []int {
	_, _, p := c.massey(s)
	return p
}

func (c *Counter) massey(s []int) (l int, conn, profile []int) {
	f := c.F
	C, B := []int{1}, []int{1}
	L, m, b := 0, 1, 1
	for n := range s {
		d := s[n]
		for i := 1; i < len(C); i++ {
			d = f.Add(d, c.mul(C[i], s[n-i]))
		}
		if d == 0 {
			m++
		} else {
			step := append(make([]int, m), c.mul(d, c.inv(b))) // (d/b) x^m
			next := c.subMul(C, step, B)
			if 2*L <= n {
				B, L, b, m = C, n+1-L, d, 1
			} else {
				m++
			}
			C = next
		}
		profile = append(profile, L)
	}
	return L, C, profile
}

// Forney corrects y from the locator polynomial and the evaluator polynomial, which may have a common nonzero constant
// factor. It fails unless lambda has as many simple roots alpha^(-i) as its degree, all error values are nonzero letters of
// the small field, and the result has all R zeros.
func (c *Code) Forney(y, lambda, omega []int) ([]int, bool) {
	w := len(lambda) - 1
	if w > c.T() || lambda[0] == 0 {
		return nil, false
	}
	f := c.F
	deriv := make([]int, w)
	for i := 1; i <= w; i++ {
		for range i % f.P { // i as an element of the field
			deriv[i-1] = f.Add(deriv[i-1], lambda[i])
		}
	}
	word, found := slices.Clone(y), 0
	x, back := 1, c.inv(c.Alpha)
	for i := range y { // Chien search: x = alpha^(-i)
		if c.eval(lambda, x) == 0 {
			found++
			d := c.eval(deriv, x)
			if d == 0 { // a multiple root
				return nil, false
			}
			e := f.Neg(c.mul(c.eval(omega, x), c.inv(d)))
			word[i] = f.Sub(y[i], e)
			if e == 0 || !f.InSubfield(word[i], c.Q) {
				return nil, false
			}
		}
		x = c.mul(x, back)
	}
	if found != w {
		return nil, false
	}
	for _, s := range c.Syndromes(word, c.R) {
		if s != 0 {
			return nil, false
		}
	}
	return word, true
}

// omega returns lambda S modulo x^(2t).
func (c *Counter) omega(lambda, s []int) []int {
	out := make([]int, len(s))
	for i, x := range lambda {
		for j := 0; i+j < len(s); j++ {
			out[i+j] = c.F.Add(out[i+j], c.mul(x, s[j]))
		}
	}
	return trim(out)
}

// PGZ decodes y by the method of Peterson, Gorenstein and Zierler.
func (c *Code) PGZ(y []int) ([]int, bool) {
	s := c.Syndromes(y, 2*c.T())
	l := c.PGZLocator(s)
	return c.Forney(y, l, c.omega(l, s))
}

// Sugiyama decodes y by Euclid's algorithm.
func (c *Code) Sugiyama(y []int) ([]int, bool) {
	l, o := c.SugiyamaPair(c.Syndromes(y, 2*c.T()))
	return c.Forney(y, l, o)
}

// Massey decodes y by the algorithm of Berlekamp and Massey.
func (c *Code) Massey(y []int) ([]int, bool) {
	s := c.Syndromes(y, 2*c.T())
	length, l := c.Shortest(s)
	if length != len(l)-1 {
		return nil, false
	}
	return c.Forney(y, l, c.omega(l, s))
}
