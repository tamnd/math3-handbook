// Package cup computes cup products of cochains on Delta complexes, the
// algorithms of G5 Chapter 10. A Delta complex is stored by the faces of its
// simplices, so an ordered simplicial complex (FromFacets), the square
// complexes of the torus, the projective plane and the Klein bottle of
// Section 6.3, and the coned polygon of a surface word (Polygon) all have the
// same form. Cup multiplies two cochains by the front face and the back face
// of each simplex (alg:cup-aw). Cohomology finds a basis of H^n with
// coefficients in Z/p for a prime p, and Table gives the matrix of the cup
// product from H^1 x H^1 to H^2 when H^2 has dimension 1 (alg:cup-table).
package cup

import (
	"fmt"
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/G5/surfaces"
)

// Complex is a finite Delta complex. Faces[n][k] lists the faces
// d_0 x, ..., d_n x of the k-th n-simplex x, as indices of (n-1)-simplices.
// The entries of Faces[0] are empty.
type Complex struct {
	Faces [][][]int
}

// Dim returns the largest n with an n-simplex.
func (c *Complex) Dim() int { return len(c.Faces) - 1 }

// Count returns the number of n-simplices, 0 outside the range.
func (c *Complex) Count(n int) int {
	if n < 0 || n >= len(c.Faces) {
		return 0
	}
	return len(c.Faces[n])
}

// Check verifies the identities d_i d_j = d_{j-1} d_i for i < j.
func (c *Complex) Check() error {
	for n := 2; n <= c.Dim(); n++ {
		for k, f := range c.Faces[n] {
			for j := 0; j <= n; j++ {
				for i := 0; i < j; i++ {
					l := c.Faces[n-1][f[j]][i]
					r := c.Faces[n-1][f[i]][j-1]
					if l != r {
						return fmt.Errorf("cup: simplex %d of dimension %d: d_%d d_%d = %d, d_%d d_%d = %d", k, n, i, j, l, j-1, i, r)
					}
				}
			}
		}
	}
	return nil
}

// FromFacets returns the ordered simplicial complex of all nonempty subsets
// of the given facets, on the vertices 0, 1, ... in their natural order.
// The simplices of each dimension are sorted lexicographically.
func FromFacets(facets [][]int) *Complex {
	seen := map[string]bool{}
	var byDim [][][]int
	for _, f := range facets {
		s := append([]int(nil), f...)
		sort.Ints(s)
		for mask := 1; mask < 1<<len(s); mask++ {
			var sub []int
			for i, v := range s {
				if mask&(1<<i) != 0 {
					sub = append(sub, v)
				}
			}
			key := fmt.Sprint(sub)
			if seen[key] {
				continue
			}
			seen[key] = true
			for len(byDim) < len(sub) {
				byDim = append(byDim, nil)
			}
			byDim[len(sub)-1] = append(byDim[len(sub)-1], sub)
		}
	}
	index := make([]map[string]int, len(byDim))
	for n := range byDim {
		sort.Slice(byDim[n], func(a, b int) bool {
			x, y := byDim[n][a], byDim[n][b]
			for i := range x {
				if x[i] != y[i] {
					return x[i] < y[i]
				}
			}
			return false
		})
		index[n] = map[string]int{}
		for k, s := range byDim[n] {
			index[n][fmt.Sprint(s)] = k
		}
	}
	c := &Complex{Faces: make([][][]int, len(byDim))}
	for n := range byDim {
		c.Faces[n] = make([][]int, len(byDim[n]))
		for k, s := range byDim[n] {
			if n == 0 {
				c.Faces[0][k] = []int{}
				continue
			}
			f := make([]int, n+1)
			for i := range s {
				face := append(append([]int(nil), s[:i]...), s[i+1:]...)
				f[i] = index[n-1][fmt.Sprint(face)]
			}
			c.Faces[n][k] = f
		}
	}
	return c
}

