// Package cartan computes with generalized Cartan matrices: the type (finite, affine or indefinite) in two exact
// ways, the symmetrization, the matrices of the finite and affine lists, the marks and comarks, and the hyperbolic
// matrices. All arithmetic is exact.
package cartan

import (
	"fmt"
	"math/big"
	"sort"
)

// This file serves A20, Chapter 1, "Generalized Cartan matrices".

// Matrix is a square matrix of integers. Place (i, j) of a generalized Cartan matrix holds a_ij = <alpha_i^vee,
// alpha_j>. For a matrix of finite type this is the transpose of the Cartan matrix of A9.
type Matrix [][]int

// Type is the type of an indecomposable generalized Cartan matrix.
type Type int

const (
	Finite Type = iota
	Affine
	Indefinite
)

func (t Type) String() string { return [...]string{"finite", "affine", "indefinite"}[t] }

// Diag2 returns the n by n matrix with 2 on the diagonal and 0 elsewhere.
func Diag2(n int) Matrix {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]int, n)
		a[i][i] = 2
	}
	return a
}

// Join sets a_ij = x and a_ji = y.
func (a Matrix) Join(i, j, x, y int) Matrix {
	a[i][j], a[j][i] = x, y
	return a
}

// IsGCM reports whether a is a generalized Cartan matrix.
func IsGCM(a Matrix) bool {
	for i := range a {
		if len(a[i]) != len(a) {
			return false
		}
		for j := range a {
			switch {
			case i == j && a[i][j] != 2:
				return false
			case i != j && a[i][j] > 0:
				return false
			case i != j && (a[i][j] == 0) != (a[j][i] == 0):
				return false
			}
		}
	}
	return true
}

// Transpose returns the transpose of a.
func Transpose(a Matrix) Matrix {
	t := Diag2(len(a))
	for i := range a {
		for j := range a {
			t[i][j] = a[j][i]
		}
	}
	return t
}

// Sub returns the principal submatrix of a on the indices idx, in that order.
func Sub(a Matrix, idx []int) Matrix {
	s := Diag2(len(idx))
	for i, p := range idx {
		for j, q := range idx {
			s[i][j] = a[p][q]
		}
	}
	return s
}

// Components returns the vertex sets of the connected components of the diagram of a.
func Components(a Matrix) [][]int {
	seen := make([]bool, len(a))
	var out [][]int
	for s := range a {
		if seen[s] {
			continue
		}
		seen[s] = true
		comp, stack := []int{}, []int{s}
		for len(stack) > 0 {
			i := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			comp = append(comp, i)
			for j := range a {
				if j != i && a[i][j] != 0 && !seen[j] {
					seen[j] = true
					stack = append(stack, j)
				}
			}
		}
		sort.Ints(comp)
		out = append(out, comp)
	}
	return out
}

// Connected reports whether the diagram of a is connected, that is, whether a is indecomposable.
func Connected(a Matrix) bool { return len(a) > 0 && len(Components(a)) == 1 }

// Det returns the determinant of a, by fraction-free elimination.
func Det(a Matrix) *big.Int {
	n := len(a)
	if n == 0 {
		return big.NewInt(1)
	}
	m := make([][]*big.Int, n)
	for i := range a {
		m[i] = make([]*big.Int, n)
		for j := range a {
			m[i][j] = big.NewInt(int64(a[i][j]))
		}
	}
	sign, prev := 1, big.NewInt(1)
	for k := 0; k < n-1; k++ {
		if m[k][k].Sign() == 0 {
			r := k + 1
			for r < n && m[r][k].Sign() == 0 {
				r++
			}
			if r == n {
				return new(big.Int)
			}
			m[k], m[r] = m[r], m[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				x := new(big.Int).Mul(m[i][j], m[k][k])
				x.Sub(x, new(big.Int).Mul(m[i][k], m[k][j]))
				m[i][j] = x.Quo(x, prev)
			}
		}
		prev = m[k][k]
	}
	d := new(big.Int).Set(m[n-1][n-1])
	if sign < 0 {
		d.Neg(d)
	}
	return d
}

func bits(mask, n int) []int {
	var s []int
	for i := range n {
		if mask>>i&1 == 1 {
			s = append(s, i)
		}
	}
	return s
}

