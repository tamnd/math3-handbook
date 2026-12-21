// Package cohomology computes the cohomology of finite chain complexes, the
// algorithms of G5 Chapter 9. Coboundary turns the boundary matrices of a
// complex into the matrices of its cochain complex, which are their
// transposes, and Cohomology finds H^n with integer coefficients by the
// Smith normal form of these matrices (alg:coh-coboundary). UCT finds the
// same groups from the homology alone, by the universal coefficient theorem
// (alg:coh-uct), with Hom, Ext, Tensor and Tor of finitely generated abelian
// groups. The Smith normal form and the type Group come from the package
// homology of Chapter 6.
package cohomology

import (
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/G5/homology"
)

// Complex is a finite chain complex of free abelian groups. Counts[n] is the
// rank of C_n, and D[n] is the matrix of the boundary C_n -> C_{n-1}, with
// Counts[n-1] rows and Counts[n] columns. D[0] is nil.
type Complex struct {
	Name   string
	Counts []int
	D      []homology.Matrix
}

// FromFacets returns the chain complex of the simplicial complex with the
// given facets, built by homology.Boundary.
func FromFacets(name string, facets [][]int) Complex {
	c := homology.Boundary(facets)
	return Complex{Name: name, Counts: c.Counts(), D: c.D}
}

// Transpose returns the transpose of an integer matrix with the given
// numbers of rows and columns; a matrix with no rows has no entries to read
// the number of columns from.
func Transpose(m homology.Matrix, rows, cols int) homology.Matrix {
	out := make(homology.Matrix, cols)
	for j := range out {
		out[j] = make([]int, rows)
		for i := 0; i < rows; i++ {
			out[j][i] = m[i][j]
		}
	}
	return out
}

// Coboundary returns the matrices delta^n : C^n -> C^{n+1} of the cochain
// complex Hom(C, Z), for n = 0, ..., N-1. With the dual bases, delta^n is the
// transpose of D[n+1]: (delta phi)(sigma) = phi(boundary of sigma).
func (c Complex) Coboundary() []homology.Matrix {
	N := len(c.Counts) - 1
	out := make([]homology.Matrix, N)
	for n := 0; n < N; n++ {
		out[n] = Transpose(c.D[n+1], c.Counts[n], c.Counts[n+1])
	}
	return out
}

func invariant(m homology.Matrix, rows, cols int) []*big.Int {
	if rows == 0 || cols == 0 {
		return nil
	}
	return homology.SNF(m)
}

// Cohomology returns H^0, ..., H^N of Hom(C, Z), computed from the cochain
// complex alone (alg:coh-coboundary). The rank of H^n is c_n minus the ranks
// of delta^n and delta^{n-1}, and its torsion is the list of the invariant
// factors of delta^{n-1} that are larger than 1.
func (c Complex) Cohomology() []homology.Group {
	N := len(c.Counts) - 1
	delta := c.Coboundary()
	factors := make([][]*big.Int, N)
	for n := 0; n < N; n++ {
		factors[n] = invariant(delta[n], c.Counts[n+1], c.Counts[n])
	}
	out := make([]homology.Group, N+1)
	one := big.NewInt(1)
	for n := 0; n <= N; n++ {
		g := homology.Group{Rank: c.Counts[n]}
		if n < N {
			g.Rank -= len(factors[n])
		}
		if n > 0 {
			g.Rank -= len(factors[n-1])
			for _, f := range factors[n-1] {
				if f.Cmp(one) > 0 {
					g.Torsion = append(g.Torsion, f)
				}
			}
		}
		out[n] = g
	}
	return out
}

// Homology returns H_0, ..., H_N of the complex, by homology.Homology.
func (c Complex) Homology() []homology.Group {
	return homology.Homology(c.Counts, c.D)
}

// RankModP returns the rank of an integer matrix over the field Z/p, for a
// prime p, by row reduction modulo p.
func RankModP(m homology.Matrix, rows, cols, p int) int {
	a := make([][]int, rows)
	for i := range a {
		a[i] = make([]int, cols)
		for j := 0; j < cols; j++ {
			a[i][j] = ((m[i][j] % p) + p) % p
		}
	}
	inverse := func(x int) int {
		for y := 1; y < p; y++ {
			if x*y%p == 1 {
				return y
			}
		}
		panic("cohomology: no inverse modulo p")
	}
	r := 0
	for j := 0; j < cols && r < rows; j++ {
		pivot := -1
		for i := r; i < rows; i++ {
			if a[i][j] != 0 {
				pivot = i
				break
			}
		}
		if pivot < 0 {
			continue
		}
		a[r], a[pivot] = a[pivot], a[r]
		s := inverse(a[r][j])
		for k := j; k < cols; k++ {
			a[r][k] = a[r][k] * s % p
		}
		for i := 0; i < rows; i++ {
			if i != r && a[i][j] != 0 {
				f := a[i][j]
				for k := j; k < cols; k++ {
					a[i][k] = ((a[i][k]-f*a[r][k])%p + p) % p
				}
			}
		}
		r++
	}
	return r
}

