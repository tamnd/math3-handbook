// Package homology computes the simplicial homology of finite complexes, the
// algorithms of G5 Chapter 6. Boundary builds the boundary matrices of an
// ordered simplicial complex from its facets (alg:shom-boundary), SNF finds
// the invariant factors of an integer matrix by row and column operations
// (alg:shom-snf), and Homology reads the Betti numbers and the torsion from
// the boundary matrices (alg:shom-homology). The entries of the matrices are
// small, but the operations of SNF work with math/big integers, so they
// cannot overflow.
package homology

import (
	"fmt"
	"math/big"
	"sort"
	"strings"
)

// Matrix is an integer matrix, stored by rows.
type Matrix [][]int

// Complex is a finite ordered simplicial complex. Simplices[n] lists the
// n-simplices as sorted vertex lists, in lexicographic order, and D[n] is the
// boundary matrix from dimension n to dimension n - 1, with one row for each
// (n-1)-simplex and one column for each n-simplex. D[0] is nil.
type Complex struct {
	Simplices [][][]int
	D         []Matrix
}

// Counts returns the numbers c_0, c_1, ... of simplices of each dimension.
func (c *Complex) Counts() []int {
	out := make([]int, len(c.Simplices))
	for n, s := range c.Simplices {
		out[n] = len(s)
	}
	return out
}

func key(s []int) string {
	parts := make([]string, len(s))
	for i, v := range s {
		parts[i] = fmt.Sprint(v)
	}
	return strings.Join(parts, ",")
}

func less(a, b []int) bool {
	for i := range a {
		if a[i] != b[i] {
			return a[i] < b[i]
		}
	}
	return false
}

// Boundary builds the simplicial complex whose simplices are the nonempty
// subsets of the facets, and its boundary matrices: the entry of D[n] at the
// face [v_0, ..., v_n] without v_i and the simplex [v_0, ..., v_n] is (-1)^i.
func Boundary(facets [][]int) *Complex {
	seen := map[string]bool{}
	var byDim [][][]int
	for _, f := range facets {
		g := append([]int(nil), f...)
		sort.Ints(g)
		k := len(g)
		for mask := 1; mask < 1<<k; mask++ {
			var s []int
			for i := 0; i < k; i++ {
				if mask&(1<<i) != 0 {
					s = append(s, g[i])
				}
			}
			if seen[key(s)] {
				continue
			}
			seen[key(s)] = true
			n := len(s) - 1
			for len(byDim) <= n {
				byDim = append(byDim, nil)
			}
			byDim[n] = append(byDim[n], s)
		}
	}
	index := make([]map[string]int, len(byDim))
	for n := range byDim {
		sort.Slice(byDim[n], func(i, j int) bool { return less(byDim[n][i], byDim[n][j]) })
		index[n] = map[string]int{}
		for i, s := range byDim[n] {
			index[n][key(s)] = i
		}
	}
	c := &Complex{Simplices: byDim, D: make([]Matrix, len(byDim))}
	for n := 1; n < len(byDim); n++ {
		d := make(Matrix, len(byDim[n-1]))
		for i := range d {
			d[i] = make([]int, len(byDim[n]))
		}
		for k, s := range byDim[n] {
			for i := range s {
				face := append(append([]int(nil), s[:i]...), s[i+1:]...)
				sign := 1
				if i%2 == 1 {
					sign = -1
				}
				d[index[n-1][key(face)]][k] = sign
			}
		}
		c.D[n] = d
	}
	return c
}