// MinorsPositive reports whether every principal minor of a is positive. For a generalized Cartan matrix this holds
// exactly when every component of its diagram is of finite type.
func MinorsPositive(a Matrix) bool {
	n := len(a)
	for mask := 1; mask < 1<<n; mask++ {
		if Det(Sub(a, bits(mask, n))).Sign() <= 0 {
			return false
		}
	}
	return true
}

// TypeByMinors returns the type of an indecomposable generalized Cartan matrix by its principal minors: finite when
// all are positive, affine when det a = 0 and all proper ones are positive, and indefinite otherwise.
func TypeByMinors(a Matrix) Type {
	n := len(a)
	for mask := 1; mask < 1<<n-1; mask++ {
		if Det(Sub(a, bits(mask, n))).Sign() <= 0 {
			return Indefinite
		}
	}
	switch Det(a).Sign() {
	case 1:
		return Finite
	case 0:
		return Affine
	}
	return Indefinite
}

// poly is a polynomial with rational coefficients, constant term first.
type poly []*big.Rat

func (p poly) trim() poly {
	for len(p) > 0 && p[len(p)-1].Sign() == 0 {
		p = p[:len(p)-1]
	}
	return p
}

func (p poly) eval(x *big.Rat) *big.Rat {
	v := new(big.Rat)
	for i := len(p) - 1; i >= 0; i-- {
		v.Mul(v, x)
		v.Add(v, p[i])
	}
	return v
}

func (p poly) deriv() poly {
	var d poly
	for i := 1; i < len(p); i++ {
		d = append(d, new(big.Rat).Mul(p[i], big.NewRat(int64(i), 1)))
	}
	return d.trim()
}

// divLinear returns p / (t - x) for a root x of p.
func (p poly) divLinear(x *big.Rat) poly {
	q := make(poly, len(p)-1)
	carry := new(big.Rat)
	for i := len(p) - 1; i >= 1; i-- {
		carry = new(big.Rat).Add(p[i], new(big.Rat).Mul(carry, x))
		q[i-1] = carry
	}
	return q
}

// rem returns the remainder of p on division by q.
func (p poly) rem(q poly) poly {
	r := make(poly, len(p))
	for i := range p {
		r[i] = new(big.Rat).Set(p[i])
	}
	r = r.trim()
	for len(r) >= len(q) && len(r) > 0 {
		c := new(big.Rat).Quo(r[len(r)-1], q[len(q)-1])
		s := len(r) - len(q)
		for i := range q {
			r[s+i].Sub(r[s+i], new(big.Rat).Mul(c, q[i]))
		}
		r = r.trim()
	}
	return r
}

// rootsAbove returns the number of distinct real roots of p that are larger than x, by Sturm's theorem. It needs
// p(x) != 0.
func rootsAbove(p poly, x *big.Rat) int {
	seq := []poly{p.trim(), p.deriv()}
	for len(seq[len(seq)-1]) > 0 {
		r := seq[len(seq)-2].rem(seq[len(seq)-1])
		for _, c := range r {
			c.Neg(c)
		}
		seq = append(seq, r)
	}
	seq = seq[:len(seq)-1]
	changes := func(sign func(poly) int) int {
		n, last := 0, 0
		for _, q := range seq {
			if s := sign(q); s != 0 {
				if last != 0 && s != last {
					n++
				}
				last = s
			}
		}
		return n
	}
	atX := changes(func(q poly) int { return q.eval(x).Sign() })
	atInf := changes(func(q poly) int { return q[len(q)-1].Sign() })
	return atX - atInf
}

// CharPolyN returns the characteristic polynomial det(tI - N) of N = 2I - a, by the method of Faddeev and LeVerrier.
func CharPolyN(a Matrix) poly {
	n := len(a)
	nm := make([][]*big.Rat, n)
	for i := range a {
		nm[i] = make([]*big.Rat, n)
		for j := range a {
			nm[i][j] = big.NewRat(int64(-a[i][j]), 1)
		}
		nm[i][i] = big.NewRat(int64(2-a[i][i]), 1)
	}
	mul := func(x, y [][]*big.Rat) [][]*big.Rat {
		z := make([][]*big.Rat, n)
		for i := range z {
			z[i] = make([]*big.Rat, n)
			for j := range z {
				s := new(big.Rat)
				for k := range z {
					s.Add(s, new(big.Rat).Mul(x[i][k], y[k][j]))
				}
				z[i][j] = s
			}
		}
		return z
	}
	c := make(poly, n+1)
	c[n] = big.NewRat(1, 1)
	m := make([][]*big.Rat, n)
	for i := range m {
		m[i] = make([]*big.Rat, n)
		for j := range m {
			m[i][j] = new(big.Rat)
		}
	}
	for k := 1; k <= n; k++ {
		m = mul(nm, m)
		for i := range m {
			m[i][i].Add(m[i][i], c[n-k+1])
		}
		p := mul(nm, m)
		t := new(big.Rat)
		for i := range p {
			t.Add(t, p[i][i])
		}
		c[n-k] = t.Mul(t, big.NewRat(-1, int64(k)))
	}
	return c
}

