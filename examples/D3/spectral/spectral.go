// Package spectral computes with the matrices of a graph for D3 Chapter 10: the number of spanning trees by a
// fraction-free determinant (alg:gmx-tree-count), the arborescences and the Euler circuits of a directed graph by the
// directed matrix-tree theorem and the BEST theorem, the random test of the Tutte matrix modulo a prime
// (alg:gmx-tutte-test), and the eigenvalues of a symmetric matrix by the Jacobi method (alg:gmx-jacobi).
//
// A directed graph on the vertices 0, ..., n-1 is given by its out-lists, as in the package digraph: out[v] lists the
// heads of the arcs with the tail v, and a loop at v is the entry v in out[v].
package spectral

import (
	"cmp"
	"math"
	"math/big"
	"math/rand/v2"
	"slices"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// Det returns the determinant of a square integer matrix by Bareiss's fraction-free elimination. Every division in it
// is exact, so the entries stay integers. The matrix is changed.
func Det(m [][]*big.Int) *big.Int {
	n := len(m)
	if n == 0 {
		return big.NewInt(1)
	}
	sign := 1
	prev := big.NewInt(1)
	t := new(big.Int)
	// region bareiss
	for k := 0; k < n-1; k++ {
		if m[k][k].Sign() == 0 { // swap in a row below with a nonzero entry in column k
			p := k + 1
			for p < n && m[p][k].Sign() == 0 {
				p++
			}
			if p == n {
				return new(big.Int)
			}
			m[k], m[p] = m[p], m[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				// m[i][j] = (m[k][k] m[i][j] - m[i][k] m[k][j]) / prev, and prev divides exactly
				m[i][j].Mul(m[i][j], m[k][k])
				m[i][j].Sub(m[i][j], t.Mul(m[i][k], m[k][j]))
				m[i][j].Quo(m[i][j], prev)
			}
		}
		prev = m[k][k]
	}
	// endregion
	d := new(big.Int).Set(m[n-1][n-1])
	if sign < 0 {
		d.Neg(d)
	}
	return d
}

// zeros returns an n by n matrix of zeros.
func zeros(n int) [][]*big.Int {
	m := make([][]*big.Int, n)
	for i := range m {
		m[i] = make([]*big.Int, n)
		for j := range m[i] {
			m[i][j] = new(big.Int)
		}
	}
	return m
}

// without returns the matrix m with the row and the column r deleted.
func without(m [][]*big.Int, r int) [][]*big.Int {
	var out [][]*big.Int
	for i, row := range m {
		if i == r {
			continue
		}
		var nr []*big.Int
		for j, x := range row {
			if j != r {
				nr = append(nr, x)
			}
		}
		out = append(out, nr)
	}
	return out
}

// Laplacian returns the Laplacian matrix L = D - A of g.
func Laplacian(g *graphs.Graph) [][]*big.Int {
	n := g.N()
	l := zeros(n)
	for v := range n {
		l[v][v].SetInt64(int64(g.Degree(v)))
		for _, w := range g.Neighbors(v) {
			l[v][w].Sub(l[v][w], big.NewInt(1))
		}
	}
	return l
}

// TreeCount returns the number tau(g) of spanning trees of g. By the matrix-tree theorem it is the determinant of
// the Laplacian with the row and the column of the last vertex deleted.
func TreeCount(g *graphs.Graph) *big.Int {
	n := g.N()
	if n == 0 {
		return new(big.Int)
	}
	// region tree-count
	reduced := without(Laplacian(g), n-1)
	return Det(reduced)
	// endregion
}

// Arborescences returns the number of arborescences of the directed graph that converge to the root: the spanning
// subgraphs in which every vertex other than the root has exactly one arc going out, the root has none, and every
// path leads to the root. It is the determinant of the out-degree Laplacian with the row and column of the root
// deleted. Loops change nothing.
func Arborescences(out [][]int, root int) *big.Int {
	l := zeros(len(out))
	for v, heads := range out {
		for _, w := range heads {
			if w != v {
				l[v][v].Add(l[v][v], big.NewInt(1))
				l[v][w].Sub(l[v][w], big.NewInt(1))
			}
		}
	}
	return Det(without(l, root))
}

// EulerCircuits returns the number of Euler circuits of a directed graph in which every vertex has an arc, by the
// BEST theorem: the arborescences that converge to vertex 0, times the product of (deg+(v) - 1)! over the vertices.
// The arcs count as distinct, and a circuit is a cyclic sequence of arcs, so its rotations are the same circuit.
func EulerCircuits(out [][]int) *big.Int {
	in := make([]int, len(out))
	for _, heads := range out {
		for _, w := range heads {
			in[w]++
		}
	}
	ec := Arborescences(out, 0)
	for v, heads := range out {
		if len(heads) != in[v] {
			return new(big.Int) // a vertex with deg+ != deg- has no Euler circuit through it
		}
		f := new(big.Int).MulRange(1, int64(len(heads)-1))
		ec.Mul(ec, f)
	}
	return ec
}

// P is the prime 2^31 - 1. The test of the Tutte matrix computes modulo P, and the products of two residues fit in
// a uint64.
const P = 2147483647

// TutteMatrix returns the Tutte matrix of g with a random value modulo P for each variable: the entry (i, j)
// is x_ij and the entry (j, i) is -x_ij for each edge ij with i < j, and the other entries are 0.
func TutteMatrix(g *graphs.Graph, rng *rand.Rand) [][]uint64 {
	n := g.N()
	t := make([][]uint64, n)
	for i := range t {
		t[i] = make([]uint64, n)
	}
	// region tutte
	for _, e := range g.Edges() {
		i, j := e[0], e[1]
		x := rng.Uint64N(P) // a random value of the variable x_ij, from 0 to P - 1
		t[i][j] = x
		t[j][i] = (P - x) % P // the entry -x_ij modulo P
	}
	// endregion
	return t
}

// inverse returns the inverse of a nonzero residue modulo P, as a^(P-2) by Fermat's little theorem.
func inverse(a uint64) uint64 {
	r, e := uint64(1), uint64(P-2)
	for e > 0 {
		if e&1 == 1 {
			r = r * a % P
		}
		a = a * a % P
		e >>= 1
	}
	return r
}

// RankModP returns the rank of the matrix modulo P by Gaussian elimination. The matrix is changed.
func RankModP(m [][]uint64) int {
	rank := 0
	cols := 0
	if len(m) > 0 {
		cols = len(m[0])
	}
	for c := 0; c < cols && rank < len(m); c++ {
		p := rank
		for p < len(m) && m[p][c] == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[rank], m[p] = m[p], m[rank]
		inv := inverse(m[rank][c])
		for i := rank + 1; i < len(m); i++ {
			if m[i][c] == 0 {
				continue
			}
			f := m[i][c] * inv % P
			for j := c; j < cols; j++ {
				m[i][j] = (m[i][j] + (P-f)*m[rank][j]) % P
			}
		}
		rank++
	}
	return rank
}

// HasPerfectMatching tests g for a perfect matching with one random Tutte matrix. A yes is always right. A no is
// wrong with probability at most n/P, by the Schwartz-Zippel lemma.
func HasPerfectMatching(g *graphs.Graph, rng *rand.Rand) bool {
	n := g.N()
	if n%2 == 1 {
		return false
	}
	// region tutte-test
	t := TutteMatrix(g, rng)
	return RankModP(t) == n // the determinant is nonzero modulo P
	// endregion
}

// MatchingNumber returns half the rank of a random Tutte matrix of g. By Lovász's theorem this is the largest size
// of a matching, with probability at least 1 - n/P.
func MatchingNumber(g *graphs.Graph, rng *rand.Rand) int {
	return RankModP(TutteMatrix(g, rng)) / 2
}

// Adjacency returns the adjacency matrix of g in float64.
func Adjacency(g *graphs.Graph) [][]float64 {
	n := g.N()
	a := make([][]float64, n)
	for v := range n {
		a[v] = make([]float64, n)
		for _, w := range g.Neighbors(v) {
			a[v][w]++
		}
	}
	return a
}

// LaplacianFloat returns the Laplacian matrix of g in float64.
func LaplacianFloat(g *graphs.Graph) [][]float64 {
	a := Adjacency(g)
	for v := range a {
		for w := range a[v] {
			a[v][w] = -a[v][w]
		}
		a[v][v] += float64(g.Degree(v))
	}
	return a
}

// Eigenvalues returns the eigenvalues of the symmetric matrix a, from the largest to the smallest, by the cyclic
// Jacobi method: each step turns the plane of two coordinates p and q so that the entry (p, q) becomes 0. The sum
// of the squares of the entries off the diagonal decreases at every step, and the sweeps stop when it is below
// 1e-24. The matrix a is not changed.
func Eigenvalues(a [][]float64) []float64 {
	n := len(a)
	m := make([][]float64, n)
	for i := range a {
		m[i] = slices.Clone(a[i])
	}
	for range 100 {
		off := 0.0
		for p := range n {
			for q := p + 1; q < n; q++ {
				off += m[p][q] * m[p][q]
			}
		}
		if off < 1e-24 {
			break
		}
		for p := range n {
			for q := p + 1; q < n; q++ {
				if m[p][q] == 0 {
					continue
				}
				// region jacobi
				// the rotation with c = cos(phi) and s = sin(phi) where cot(2 phi) = theta
				theta := (m[q][q] - m[p][p]) / (2 * m[p][q])
				t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := range n { // the columns p and q: m J
					mkp, mkq := m[k][p], m[k][q]
					m[k][p] = c*mkp - s*mkq
					m[k][q] = s*mkp + c*mkq
				}
				for k := range n { // the rows p and q: J^T m J, which has 0 at (p, q)
					mpk, mqk := m[p][k], m[q][k]
					m[p][k] = c*mpk - s*mqk
					m[q][k] = s*mpk + c*mqk
				}
				// endregion
			}
		}
	}
	ev := make([]float64, n)
	for i := range n {
		ev[i] = m[i][i]
	}
	slices.SortFunc(ev, func(x, y float64) int { return cmp.Compare(y, x) })
	return ev
}