// square builds a Delta complex with the vertices given by the ends of the
// three edges a, b, c (each as {end, start}) and the faces of the two
// triangles sigma and tau of Section 6.3.
func square(vertices int, edges [3][2]int, sigma, tau [3]int) *Complex {
	c := &Complex{Faces: [][][]int{make([][]int, vertices), nil, nil}}
	for v := range c.Faces[0] {
		c.Faces[0][v] = []int{}
	}
	for _, e := range edges {
		c.Faces[1] = append(c.Faces[1], []int{e[0], e[1]})
	}
	c.Faces[2] = [][]int{sigma[:], tau[:]}
	return c
}

// The edges a, b, c are the simplices 0, 1, 2 of dimension 1, and the
// triangles sigma, tau are the simplices 0, 1 of dimension 2.
const (
	A, B, C    = 0, 1, 2
	Sigma, Tau = 0, 1
)

// Torus returns the Delta complex of the torus of Section 6.3, with one
// vertex, d(sigma) = (b, c, a) and d(tau) = (a, c, b).
func Torus() *Complex {
	return square(1, [3][2]int{{0, 0}, {0, 0}, {0, 0}}, [3]int{B, C, A}, [3]int{A, C, B})
}

// RP2 returns the Delta complex of the projective plane of Section 6.3: the
// vertices v = 0 and w = 1, the edges a and b from v to w, the loop c at v,
// d(sigma) = (b, a, c) and d(tau) = (a, b, c).
func RP2() *Complex {
	return square(2, [3][2]int{{1, 0}, {1, 0}, {0, 0}}, [3]int{B, A, C}, [3]int{A, B, C})
}

// Klein returns the Delta complex of the Klein bottle of Section 6.3, with
// one vertex, d(sigma) = (b, a, c) and d(tau) = (a, c, b).
func Klein() *Complex {
	return square(1, [3][2]int{{0, 0}, {0, 0}, {0, 0}}, [3]int{B, A, C}, [3]int{A, C, B})
}

// Polygon returns a Delta complex of the surface of a word, coned from the
// centre of the polygon. Its vertices are the vertex classes of the word and
// the centre, which comes last. Its edges are the letters, in the order of
// first appearance, and then one spoke from each corner i to the centre. Its
// triangles are the cones on the sides, the triangle i on the side i. The
// centre is the last vertex of each triangle.
func Polygon(w surfaces.Word) *Complex {
	cls := w.Classes()
	k := len(w)
	V := w.Vertices()
	letter := map[int]int{}
	var edges [][]int
	for i, x := range w {
		a := x
		if a < 0 {
			a = -a
		}
		if _, ok := letter[a]; ok {
			continue
		}
		letter[a] = len(edges)
		s, t := cls[i], cls[(i+1)%k]
		if x < 0 {
			s, t = t, s
		}
		edges = append(edges, []int{t, s})
	}
	E := len(edges)
	for i := 0; i < k; i++ {
		edges = append(edges, []int{V, cls[i]})
	}
	spoke := func(i int) int { return E + i%k }
	var tri [][]int
	for i, x := range w {
		a := x
		if a < 0 {
			a = -a
		}
		if x > 0 {
			tri = append(tri, []int{spoke(i + 1), spoke(i), letter[a]})
		} else {
			tri = append(tri, []int{spoke(i), spoke(i + 1), letter[a]})
		}
	}
	verts := make([][]int, V+1)
	for v := range verts {
		verts[v] = []int{}
	}
	return &Complex{Faces: [][][]int{verts, edges, tri}}
}

// Letters returns the number of letters of a word, the edges 0, ..., E-1 of
// Polygon(w).
func Letters(w surfaces.Word) int {
	return len(w) / 2
}

// Front returns the index of the front p-face [v_0, ..., v_p] of the k-th
// n-simplex: d_{p+1} ... d_n applied to it, d_n first.
func (c *Complex) Front(n, k, p int) int {
	for j := n; j > p; j-- {
		k = c.Faces[j][k][j]
	}
	return k
}

// Back returns the index of the back q-face [v_{n-q}, ..., v_n] of the k-th
// n-simplex: d_0 applied n - q times.
func (c *Complex) Back(n, k, q int) int {
	for j := n; j > q; j-- {
		k = c.Faces[j][k][0]
	}
	return k
}