// TypeByPerron returns the type of an indecomposable generalized Cartan matrix by the Perron root r of N = 2I - a:
// finite when r < 2, affine when r = 2, indefinite when r > 2. The Perron root is the largest real root of
// det(tI - N), so the program counts the real roots in [2, infinity) exactly.
func TypeByPerron(a Matrix) Type {
	if !IsGCM(a) || !Connected(a) {
		panic(fmt.Sprintf("cartan: %v is no indecomposable generalized Cartan matrix", a))
	}
	if len(a) == 1 {
		return Finite
	}
	// region perron
	two := big.NewRat(2, 1)
	p, atTwo := CharPolyN(a), 0
	for p.eval(two).Sign() == 0 {
		p, atTwo = p.divLinear(two), atTwo+1
	}
	switch {
	case rootsAbove(p, two) > 0:
		return Indefinite
	case atTwo > 0:
		return Affine
	}
	return Finite
	// endregion
}

// Symmetrize returns d with a_ij d_j = a_ji d_i for all i and j, so that a = DB with D = diag(d) and B symmetric,
// b_ij = a_ij / d_i. The first vertex of each component gets d = 1. The second value is false if no such d exists.
func Symmetrize(a Matrix) ([]*big.Rat, bool) {
	n := len(a)
	d := make([]*big.Rat, n)
	// region symmetrize
	for s := range n {
		if d[s] != nil {
			continue
		}
		d[s] = big.NewRat(1, 1)
		queue := []int{s}
		for len(queue) > 0 {
			i := queue[0]
			queue = queue[1:]
			for j := range n {
				if j != i && a[i][j] != 0 && d[j] == nil {
					d[j] = new(big.Rat).Mul(d[i], big.NewRat(int64(a[j][i]), int64(a[i][j])))
					queue = append(queue, j)
				}
			}
		}
	}
	for i := range n {
		for j := range n {
			l := new(big.Rat).Mul(big.NewRat(int64(a[i][j]), 1), d[j])
			r := new(big.Rat).Mul(big.NewRat(int64(a[j][i]), 1), d[i])
			if l.Cmp(r) != 0 {
				return nil, false
			}
		}
	}
	// endregion
	return d, true
}

// Kernel returns the vector v with a v = 0 whose entries are integers with greatest common divisor 1 and whose
// first nonzero entry is positive. The second value is false unless the kernel of a is a line.
func Kernel(a Matrix) ([]int, bool) {
	n := len(a)
	m := make([][]*big.Rat, n)
	for i := range a {
		m[i] = make([]*big.Rat, n)
		for j := range a {
			m[i][j] = big.NewRat(int64(a[i][j]), 1)
		}
	}
	var pivots []int
	row := 0
	for col := 0; col < n && row < n; col++ {
		r := row
		for r < n && m[r][col].Sign() == 0 {
			r++
		}
		if r == n {
			continue
		}
		m[row], m[r] = m[r], m[row]
		inv := new(big.Rat).Inv(m[row][col])
		for j := range n {
			m[row][j].Mul(m[row][j], inv)
		}
		for i := range n {
			if i != row && m[i][col].Sign() != 0 {
				f := new(big.Rat).Set(m[i][col])
				for j := range n {
					m[i][j].Sub(m[i][j], new(big.Rat).Mul(f, m[row][j]))
				}
			}
		}
		pivots = append(pivots, col)
		row++
	}
	if len(pivots) != n-1 {
		return nil, false
	}
	free := 0
	for k, p := range pivots {
		if p != k {
			break
		}
		free = k + 1
	}
	v := make([]*big.Rat, n)
	v[free] = big.NewRat(1, 1)
	for k, p := range pivots {
		v[p] = new(big.Rat).Neg(m[k][free])
	}
	lcm := big.NewInt(1)
	for _, x := range v {
		g := new(big.Int).GCD(nil, nil, lcm, x.Denom())
		lcm.Mul(lcm, new(big.Int).Quo(x.Denom(), g))
	}
	out := make([]int, n)
	g := 0
	for i, x := range v {
		y := new(big.Int).Mul(x.Num(), new(big.Int).Quo(lcm, x.Denom()))
		out[i] = int(y.Int64())
		g = gcd(g, out[i])
	}
	sign := 1
	for _, x := range out {
		if x != 0 {
			if x < 0 {
				sign = -1
			}
			break
		}
	}
	for i := range out {
		out[i] = sign * out[i] / g
	}
	return out, true
}