// CohomologyModP returns the dimensions of H^n(C; Z/p) over Z/p, for a prime
// p, from the coboundary matrices reduced modulo p.
func (c Complex) CohomologyModP(p int) []int {
	N := len(c.Counts) - 1
	delta := c.Coboundary()
	r := make([]int, N)
	for n := 0; n < N; n++ {
		r[n] = RankModP(delta[n], c.Counts[n+1], c.Counts[n], p)
	}
	out := make([]int, N+1)
	for n := 0; n <= N; n++ {
		out[n] = c.Counts[n]
		if n < N {
			out[n] -= r[n]
		}
		if n > 0 {
			out[n] -= r[n-1]
		}
	}
	return out
}

// Z returns the group Z, and Cyclic(m) the group Z/m; Cyclic(0) is Z.
func Z() homology.Group { return homology.Group{Rank: 1} }

// Cyclic returns Z/m for m >= 1, the trivial group for m = 1, and Z for m = 0.
func Cyclic(m int) homology.Group {
	switch m {
	case 0:
		return Z()
	case 1:
		return homology.Group{}
	}
	return homology.Group{Torsion: []*big.Int{big.NewInt(int64(m))}}
}

// cyclics lists the cyclic factors of a group: 0 for each Z, and t for each
// Z/t.
func cyclics(g homology.Group) []int64 {
	var out []int64
	for i := 0; i < g.Rank; i++ {
		out = append(out, 0)
	}
	for _, t := range g.Torsion {
		out = append(out, t.Int64())
	}
	return out
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Normalize writes a group in invariant factor form, with the torsion
// d_1 | d_2 | ... and no factor 1. It finds the factors as the Smith normal
// form of the diagonal matrix of the given orders.
func Normalize(g homology.Group) homology.Group {
	out := homology.Group{Rank: g.Rank}
	var ts []int
	for _, t := range g.Torsion {
		if t.Int64() > 1 {
			ts = append(ts, int(t.Int64()))
		}
	}
	if len(ts) == 0 {
		return out
	}
	d := make(homology.Matrix, len(ts))
	for i := range d {
		d[i] = make([]int, len(ts))
		d[i][i] = ts[i]
	}
	one := big.NewInt(1)
	for _, f := range homology.SNF(d) {
		if f.Cmp(one) > 0 {
			out.Torsion = append(out.Torsion, f)
		}
	}
	return out
}

// sum returns the direct sum of the cyclic groups with the given orders,
// where the order 0 stands for Z.
func sum(orders []int64) homology.Group {
	var g homology.Group
	for _, m := range orders {
		switch {
		case m == 0:
			g.Rank++
		case m > 1:
			g.Torsion = append(g.Torsion, big.NewInt(m))
		}
	}
	sort.Slice(g.Torsion, func(i, j int) bool { return g.Torsion[i].Cmp(g.Torsion[j]) < 0 })
	return Normalize(g)
}

// pairwise applies a rule for two cyclic groups to each pair of cyclic
// factors and adds the results, since the four functors are additive in each
// variable.
func pairwise(a, b homology.Group, rule func(m, n int64) int64) homology.Group {
	var orders []int64
	for _, m := range cyclics(a) {
		for _, n := range cyclics(b) {
			orders = append(orders, rule(m, n))
		}
	}
	return sum(orders)
}

// The rules for cyclic groups, with 0 for Z and 1 for the trivial group:
// Z (x) Z = Z, Z (x) Z/n = Z/n, Z/m (x) Z/n = Z/gcd(m, n);
// Hom(Z, B) = B, Hom(Z/m, Z) = 0, Hom(Z/m, Z/n) = Z/gcd(m, n);
// Ext(Z, B) = 0, Ext(Z/m, Z) = Z/m, Ext(Z/m, Z/n) = Z/gcd(m, n);
// Tor(Z, B) = 0, Tor(Z/m, Z) = 0, Tor(Z/m, Z/n) = Z/gcd(m, n).

// Tensor returns A (x) B for finitely generated abelian groups.
func Tensor(a, b homology.Group) homology.Group {
	return pairwise(a, b, func(m, n int64) int64 { return gcd(m, n) })
}

// Hom returns Hom(A, B).
func Hom(a, b homology.Group) homology.Group {
	return pairwise(a, b, func(m, n int64) int64 {
		if m == 0 {
			return n
		}
		if n == 0 {
			return 1
		}
		return gcd(m, n)
	})
}

// Ext returns Ext(A, B).
func Ext(a, b homology.Group) homology.Group {
	return pairwise(a, b, func(m, n int64) int64 {
		if m == 0 {
			return 1
		}
		if n == 0 {
			return m
		}
		return gcd(m, n)
	})
}

// Tor returns Tor(A, B).
func Tor(a, b homology.Group) homology.Group {
	return pairwise(a, b, func(m, n int64) int64 {
		if m == 0 || n == 0 {
			return 1
		}
		return gcd(m, n)
	})
}

// Plus returns the direct sum of two groups.
func Plus(a, b homology.Group) homology.Group {
	return sum(append(cyclics(a), cyclics(b)...))
}

// UCT returns H^0, ..., H^N with coefficients in G from the homology groups
// H_0, ..., H_N of a free chain complex, by thm:coh-uct (alg:coh-uct):
// H^n = Hom(H_n, G) + Ext(H_{n-1}, G).
func UCT(h []homology.Group, g homology.Group) []homology.Group {
	out := make([]homology.Group, len(h))
	for n := range h {
		out[n] = Hom(h[n], g)
		if n > 0 {
			out[n] = Plus(out[n], Ext(h[n-1], g))
		}
	}
	return out
}

// UCTHomology returns H_0, ..., H_N with coefficients in G, by
// thm:coh-uct-homology: H_n(C; G) = H_n (x) G + Tor(H_{n-1}, G).
func UCTHomology(h []homology.Group, g homology.Group) []homology.Group {
	out := make([]homology.Group, len(h))
	for n := range h {
		out[n] = Tensor(h[n], g)
		if n > 0 {
			out[n] = Plus(out[n], Tor(h[n-1], g))
		}
	}
	return out
}

// Coker returns the cokernel of an integer matrix with the given numbers of
// rows and columns, the group presented by the matrix: Z^rows modulo the
// span of the columns (alg:fab-structure).
func Coker(m homology.Matrix, rows, cols int) homology.Group {
	f := invariant(m, rows, cols)
	g := homology.Group{Rank: rows - len(f)}
	one := big.NewInt(1)
	for _, d := range f {
		if d.Cmp(one) > 0 {
			g.Torsion = append(g.Torsion, d)
		}
	}
	return g
}

// ExtZ returns Ext(A, Z) for the group A presented by an injective matrix
// D : Z^cols -> Z^rows, as the cokernel of the transpose of D. The sequence
// 0 -> Z^cols -> Z^rows -> A -> 0 is a free resolution of A
// (def:coh-resolution), and Hom(-, Z) turns D into its transpose.
func ExtZ(m homology.Matrix, rows, cols int) homology.Group {
	return Coker(Transpose(m, rows, cols), cols, rows)
}

// Delta complexes of Section 6.3, in the bases (v), (a, b, c), (sigma, tau),
// and a few cellular chain complexes of Chapters 8 and 9.

// Torus returns the Delta complex of the torus of prop:shom-torus.
func Torus() Complex {
	return Complex{"torus", []int{1, 3, 2},
		[]homology.Matrix{nil, {{0, 0, 0}}, {{1, 1}, {1, 1}, {-1, -1}}}}
}

// RP2 returns the Delta complex of the projective plane of prop:shom-rp2.
func RP2() Complex {
	return Complex{"RP2", []int{2, 3, 2},
		[]homology.Matrix{nil, {{-1, -1, 0}, {1, 1, 0}}, {{-1, 1}, {1, -1}, {1, 1}}}}
}

// Klein returns the Delta complex of the Klein bottle of prop:shom-klein.
func Klein() Complex {
	return Complex{"Klein", []int{1, 3, 2},
		[]homology.Matrix{nil, {{0, 0, 0}}, {{-1, 1}, {1, 1}, {1, -1}}}}
}

// Wedge returns S^1 v S^1 with one vertex and two edges.
func Wedge() Complex {
	return Complex{"S1vS1", []int{1, 2}, []homology.Matrix{nil, {{0, 0}}}}
}

// RPn returns the cellular chain complex of RP^n, with one cell in each
// dimension and the boundary 1 + (-1)^k from the k-cell.
func RPn(n int) Complex {
	c := Complex{Name: "RPn", Counts: make([]int, n+1), D: make([]homology.Matrix, n+1)}
	for k := 0; k <= n; k++ {
		c.Counts[k] = 1
		if k > 0 {
			c.D[k] = homology.Matrix{{1 + 1 - 2*(k%2)}}
		}
	}
	return c
}

// Lens returns the cellular chain complex of the lens space L(m, r), with
// one cell in each dimension up to 3 and the boundary m from the 2-cell.
func Lens(m int) Complex {
	return Complex{"lens", []int{1, 1, 1, 1},
		[]homology.Matrix{nil, {{0}}, {{m}}, {{0}}}}
}

// Running returns the complexes that the tests and the exercises use: the
// three Delta complexes of Section 6.3, the 7-vertex torus, the 6-vertex
// projective plane, the boundaries of the tetrahedron and the 4-simplex, and
// the wedge of two circles.
func Running() []Complex {
	return []Complex{
		Torus(), RP2(), Klein(), Wedge(),
		FromFacets("torus7", homology.Torus7()),
		FromFacets("RP2six", homology.RP2Six()),
		FromFacets("S2", homology.SphereBoundary(3)),
		FromFacets("S3", homology.SphereBoundary(4)),
	}
}