// Cochain is a cochain of one degree: its values on the simplices of that
// degree, in their order.
type Cochain []int

func reduce(x, m int) int {
	if m == 0 {
		return x
	}
	x %= m
	if x < 0 {
		x += m
	}
	return x
}

// Cup returns the cup product of the p-cochain phi and the q-cochain psi,
// with values in Z for m = 0 and in Z/m otherwise (alg:cup-aw):
// (phi cup psi)(x) = phi(front p-face of x) psi(back q-face of x).
func (c *Complex) Cup(p int, phi Cochain, q int, psi Cochain, m int) Cochain {
	n := p + q
	out := make(Cochain, c.Count(n))
	for k := range out {
		out[k] = reduce(phi[c.Front(n, k, p)]*psi[c.Back(n, k, q)], m)
	}
	return out
}

// Coboundary returns delta phi = phi o boundary, an (n+1)-cochain.
func (c *Complex) Coboundary(n int, phi Cochain, m int) Cochain {
	out := make(Cochain, c.Count(n+1))
	for k := range out {
		s := 0
		for i, f := range c.Faces[n+1][k] {
			if i%2 == 0 {
				s += phi[f]
			} else {
				s -= phi[f]
			}
		}
		out[k] = reduce(s, m)
	}
	return out
}

// Boundary returns the boundary of the n-chain x, an (n-1)-chain.
func (c *Complex) Boundary(n int, x []int) []int {
	out := make([]int, c.Count(n-1))
	for k, m := range x {
		for i, f := range c.Faces[n][k] {
			if i%2 == 0 {
				out[f] += m
			} else {
				out[f] -= m
			}
		}
	}
	return out
}

// Eval returns the value phi(x) of a cochain on a chain, reduced modulo m.
func Eval(phi Cochain, x []int, m int) int {
	s := 0
	for k := range x {
		s += phi[k] * x[k]
	}
	return reduce(s, m)
}

// Group is the cohomology H^n(X; Z/p) of a complex for a prime p. Basis
// holds cocycles whose classes form a basis, and Boundaries spans the
// coboundaries.
type Group struct {
	N, P       int
	Basis      []Cochain
	Boundaries []Cochain
	c          *Complex
}

// Cohomology returns H^n(X; Z/p) for a prime p.
func (c *Complex) Cohomology(n, p int) Group {
	g := Group{N: n, P: p, c: c}
	if n > 0 {
		for v := 0; v < c.Count(n-1); v++ {
			e := make(Cochain, c.Count(n-1))
			e[v] = 1
			g.Boundaries = append(g.Boundaries, c.Coboundary(n-1, e, p))
		}
	}
	// The cocycles: the kernel of the matrix of delta, row j holding the
	// coefficients of the value of delta phi on the (n+1)-simplex j.
	rows := make([][]int, c.Count(n+1))
	for j := range rows {
		rows[j] = make([]int, c.Count(n))
		for i, f := range c.Faces[n+1][j] {
			if i%2 == 0 {
				rows[j][f] = reduce(rows[j][f]+1, p)
			} else {
				rows[j][f] = reduce(rows[j][f]-1, p)
			}
		}
	}
	cocycles := kernel(rows, c.Count(n), p)
	span := append([]Cochain(nil), g.Boundaries...)
	r := rank(span, p)
	for _, z := range cocycles {
		if rank(append(span, z), p) > r {
			span = append(span, z)
			g.Basis = append(g.Basis, z)
			r++
		}
	}
	return g
}

// Coords returns the coordinates of the class of the cocycle phi in Basis.
func (g Group) Coords(phi Cochain) ([]int, error) {
	cols := append(append([]Cochain(nil), g.Basis...), g.Boundaries...)
	x, ok := solve(cols, phi, g.P)
	if !ok {
		return nil, fmt.Errorf("cup: not a cocycle")
	}
	return x[:len(g.Basis)], nil
}

