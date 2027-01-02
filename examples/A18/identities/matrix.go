// Package identities has the programs of A18 Chapter 8. It evaluates the standard polynomials on matrices over Z,
// finds the orders of a product of matrix units that are not zero, computes the multilinear identities of a given
// degree of M_n(Q) by linear algebra over Q, follows the elements u_i = p_i(E) x of the Weyl algebra A_1(Q) that
// defeat every identity, and tests the facts on words that the proof of Shirshov's theorem uses.
package identities

import (
	"fmt"
	"strings"
)

// Mat is an n x n matrix with integer entries. A[i*N+j] is the entry in row i+1 and column j+1. The value N = 0
// gives the zero algebra M_0, whose only element is the empty matrix. The entries are int64; the tests keep them
// small, so that no product overflows.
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

// Unit returns the matrix unit e_ij of size n, with 1 <= i, j <= n.
func Unit(n, i, j int) Mat {
	if i < 1 || i > n || j < 1 || j > n {
		panic(fmt.Sprintf("Unit(%d, %d, %d): index out of range", n, i, j))
	}
	m := Zero(n)
	m.A[(i-1)*n+(j-1)] = 1
	return m
}

// FromRows builds a matrix from its rows.
func FromRows(rows [][]int64) Mat {
	n := len(rows)
	m := Zero(n)
	for i, r := range rows {
		if len(r) != n {
			panic("FromRows: the matrix is not square")
		}
		copy(m.A[i*n:], r)
	}
	return m
}

// At returns the entry in row i and column j, with 1 <= i, j <= N.
func (a Mat) At(i, j int) int64 { return a.A[(i-1)*a.N+(j-1)] }

func same(a, b Mat) {
	if a.N != b.N {
		panic(fmt.Sprintf("sizes %d and %d differ", a.N, b.N))
	}
}

// Mul returns the product ab.
func (a Mat) Mul(b Mat) Mat {
	same(a, b)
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
	return c
}

// Add returns a + b.
func (a Mat) Add(b Mat) Mat {
	same(a, b)
	c := Zero(a.N)
	for i := range c.A {
		c.A[i] = a.A[i] + b.A[i]
	}
	return c
}

// Scale returns t a.
func (a Mat) Scale(t int64) Mat {
	c := Zero(a.N)
	for i := range c.A {
		c.A[i] = t * a.A[i]
	}
	return c
}

// Sub returns a - b.
func (a Mat) Sub(b Mat) Mat { return a.Add(b.Scale(-1)) }

// Equal reports whether a = b.
func (a Mat) Equal(b Mat) bool {
	if a.N != b.N {
		return false
	}
	for i := range a.A {
		if a.A[i] != b.A[i] {
			return false
		}
	}
	return true
}

// IsZero reports whether a = 0.
func (a Mat) IsZero() bool { return a.Equal(Zero(a.N)) }

// IsScalar reports whether a = tI for an integer t.
func (a Mat) IsScalar() bool {
	if a.N == 0 {
		return true
	}
	return a.Equal(Identity(a.N).Scale(a.A[0]))
}

// Trace returns the sum of the diagonal entries.
func (a Mat) Trace() int64 {
	var t int64
	for i := 0; i < a.N; i++ {
		t += a.A[i*a.N+i]
	}
	return t
}

func (a Mat) String() string {
	var s strings.Builder
	for i := 0; i < a.N; i++ {
		s.WriteString(fmt.Sprint(a.A[i*a.N : (i+1)*a.N]))
	}
	return s.String()
}

// Commutator returns [a, b] = ab - ba.
func Commutator(a, b Mat) Mat { return a.Mul(b).Sub(b.Mul(a)) }

// Product returns x[order[0]] x[order[1]] ... x[order[m-1]], and the identity of size n for an empty order.
func Product(n int, xs []Mat, order []int) Mat {
	p := Identity(n)
	for _, i := range order {
		p = p.Mul(xs[i])
	}
	return p
}

// Perms returns all permutations of 0, ..., m-1 in lexicographic order. The first one is the identity.
func Perms(m int) [][]int {
	var out [][]int
	p := make([]int, m)
	used := make([]bool, m)
	var rec func(k int)
	rec = func(k int) {
		if k == m {
			out = append(out, append([]int(nil), p...))
			return
		}
		for v := 0; v < m; v++ {
			if !used[v] {
				used[v] = true
				p[k] = v
				rec(k + 1)
				used[v] = false
			}
		}
	}
	rec(0)
	return out
}

// Sign returns the sign of a permutation: +1 for an even number of inversions, -1 for an odd number.
func Sign(p []int) int64 {
	s := int64(1)
	for i := range p {
		for j := i + 1; j < len(p); j++ {
			if p[i] > p[j] {
				s = -s
			}
		}
	}
	return s
}

// Eval returns the sum over all orders tau of coef(tau) x_tau(1) ... x_tau(m), a multilinear polynomial evaluated
// at the matrices xs of size n.
func Eval(n int, xs []Mat, coef func(tau []int) int64) Mat {
	s := Zero(n)
	for _, tau := range Perms(len(xs)) {
		if c := coef(tau); c != 0 {
			s = s.Add(Product(n, xs, tau).Scale(c))
		}
	}
	return s
}

// Standard returns s_m(x_1, ..., x_m), the sum of sgn(tau) x_tau(1) ... x_tau(m) over all permutations tau.
func Standard(n int, xs []Mat) Mat { return Eval(n, xs, Sign) }

// NonzeroOrders returns the orders tau, with their signs, for which x_tau(1) ... x_tau(m) is not zero.
func NonzeroOrders(n int, xs []Mat) (orders [][]int, signs []int64) {
	for _, tau := range Perms(len(xs)) {
		if !Product(n, xs, tau).IsZero() {
			orders = append(orders, tau)
			signs = append(signs, Sign(tau))
		}
	}
	return orders, signs
}

// Staircase returns the 2n-1 matrix units y_1, ..., y_(2n-1) of M_n: y_(2i-1) = e_ii and y_(2i) = e_(i,i+1). The unit
// y_l is e_(r,s) with r + s = l + 1.
func Staircase(n int) []Mat {
	var ys []Mat
	for i := 1; i <= n; i++ {
		ys = append(ys, Unit(n, i, i))
		if i < n {
			ys = append(ys, Unit(n, i, i+1))
		}
	}
	return ys
}

// Units returns the n^2 matrix units of M_n, ordered by rows: e_11, e_12, ..., e_nn.
func Units(n int) []Mat {
	var us []Mat
	for i := 1; i <= n; i++ {
		for j := 1; j <= n; j++ {
			us = append(us, Unit(n, i, j))
		}
	}
	return us
}
