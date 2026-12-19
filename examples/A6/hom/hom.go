// Package hom computes groups of homomorphisms, as in Chapter 6 of A6
// Modules. It finds the invariant factors of Hom(A, B) for two finite abelian
// groups, and the dimension of the space of matrices X with XA = BX in two
// ways: by solving the linear system for the entries of X, and from the
// invariant factors of A and B by the sum of the degrees of their gcds.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package hom

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A2/field"
	"github.com/tamnd/math3-handbook/examples/A4/canonical"
	"github.com/tamnd/math3-handbook/examples/A4/smith"
	"github.com/tamnd/math3-handbook/examples/A6/modules"
)

// Map is the homomorphism phi_ij of the algorithm: it sends the generator u_I
// of A to Mult times the generator w_J of B, and the other generators to 0.
// Its order in Hom(A, B) is Order = gcd(a_I, b_J).
type Map struct {
	I, J        int
	Mult, Order int64
}

// HomGroups returns the invariant factors of Hom(A, B), where A is the sum of
// the Z/a_i and B the sum of the Z/b_j, and the maps phi_ij that generate its
// cyclic summands Z/gcd(a_i, b_j). The Smith form of the diagonal matrix of
// the gcds puts the summands into invariant factors.
func HomGroups(a, b []int64) ([]*big.Int, []Map) {
	// region groups
	var d []int64
	var maps []Map
	for i, x := range a {
		for j, y := range b {
			g := gcd(x, y)
			d = append(d, g)
			maps = append(maps, Map{I: i, J: j, Mult: y / g, Order: g})
		}
	}
	if len(d) == 0 {
		return nil, nil
	}
	m := make([][]int64, len(d))
	for i := range m {
		m[i] = make([]int64, len(d))
		m[i][i] = d[i]
	}
	return smith.StructureOf(m).Invariant, maps
	// endregion
}

// Order returns the product of the numbers in d, the order of the group with
// these invariant factors.
func Order(d []*big.Int) *big.Int {
	p := big.NewInt(1)
	for _, x := range d {
		p.Mul(p, x)
	}
	return p
}

// Int64s turns invariant factors back into int64, for the next call of
// HomGroups.
func Int64s(d []*big.Int) []int64 {
	out := make([]int64, len(d))
	for i, x := range d {
		out[i] = x.Int64()
	}
	return out
}

func gcd(a, b int64) int64 {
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

// EliminationDim returns the dimension of the space of m by n matrices X with
// XA = BX, for an n by n matrix A and an m by m matrix B over Q. The unknown
// X_il is the variable with index i n + l, and each entry (i, j) of
// XA - BX gives one equation.
func EliminationDim(a, b canonical.Matrix) int {
	// region system
	n, m := len(a), len(b)
	sys := make([][]*big.Rat, 0, m*n)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			row := make([]*big.Rat, m*n)
			for t := range row {
				row[t] = new(big.Rat)
			}
			for l := 0; l < n; l++ { // (XA)_ij = sum_l X_il A_lj
				row[i*n+l].Add(row[i*n+l], a[l][j])
			}
			for l := 0; l < m; l++ { // (BX)_ij = sum_l B_il X_lj
				row[l*n+j].Sub(row[l*n+j], b[i][l])
			}
			sys = append(sys, row)
		}
	}
	return len(modules.NullSpace[*big.Rat](field.Q{}, sys, m*n))
	// endregion
}

// GcdDim returns the same dimension from the invariant factors d_i of A and
// e_j of B, as the sum of the degrees of the gcd(d_i, e_j).
func GcdDim(a, b canonical.Matrix) int {
	sum := 0
	for _, d := range canonical.InvariantFactors(a) {
		for _, e := range canonical.InvariantFactors(b) {
			sum += PolyGCD(d, e).Deg()
		}
	}
	return sum
}

// PolyGCD returns a gcd of two polynomials over Q, by the Euclidean
// algorithm.
func PolyGCD(a, b smith.Poly) smith.Poly {
	qx := smith.QX{}
	for !qx.IsZero(b) {
		_, r := qx.DivMod(a, b)
		a, b = b, r
	}
	return a
}

// Jordan returns the Jordan block of size n with the eigenvalue lambda.
func Jordan(n int, lambda int64) canonical.Matrix {
	m := canonical.Zero(n)
	for i := 0; i < n; i++ {
		m[i][i].SetInt64(lambda)
		if i+1 < n {
			m[i][i+1].SetInt64(1)
		}
	}
	return m
}