// Table returns the matrix of the cup product H^1 x H^1 -> H^2 with
// coefficients in Z/p, in the basis of Cohomology(1, p), when H^2(X; Z/p)
// has dimension 1 (alg:cup-table). The entry (i, j) is the coordinate of
// alpha_i cup alpha_j.
func (c *Complex) Table(p int) ([][]int, error) {
	h1, h2 := c.Cohomology(1, p), c.Cohomology(2, p)
	if len(h2.Basis) != 1 {
		return nil, fmt.Errorf("cup: H^2 has dimension %d, not 1", len(h2.Basis))
	}
	r := len(h1.Basis)
	t := make([][]int, r)
	for i := range t {
		t[i] = make([]int, r)
		for j := range t[i] {
			x, err := h2.Coords(c.Cup(1, h1.Basis[i], 1, h1.Basis[j], p))
			if err != nil {
				return nil, err
			}
			t[i][j] = x[0]
		}
	}
	return t, nil
}

// Rank returns the rank of a square matrix over Z/p.
func Rank(t [][]int, p int) int {
	rows := make([]Cochain, len(t))
	for i := range t {
		rows[i] = append(Cochain(nil), t[i]...)
	}
	return rank(rows, p)
}

// inv returns the inverse of a modulo the prime p.
func inv(a, p int) int {
	r, b := 1, reduce(a, p)
	for e := p - 2; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * b % p
		}
		b = b * b % p
	}
	return r
}

// echelon reduces the rows modulo p and returns them with the pivot columns.
func echelon(rows [][]int, cols, p int) ([][]int, []int) {
	m := make([][]int, len(rows))
	for i := range rows {
		m[i] = make([]int, cols)
		for j := 0; j < cols && j < len(rows[i]); j++ {
			m[i][j] = reduce(rows[i][j], p)
		}
	}
	var pivots []int
	r := 0
	for j := 0; j < cols && r < len(m); j++ {
		s := -1
		for i := r; i < len(m); i++ {
			if m[i][j] != 0 {
				s = i
				break
			}
		}
		if s < 0 {
			continue
		}
		m[r], m[s] = m[s], m[r]
		iv := inv(m[r][j], p)
		for l := range m[r] {
			m[r][l] = m[r][l] * iv % p
		}
		for i := range m {
			if i != r && m[i][j] != 0 {
				f := m[i][j]
				for l := range m[i] {
					m[i][l] = reduce(m[i][l]-f*m[r][l], p)
				}
			}
		}
		pivots = append(pivots, j)
		r++
	}
	return m[:r], pivots
}

func rank(vs []Cochain, p int) int {
	if len(vs) == 0 {
		return 0
	}
	rows := make([][]int, len(vs))
	for i := range vs {
		rows[i] = vs[i]
	}
	_, piv := echelon(rows, len(vs[0]), p)
	return len(piv)
}

// kernel returns a basis of the vectors x of length cols with rows x = 0.
func kernel(rows [][]int, cols, p int) []Cochain {
	m, piv := echelon(rows, cols, p)
	isPiv := map[int]int{}
	for r, j := range piv {
		isPiv[j] = r
	}
	var out []Cochain
	for f := 0; f < cols; f++ {
		if _, ok := isPiv[f]; ok {
			continue
		}
		x := make(Cochain, cols)
		x[f] = 1
		for r, j := range piv {
			x[j] = reduce(-m[r][f], p)
		}
		out = append(out, x)
	}
	return out
}

// solve finds coefficients x with sum x_i cols_i = target modulo p.
func solve(cols []Cochain, target Cochain, p int) ([]int, bool) {
	n := len(target)
	rows := make([][]int, n)
	for i := 0; i < n; i++ {
		rows[i] = make([]int, len(cols)+1)
		for j := range cols {
			rows[i][j] = cols[j][i]
		}
		rows[i][len(cols)] = target[i]
	}
	m, piv := echelon(rows, len(cols)+1, p)
	x := make([]int, len(cols))
	for r, j := range piv {
		if j == len(cols) {
			return nil, false
		}
		x[j] = m[r][len(cols)]
	}
	return x, true
}