func gcd(a, b int) int {
	if a < 0 {
		a = -a
	}
	if b < 0 {
		b = -b
	}
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Marks returns the marks a_i and the comarks a_i^vee of an affine matrix: the kernel vectors of a and of its
// transpose, with positive integer entries and greatest common divisor 1.
func Marks(a Matrix) (marks, comarks []int) {
	// region marks
	marks, ok1 := Kernel(a)
	comarks, ok2 := Kernel(Transpose(a))
	// endregion
	if !ok1 || !ok2 {
		panic("cartan: the kernel is not a line")
	}
	return marks, comarks
}

// Sum returns the sum of the entries of v. For the marks it is the Coxeter number h, for the comarks the dual
// Coxeter number h^vee.
func Sum(v []int) int {
	s := 0
	for _, x := range v {
		s += x
	}
	return s
}

// Hyperbolic reports whether a is hyperbolic: indecomposable of indefinite type, with every proper connected
// principal submatrix of finite or affine type. It is enough to look at the components left when one vertex goes.
func Hyperbolic(a Matrix) bool {
	if !Connected(a) || TypeByPerron(a) != Indefinite {
		return false
	}
	n := len(a)
	for i := range n {
		var rest []int
		for j := range n {
			if j != i {
				rest = append(rest, j)
			}
		}
		b := Sub(a, rest)
		for _, c := range Components(b) {
			if TypeByPerron(Sub(b, c)) == Indefinite {
				return false
			}
		}
	}
	return true
}

// All calls f on each n by n generalized Cartan matrix with off-diagonal entries in [low, 0].
func All(n, low int, f func(Matrix)) {
	var pairs [][2]int
	for i := range n {
		for j := i + 1; j < n; j++ {
			pairs = append(pairs, [2]int{i, j})
		}
	}
	a := Diag2(n)
	var rec func(k int)
	rec = func(k int) {
		if k == len(pairs) {
			c := Diag2(n)
			for i := range a {
				copy(c[i], a[i])
			}
			f(c)
			return
		}
		i, j := pairs[k][0], pairs[k][1]
		a.Join(i, j, 0, 0)
		rec(k + 1)
		for x := -1; x >= low; x-- {
			for y := -1; y >= low; y-- {
				a.Join(i, j, x, y)
				rec(k + 1)
			}
		}
		a.Join(i, j, 0, 0)
	}
	rec(0)
}

// Isomorphic reports whether b = P a P^T for a permutation matrix P, that is, whether a and b have the same diagram
// up to a renumbering of the vertices.
func Isomorphic(a, b Matrix) bool {
	n := len(a)
	if len(b) != n {
		return false
	}
	p := make([]int, n)
	used := make([]bool, n)
	var rec func(i int) bool
	rec = func(i int) bool {
		if i == n {
			return true
		}
		for v := range n {
			if used[v] {
				continue
			}
			ok := true
			for k := 0; k < i && ok; k++ {
				ok = a[i][k] == b[v][p[k]] && a[k][i] == b[p[k]][v]
			}
			if ok {
				p[i], used[v] = v, true
				if rec(i + 1) {
					return true
				}
				used[v] = false
			}
		}
		return false
	}
	return rec(0)
}

// Classes returns one matrix of each isomorphism class among ms, in the order of first appearance.
func Classes(ms []Matrix) []Matrix {
	var out []Matrix
	for _, m := range ms {
		dup := false
		for _, r := range out {
			if Isomorphic(m, r) {
				dup = true
				break
			}
		}
		if !dup {
			out = append(out, m)
		}
	}
	return out
}