// Mul returns the product of two integer matrices.
func Mul(a, b Matrix) Matrix {
	out := make(Matrix, len(a))
	for i := range a {
		out[i] = make([]int, len(b[0]))
		for j := range b[0] {
			for k := range b {
				out[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return out
}

// SNF returns the positive invariant factors d_1 | d_2 | ... | d_r of an
// integer matrix, the nonzero diagonal entries of its Smith normal form. Their
// number r is the rank of the matrix.
func SNF(m Matrix) []*big.Int {
	rows := len(m)
	if rows == 0 {
		return nil
	}
	cols := len(m[0])
	a := make([][]*big.Int, rows)
	for i := range m {
		a[i] = make([]*big.Int, cols)
		for j := range m[i] {
			a[i][j] = big.NewInt(int64(m[i][j]))
		}
	}
	var out []*big.Int
	q, prod := new(big.Int), new(big.Int)
	abs := func(x *big.Int) *big.Int { return new(big.Int).Abs(x) }
	for t := 0; t < rows && t < cols; t++ {
		for {
			// Step 3: an entry of least nonzero absolute value goes to (t, t).
			pi, pj := -1, -1
			for i := t; i < rows; i++ {
				for j := t; j < cols; j++ {
					if a[i][j].Sign() != 0 && (pi < 0 || abs(a[i][j]).Cmp(abs(a[pi][pj])) < 0) {
						pi, pj = i, j
					}
				}
			}
			if pi < 0 {
				return out // Step 2: the block is zero.
			}
			a[t], a[pi] = a[pi], a[t]
			for i := range a {
				a[i][t], a[i][pj] = a[i][pj], a[i][t]
			}
			// Step 4: clear row t and column t by division with remainder.
			clean := true
			for i := t + 1; i < rows; i++ {
				if a[i][t].Sign() == 0 {
					continue
				}
				q.Div(a[i][t], a[t][t])
				for j := t; j < cols; j++ {
					a[i][j].Sub(a[i][j], prod.Mul(q, a[t][j]))
				}
				if a[i][t].Sign() != 0 {
					clean = false
				}
			}
			for j := t + 1; j < cols; j++ {
				if a[t][j].Sign() == 0 {
					continue
				}
				q.Div(a[t][j], a[t][t])
				for i := t; i < rows; i++ {
					a[i][j].Sub(a[i][j], prod.Mul(q, a[i][t]))
				}
				if a[t][j].Sign() != 0 {
					clean = false
				}
			}
			if !clean {
				continue
			}
			// Step 5: the pivot must divide the rest of the block.
			bad := -1
			for i := t + 1; i < rows && bad < 0; i++ {
				for j := t + 1; j < cols; j++ {
					if new(big.Int).Rem(a[i][j], a[t][t]).Sign() != 0 {
						bad = i
						break
					}
				}
			}
			if bad < 0 {
				break
			}
			for j := t; j < cols; j++ {
				a[t][j].Add(a[t][j], a[bad][j])
			}
		}
		// Step 6: make the pivot positive.
		out = append(out, abs(a[t][t]))
	}
	return out
}

// Group is a finitely generated abelian group Z^Rank + Z/t_1 + ... + Z/t_k.
type Group struct {
	Rank    int
	Torsion []*big.Int
}

// String writes the group as Z^2 + Z/2, or 0 for the trivial group.
func (g Group) String() string {
	var parts []string
	switch {
	case g.Rank == 1:
		parts = append(parts, "Z")
	case g.Rank > 1:
		parts = append(parts, fmt.Sprintf("Z^%d", g.Rank))
	}
	for _, t := range g.Torsion {
		parts = append(parts, "Z/"+t.String())
	}
	if len(parts) == 0 {
		return "0"
	}
	return strings.Join(parts, " + ")
}

// Homology returns H_0, ..., H_N of the chain complex with the ranks counts[n]
// and the boundary matrices d[n] of size counts[n-1] x counts[n], for n >= 1.
// It follows thm:shom-snf-homology: b_n = c_n - r_n - r_{n+1}, and the torsion
// of H_n is the list of invariant factors of d[n+1] larger than 1.
func Homology(counts []int, d []Matrix) []Group {
	N := len(counts) - 1
	r := make([]int, N+2)
	factors := make([][]*big.Int, N+2)
	for n := 1; n <= N; n++ {
		if counts[n] == 0 || counts[n-1] == 0 {
			continue
		}
		factors[n] = SNF(d[n])
		r[n] = len(factors[n])
	}
	out := make([]Group, N+1)
	one := big.NewInt(1)
	for n := 0; n <= N; n++ {
		g := Group{Rank: counts[n] - r[n] - r[n+1]}
		for _, f := range factors[n+1] {
			if f.Cmp(one) > 0 {
				g.Torsion = append(g.Torsion, f)
			}
		}
		out[n] = g
	}
	return out
}

// Euler returns the alternating sum of the counts.
func Euler(counts []int) int {
	chi := 0
	for n, c := range counts {
		if n%2 == 0 {
			chi += c
		} else {
			chi -= c
		}
	}
	return chi
}

// Torus7 returns the 14 triangles {i, i+1, i+3} and {i, i+2, i+3} modulo 7 of
// the 7-vertex torus.
func Torus7() [][]int {
	var out [][]int
	for i := 0; i < 7; i++ {
		out = append(out, []int{i, (i + 1) % 7, (i + 3) % 7}, []int{i, (i + 2) % 7, (i + 3) % 7})
	}
	return out
}

// RP2Six returns the 10 triangles of the 6-vertex projective plane.
func RP2Six() [][]int {
	return [][]int{{0, 1, 2}, {0, 2, 3}, {0, 3, 4}, {0, 4, 5}, {0, 1, 5},
		{1, 2, 4}, {2, 3, 5}, {1, 3, 4}, {2, 4, 5}, {1, 3, 5}}
}

// SphereBoundary returns the facets of the boundary of the n-simplex: the n+1
// subsets of {0, ..., n} with n elements.
func SphereBoundary(n int) [][]int {
	var out [][]int
	for skip := 0; skip <= n; skip++ {
		var f []int
		for v := 0; v <= n; v++ {
			if v != skip {
				f = append(f, v)
			}
		}
		out = append(out, f)
	}
	return out
}
