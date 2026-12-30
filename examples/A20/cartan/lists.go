package cartan

import (
	"fmt"
	"math/big"
)

// This file serves A20, Chapter 1, "Generalized Cartan matrices": the matrices of the finite and the affine lists.
// The vertices are numbered from 0 in the program; the text numbers them from 1, and an affine matrix has its
// extra vertex alpha_0 first.

func chain(n int) Matrix {
	a := Diag2(n)
	for i := 0; i+1 < n; i++ {
		a.Join(i, i+1, -1, -1)
	}
	return a
}

// A returns A_n, for n >= 1.
func A(n int) Matrix { return chain(n) }

// B returns B_n, for n >= 2. The last root is short, so a_{n,n-1} = -2.
func B(n int) Matrix { return chain(n).Join(n-1, n-2, -2, -1) }

// C returns C_n, for n >= 2. The last root is long, so a_{n-1,n} = -2.
func C(n int) Matrix { return chain(n).Join(n-2, n-1, -2, -1) }

// D returns D_n, for n >= 3: a chain of n - 1 vertices, and vertex n joined to vertex n - 2.
func D(n int) Matrix {
	a := chain(n - 1)
	b := Diag2(n)
	for i := range a {
		copy(b[i], a[i])
	}
	return b.Join(n-1, n-3, -1, -1)
}

// E returns E_n, for n >= 3, in the numbering of Bourbaki: the chain 1, 3, 4, ..., n and the vertex 2 joined to 4.
// E_3 is A_2 + A_1, E_4 = A_4, E_5 = D_5, E_9 = E_8^(1), and E_10 is hyperbolic.
func E(n int) Matrix {
	a := Diag2(n).Join(0, 2, -1, -1)
	if n >= 4 {
		a.Join(1, 3, -1, -1)
	}
	for i := 2; i+1 < n; i++ {
		a.Join(i, i+1, -1, -1)
	}
	return a
}

// F4 returns F_4: the roots 1 and 2 are long, 3 and 4 short.
func F4() Matrix { return chain(4).Join(2, 1, -2, -1) }

// G2 returns G_2: the root 1 is short, the root 2 long.
func G2() Matrix { return Diag2(2).Join(0, 1, -3, -1) }

// Named is a matrix with its name.
type Named struct {
	Name string
	M    Matrix
}

// FiniteList returns the connected matrices of finite type of size n in the classification, with B_2 = C_2 listed
// once as B_2.
func FiniteList(n int) []Named {
	l := []Named{{fmt.Sprint("A_", n), A(n)}}
	if n >= 2 {
		l = append(l, Named{fmt.Sprint("B_", n), B(n)})
	}
	if n >= 3 {
		l = append(l, Named{fmt.Sprint("C_", n), C(n)})
	}
	if n >= 4 {
		l = append(l, Named{fmt.Sprint("D_", n), D(n)})
	}
	switch n {
	case 2:
		l = append(l, Named{"G_2", G2()})
	case 4:
		l = append(l, Named{"F_4", F4()})
	case 6, 7, 8:
		l = append(l, Named{fmt.Sprint("E_", n), E(n)})
	}
	return l
}

// PositiveRoots returns the positive roots of a matrix of finite type, as vectors of coefficients in the simple
// roots, level by level, by the string rule: if beta - p alpha_i, ..., beta + q alpha_i is the alpha_i-string
// through beta, then p - q = <alpha_i^vee, beta> = sum_j a_ij beta_j.
func PositiveRoots(a Matrix) [][]int {
	n := len(a)
	have := map[string]bool{}
	var level, all [][]int
	for i := range n {
		e := make([]int, n)
		e[i] = 1
		level = append(level, e)
		have[fmt.Sprint(e)] = true
	}
	for len(level) > 0 {
		all = append(all, level...)
		var next [][]int
		for _, b := range level {
			for i := range n {
				p := 0
				for {
					c := append([]int(nil), b...)
					c[i] -= p + 1
					if !have[fmt.Sprint(c)] {
						break
					}
					p++
				}
				pair := 0
				for j := range n {
					pair += a[i][j] * b[j]
				}
				if p-pair > 0 {
					c := append([]int(nil), b...)
					c[i]++
					if k := fmt.Sprint(c); !have[k] {
						have[k] = true
						next = append(next, c)
					}
				}
			}
		}
		level = next
	}
	return all
}

// Highest returns the highest root of a connected matrix of finite type: the last positive root found.
func Highest(a Matrix) []int {
	r := PositiveRoots(a)
	return r[len(r)-1]
}

