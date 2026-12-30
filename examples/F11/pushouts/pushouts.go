// Package pushouts has the programs of F11 Chapter 6. It builds finite cell complexes with their cellular chains,
// forms the homotopy pushout of two cellular maps as a double mapping cylinder, and computes rational Betti numbers
// and Euler characteristics. It also forms pushouts of finite sets, and the mapping torus of a permutation.
//
// A finite model shows examples. It proves no theorem of type theory.
package pushouts

import (
	"math/big"
)

// Complex is a finite cell complex, given by its cellular chain complex. Dim[k] is the number of k-cells.
// Bd[k] is the boundary from k-cells to (k-1)-cells: Bd[k][i][j] is the coefficient of the (k-1)-cell j in the
// boundary of the k-cell i. Bd[0] is empty.
type Complex struct {
	Dim []int
	Bd  [][][]int
}

// Map is a cellular chain map between two complexes: M[k][i][j] is the coefficient of the k-cell j of the target
// in the image of the k-cell i of the source.
type Map struct {
	From, To Complex
	M        [][][]int
}

func zeros(r, c int) [][]int {
	m := make([][]int, r)
	for i := range m {
		m[i] = make([]int, c)
	}
	return m
}

func (x Complex) dim(k int) int {
	if k < 0 || k >= len(x.Dim) {
		return 0
	}
	return x.Dim[k]
}

func (x Complex) bd(k int) [][]int {
	if k <= 0 || k >= len(x.Bd) || x.Bd[k] == nil {
		return zeros(x.dim(k), x.dim(k-1))
	}
	return x.Bd[k]
}

func (f Map) at(k int) [][]int {
	if k < 0 || k >= len(f.M) || f.M[k] == nil {
		return zeros(f.From.dim(k), f.To.dim(k))
	}
	return f.M[k]
}

// Point is the complex with one 0-cell.
func Point() Complex { return Discrete(1) }

// Discrete is the complex with n 0-cells and no other cells. It models Fin(n), and 2 for n = 2.
func Discrete(n int) Complex {
	return Complex{Dim: []int{n}, Bd: [][][]int{nil}}
}

// Sphere is the complex of S^n: two 0-cells for n = 0, and one 0-cell and one n-cell for n >= 1.
func Sphere(n int) Complex {
	if n == 0 {
		return Discrete(2)
	}
	x := Complex{Dim: make([]int, n+1), Bd: make([][][]int, n+1)}
	x.Dim[0], x.Dim[n] = 1, 1
	x.Bd[n] = zeros(1, x.dim(n-1))
	return x
}

// ToPoint is the cellular map from x to the point.
func ToPoint(x Complex) Map {
	m := Map{From: x, To: Point(), M: make([][][]int, len(x.Dim))}
	m.M[0] = zeros(x.dim(0), 1)
	for i := range m.M[0] {
		m.M[0][i][0] = 1
	}
	return m
}

// DiscreteMap is the map Fin(n) -> Fin(m) with the values v.
func DiscreteMap(v []int, m int) Map {
	f := Map{From: Discrete(len(v)), To: Discrete(m), M: [][][]int{zeros(len(v), m)}}
	for i, j := range v {
		f.M[0][i][j] = 1
	}
	return f
}

// region cylinder

// Pushout returns the double mapping cylinder of B <-f- A -g-> C. Its cells are the cells of B, then the cells of
// C, then a (k+1)-cell e x I for each k-cell e of A, with the boundary (de) x I + (-1)^k (g(e) - f(e)).
func Pushout(f, g Map) Complex {
	a, b, c := f.From, f.To, g.To
	top := max(len(b.Dim), len(c.Dim), len(a.Dim)+1)
	p := Complex{Dim: make([]int, top), Bd: make([][][]int, top)}
	for k := range p.Dim {
		p.Dim[k] = b.dim(k) + c.dim(k) + a.dim(k-1)
	}
	for k := 1; k < top; k++ {
		m := zeros(p.Dim[k], p.Dim[k-1])
		bb, cb := b.bd(k), c.bd(k)
		for i := range b.dim(k) {
			copy(m[i][:b.dim(k-1)], bb[i])
		}
		for i := range c.dim(k) {
			copy(m[b.dim(k)+i][b.dim(k-1):b.dim(k-1)+c.dim(k-1)], cb[i])
		}
		sign := 1
		if (k-1)%2 == 1 {
			sign = -1
		}
		ab, fk, gk := a.bd(k-1), f.at(k-1), g.at(k-1)
		off := b.dim(k-1) + c.dim(k-1)
		for i := range a.dim(k - 1) {
			row := m[b.dim(k)+c.dim(k)+i]
			for j := range a.dim(k - 2) {
				row[off+j] += ab[i][j]
			}
			for j := range b.dim(k - 1) {
				row[j] -= sign * fk[i][j]
			}
			for j := range c.dim(k - 1) {
				row[b.dim(k-1)+j] += sign * gk[i][j]
			}
		}
		p.Bd[k] = m
	}
	return p
}