// FundamentalCycle returns a primitive integer n-cycle that spans the
// rational n-cycles, when they form a line, and false otherwise.
func (c *Complex) FundamentalCycle(n int) ([]int, bool) {
	cols := c.Count(n)
	rows := make([][]*big.Rat, c.Count(n-1))
	for i := range rows {
		rows[i] = make([]*big.Rat, cols)
		for j := range rows[i] {
			rows[i][j] = new(big.Rat)
		}
	}
	for k := 0; k < cols; k++ {
		for i, f := range c.Faces[n][k] {
			d := big.NewRat(1, 1)
			if i%2 == 1 {
				d.Neg(d)
			}
			rows[f][k].Add(rows[f][k], d)
		}
	}
	// Gauss-Jordan elimination over the rationals.
	var piv []int
	r := 0
	for j := 0; j < cols && r < len(rows); j++ {
		s := -1
		for i := r; i < len(rows); i++ {
			if rows[i][j].Sign() != 0 {
				s = i
				break
			}
		}
		if s < 0 {
			continue
		}
		rows[r], rows[s] = rows[s], rows[r]
		iv := new(big.Rat).Inv(rows[r][j])
		for l := range rows[r] {
			rows[r][l].Mul(rows[r][l], iv)
		}
		for i := range rows {
			if i != r && rows[i][j].Sign() != 0 {
				f := new(big.Rat).Set(rows[i][j])
				for l := range rows[i] {
					rows[i][l].Sub(rows[i][l], new(big.Rat).Mul(f, rows[r][l]))
				}
			}
		}
		piv = append(piv, j)
		r++
	}
	if cols-len(piv) != 1 {
		return nil, false
	}
	free := -1
	isPiv := map[int]bool{}
	for _, j := range piv {
		isPiv[j] = true
	}
	for j := 0; j < cols; j++ {
		if !isPiv[j] {
			free = j
		}
	}
	x := make([]*big.Rat, cols)
	x[free] = big.NewRat(1, 1)
	for k, j := range piv {
		x[j] = new(big.Rat).Neg(rows[k][free])
	}
	den := big.NewInt(1)
	for _, v := range x {
		den.Mul(den, new(big.Int).Div(v.Denom(), new(big.Int).GCD(nil, nil, den, v.Denom())))
	}
	out := make([]int, cols)
	g := new(big.Int)
	for j, v := range x {
		num := new(big.Int).Mul(v.Num(), new(big.Int).Div(den, v.Denom()))
		out[j] = int(num.Int64())
		g.GCD(nil, nil, g, new(big.Int).Abs(num))
	}
	for j := range out {
		out[j] /= int(g.Int64())
	}
	return out, true
}

// LetterCocycle returns, for a word in which each letter occurs once with
// each exponent, the integer 1-cocycle on Polygon(w) that is 1 on the letter
// with the index e, 0 on the other letters, and 0 on the spoke of corner 0.
// Its values on the other spokes follow from delta = 0 on each triangle.
func LetterCocycle(w surfaces.Word, e int) (Cochain, error) {
	if !w.Orientable() {
		return nil, fmt.Errorf("cup: %v is not orientable", w)
	}
	c := Polygon(w)
	E := Letters(w)
	phi := make(Cochain, c.Count(1))
	phi[e] = 1
	k := len(w)
	// On the triangle i, delta phi = 0 says phi(spoke(i+1)) = phi(spoke(i))
	// - phi(letter) for x > 0 and phi(spoke(i+1)) = phi(spoke(i)) +
	// phi(letter) for x < 0.
	for i := 0; i+1 < k; i++ {
		l := c.Faces[2][i][2]
		if w[i] > 0 {
			phi[E+i+1] = phi[E+i] - phi[l]
		} else {
			phi[E+i+1] = phi[E+i] + phi[l]
		}
	}
	for _, v := range c.Coboundary(1, phi, 0) {
		if v != 0 {
			return nil, fmt.Errorf("cup: letter cocycle is not a cocycle")
		}
	}
	return phi, nil
}