// Untwisted returns X^(1) for the matrix a of the connected finite type X: the vertex alpha_0 = -theta comes first,
// a_{j0} = <alpha_j^vee, -theta> and a_{0j} = -2(theta, alpha_j)/(theta, theta), with (alpha_i, alpha_j) = a_ij/d_i
// from the symmetrization.
func Untwisted(a Matrix) Matrix {
	n := len(a)
	theta := Highest(a)
	d, _ := Symmetrize(a)
	x := Diag2(n + 1)
	// region untwisted
	ta := make([]*big.Rat, n) // (theta, alpha_j)
	tt := new(big.Rat)        // (theta, theta)
	for j := range n {
		ta[j] = new(big.Rat)
		for k := range n {
			b := new(big.Rat).Quo(big.NewRat(int64(a[k][j]), 1), d[k])
			ta[j].Add(ta[j], b.Mul(b, big.NewRat(int64(theta[k]), 1)))
		}
		tt.Add(tt, new(big.Rat).Mul(ta[j], big.NewRat(int64(theta[j]), 1)))
	}
	for j := range n {
		s := 0
		for k := range n {
			s += a[j][k] * theta[k]
		}
		q := new(big.Rat).Quo(new(big.Rat).Mul(ta[j], big.NewRat(-2, 1)), tt)
		if !q.IsInt() {
			panic("cartan: a_0j is not an integer")
		}
		x.Join(0, j+1, int(q.Num().Int64()), -s)
		for k := range n {
			x[j+1][k+1] = a[j][k]
		}
	}
	// endregion
	return x
}

// TwistedAEven returns A_{2l}^(2), for l >= 1: the chain alpha_0, ..., alpha_l with a_01 = -2 and
// a_{l-1,l} = -2 for l >= 2, and the matrix (2, -4; -1, 2) for l = 1.
func TwistedAEven(l int) Matrix {
	if l == 1 {
		return Diag2(2).Join(0, 1, -4, -1)
	}
	return chain(l+1).Join(0, 1, -2, -1).Join(l-1, l, -2, -1)
}

// TwistedAOdd returns A_{2l-1}^(2), for l >= 3: alpha_0 and alpha_1 joined to alpha_2, the chain alpha_2, ...,
// alpha_l, and a_{l-1,l} = -2.
func TwistedAOdd(l int) Matrix {
	a := Diag2(l+1).Join(0, 2, -1, -1)
	for i := 1; i < l; i++ {
		a.Join(i, i+1, -1, -1)
	}
	return a.Join(l-1, l, -2, -1)
}

// TwistedD returns D_{l+1}^(2), for l >= 2: the chain alpha_0, ..., alpha_l with a_01 = -2 and a_{l,l-1} = -2.
func TwistedD(l int) Matrix { return chain(l+1).Join(0, 1, -2, -1).Join(l, l-1, -2, -1) }

// TwistedE6 returns E_6^(2): the chain alpha_0, ..., alpha_4 with a_23 = -2.
func TwistedE6() Matrix { return chain(5).Join(2, 3, -2, -1) }

// TwistedD4 returns D_4^(3): the chain alpha_0, alpha_1, alpha_2 with a_12 = -3.
func TwistedD4() Matrix { return chain(3).Join(1, 2, -3, -1) }

// AffineList returns the connected matrices of affine type of size n in the classification. The ranges follow
// the text: A_1^(1) and A_l^(1) for l >= 2, B_l^(1) for l >= 3, C_l^(1) for l >= 2, D_l^(1) for l >= 4, and
// A_{2l}^(2) for l >= 1, A_{2l-1}^(2) for l >= 3, D_{l+1}^(2) for l >= 2.
func AffineList(n int) []Named {
	l := n - 1
	var out []Named
	add := func(name string, m Matrix) { out = append(out, Named{name, m}) }
	if l == 1 {
		add("A_1^(1)", Diag2(2).Join(0, 1, -2, -2))
	} else {
		a := Diag2(n)
		for i := range n {
			a.Join(i, (i+1)%n, -1, -1)
		}
		add(fmt.Sprintf("A_%d^(1)", l), a)
	}
	if l >= 3 {
		add(fmt.Sprintf("B_%d^(1)", l), Untwisted(B(l)))
	}
	if l >= 2 {
		add(fmt.Sprintf("C_%d^(1)", l), Untwisted(C(l)))
	}
	if l >= 4 {
		add(fmt.Sprintf("D_%d^(1)", l), Untwisted(D(l)))
	}
	switch l {
	case 2:
		add("G_2^(1)", Untwisted(G2()))
		add("D_4^(3)", TwistedD4())
	case 4:
		add("F_4^(1)", Untwisted(F4()))
		add("E_6^(2)", TwistedE6())
	case 6, 7, 8:
		add(fmt.Sprintf("E_%d^(1)", l), Untwisted(E(l)))
	}
	add(fmt.Sprintf("A_%d^(2)", 2*l), TwistedAEven(l))
	if l >= 3 {
		add(fmt.Sprintf("A_%d^(2)", 2*l-1), TwistedAOdd(l))
	}
	if l >= 2 {
		add(fmt.Sprintf("D_%d^(2)", l+1), TwistedD(l))
	}
	return out
}