// endregion

// Suspension returns the unreduced suspension of x, the pushout of 1 <- x -> 1.
func Suspension(x Complex) Complex { return Pushout(ToPoint(x), ToPoint(x)) }

// Product returns the product complex x * y with the cells (e, e'), ordered by the cells of x first. It also
// returns the two projections. The boundary is d(e, e') = (de, e') + (-1)^|e| (e, de').
func Product(x, y Complex) (Complex, Map, Map) {
	top := len(x.Dim) + len(y.Dim) - 1
	p := Complex{Dim: make([]int, top), Bd: make([][][]int, top)}
	// index[k] maps (i, j, l) with i + j = k to the position of the cell (l-th i-cell of x, m-th j-cell of y).
	type key struct{ i, a, b int }
	index := make([]map[key]int, top)
	for k := range top {
		index[k] = map[key]int{}
		for i := 0; i <= k; i++ {
			for a := range x.dim(i) {
				for b := range y.dim(k - i) {
					index[k][key{i, a, b}] = p.Dim[k]
					p.Dim[k]++
				}
			}
		}
	}
	for k := 1; k < top; k++ {
		m := zeros(p.Dim[k], p.Dim[k-1])
		for kk, r := range index[k] {
			i, j := kk.i, k-kk.i
			if i >= 1 {
				for a2, v := range x.bd(i)[kk.a] {
					if v != 0 {
						m[r][index[k-1][key{i - 1, a2, kk.b}]] += v
					}
				}
			}
			if j >= 1 {
				s := 1
				if i%2 == 1 {
					s = -1
				}
				for b2, v := range y.bd(j)[kk.b] {
					if v != 0 {
						m[r][index[k-1][key{i, kk.a, b2}]] += s * v
					}
				}
			}
		}
		p.Bd[k] = m
	}
	px := Map{From: p, To: x, M: make([][][]int, top)}
	py := Map{From: p, To: y, M: make([][][]int, top)}
	for k := range top {
		px.M[k] = zeros(p.Dim[k], x.dim(k))
		py.M[k] = zeros(p.Dim[k], y.dim(k))
		for kk, r := range index[k] {
			if kk.i == k {
				px.M[k][r][kk.a] = 1
			}
			if kk.i == 0 {
				py.M[k][r][kk.b] = 1
			}
		}
	}
	return p, px, py
}

// Join returns the join of x and y, the pushout of x <- x * y -> y along the projections.
func Join(x, y Complex) Complex {
	_, px, py := Product(x, y)
	return Pushout(px, py)
}

// SquareZero reports whether every composite of two boundaries of x is zero.
func SquareZero(x Complex) bool {
	for k := 2; k < len(x.Dim); k++ {
		d1, d2 := x.bd(k), x.bd(k-1)
		for i := range d1 {
			for l := range x.dim(k - 2) {
				s := 0
				for j := range d1[i] {
					s += d1[i][j] * d2[j][l]
				}
				if s != 0 {
					return false
				}
			}
		}
	}
	return true
}

// IsChainMap reports whether f commutes with the boundaries.
func IsChainMap(f Map) bool {
	for k := 1; k < len(f.From.Dim); k++ {
		db, fk, fk1, dt := f.From.bd(k), f.at(k), f.at(k-1), f.To.bd(k)
		for i := range f.From.dim(k) {
			for l := range f.To.dim(k - 1) {
				s := 0
				for j := range f.From.dim(k - 1) {
					s += db[i][j] * fk1[j][l]
				}
				for j := range f.To.dim(k) {
					s -= fk[i][j] * dt[j][l]
				}
				if s != 0 {
					return false
				}
			}
		}
	}
	return true
}

// Rank returns the rank of an integer matrix over the rationals.
func Rank(m [][]int) int {
	if len(m) == 0 {
		return 0
	}
	a := make([][]*big.Rat, len(m))
	for i := range m {
		a[i] = make([]*big.Rat, len(m[i]))
		for j, v := range m[i] {
			a[i][j] = big.NewRat(int64(v), 1)
		}
	}
	rank, cols := 0, len(m[0])
	for c := 0; c < cols && rank < len(a); c++ {
		p := -1
		for r := rank; r < len(a); r++ {
			if a[r][c].Sign() != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			continue
		}
		a[rank], a[p] = a[p], a[rank]
		for r := rank + 1; r < len(a); r++ {
			if a[r][c].Sign() == 0 {
				continue
			}
			q := new(big.Rat).Quo(a[r][c], a[rank][c])
			for j := c; j < cols; j++ {
				a[r][j].Sub(a[r][j], new(big.Rat).Mul(q, a[rank][j]))
			}
		}
		rank++
	}
	return rank
}

// region betti

// Betti returns the rational Betti numbers b_k = dim C_k - rank d_k - rank d_(k+1), with trailing zeros removed.
func Betti(x Complex) []int {
	out := make([]int, len(x.Dim))
	for k := range x.Dim {
		out[k] = x.Dim[k] - Rank(x.bd(k)) - Rank(x.bd(k+1))
	}
	for len(out) > 1 && out[len(out)-1] == 0 {
		out = out[:len(out)-1]
	}
	return out
}

// endregion

// Euler returns the Euler characteristic, the alternating sum of the numbers of cells.
func Euler(x Complex) int {
	s := 0
	for k, n := range x.Dim {
		if k%2 == 0 {
			s += n
		} else {
			s -= n
		}
	}
	return s
}

// UnionFind is a partition of {0, ..., n-1} into classes.
type UnionFind []int

// NewUnionFind returns the partition of {0, ..., n-1} into one-point classes.
func NewUnionFind(n int) UnionFind {
	u := make(UnionFind, n)
	for i := range u {
		u[i] = i
	}
	return u
}

// Find returns the representative of the class of i.
func (u UnionFind) Find(i int) int {
	for u[i] != i {
		u[i] = u[u[i]]
		i = u[i]
	}
	return i
}

// Union merges the classes of i and j.
func (u UnionFind) Union(i, j int) { u[u.Find(i)] = u.Find(j) }

// Classes returns the number of classes.
func (u UnionFind) Classes() int {
	n := 0
	for i := range u {
		if u.Find(i) == i {
			n++
		}
	}
	return n
}

// region sets

// SetPushout returns the number of elements of the pushout of the finite sets {0..nb-1} <-f- {0..na-1} -g-> {0..nc-1},
// the quotient of the disjoint union by f(a) ~ g(a). It has no paths: two glued points become one point.
func SetPushout(nb, nc int, f, g []int) int {
	u := NewUnionFind(nb + nc)
	for a := range f {
		u.Union(f[a], nb+g[a])
	}
	return u.Classes()
}

// endregion

// region torus

// Cycles returns the number of cycles of the permutation p, fixed points included.
func Cycles(p []int) int {
	seen := make([]bool, len(p))
	n := 0
	for i := range p {
		if seen[i] {
			continue
		}
		n++
		for j := i; !seen[j]; j = p[j] {
			seen[j] = true
		}
	}
	return n
}

// TorusComponents returns the number of components of the graph with the vertices {0..n-1} and an edge from x to
// p[x] for each x: the picture of the mapping torus of p, cut at the base point.
func TorusComponents(p []int) int {
	u := NewUnionFind(len(p))
	for x, y := range p {
		u.Union(x, y)
	}
	return u.Classes()
}

// Coequalizer returns the complex of the coequalizer of id and p on Fin(n), the pushout of
// Fin(n) <-[id, p]- Fin(n) + Fin(n) -fold-> Fin(n).
func Coequalizer(p []int) Complex {
	n := len(p)
	left := make([]int, 2*n)
	fold := make([]int, 2*n)
	for x := range n {
		left[x], left[n+x] = x, p[x]
		fold[x], fold[n+x] = x, x
	}
	return Pushout(DiscreteMap(left, n), DiscreteMap(fold, n))
}

// endregion
