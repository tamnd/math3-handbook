// Package desargues has the programs of G25 Chapter 2. It tests the figures of Desargues and of Pappus in small planes,
// draws sums and products with a helping point, follows the tables of the proof of Hessenberg's theorem, and computes
// with quaternions.
package desargues

import (
	"math/big"
	"slices"

	"github.com/tamnd/math3-handbook/examples/G25/planes"
)

// Plane is a finite projective plane with tables for joins and meets.
type Plane struct {
	planes.Geometry
	Join [][]int  // Join[p][q] is the number of the line through the points p and q
	Meet [][]int  // Meet[k][l] is the common point of the lines k and l
	On   [][]bool // On[p][l] says that the point p is on the line l
}

// New makes the tables. The geometry must be a projective plane.
func New(g planes.Geometry) *Plane {
	table := func(n, m int) [][]int {
		t := make([][]int, n)
		for i := range t {
			t[i] = make([]int, m)
			for j := range t[i] {
				t[i][j] = -1
			}
		}
		return t
	}
	p := &Plane{Geometry: g, Join: table(g.Points, g.Points), Meet: table(len(g.Lines), len(g.Lines))}
	p.On = make([][]bool, g.Points)
	for x := range p.On {
		p.On[x] = make([]bool, len(g.Lines))
	}
	for j, line := range g.Lines {
		for _, x := range line {
			p.On[x][j] = true
			for _, y := range line {
				if x != y {
					p.Join[x][y] = j
				}
			}
		}
	}
	for x := range g.Points {
		for k := range g.Lines {
			for l := range g.Lines {
				if k != l && p.On[x][k] && p.On[x][l] {
					p.Meet[k][l] = x
				}
			}
		}
	}
	return p
}

// Cross returns the common point of the lines ab and cd.
func (p *Plane) Cross(a, b, c, d int) int { return p.Meet[p.Join[a][b]][p.Join[c][d]] }

// Collinear tests that three points are on one line.
func (p *Plane) Collinear(a, b, c int) bool {
	return a == b || b == c || a == c || p.On[c][p.Join[a][b]]
}

// region figures

// Figure is a pair of triangles in perspective from C.
type Figure struct {
	C    int
	A, B [3]int // the triangles PQR and P'Q'R'
}

// Meets returns the points X, Y and Z of eq:dsrg-meets.
func (p *Plane) Meets(f Figure) (x, y, z int) {
	a, b := f.A, f.B
	return p.Cross(a[0], a[1], b[0], b[1]), p.Cross(a[0], a[2], b[0], b[2]), p.Cross(a[1], a[2], b[1], b[2])
}

// Figures calls yield for each pair of triangles in perspective from a point. The three lines through C are in the
// order of their numbers, and each pair of triangles comes twice, once for each order of the two triangles.
func (p *Plane) Figures(yield func(Figure) bool) {
	for c := range p.Points {
		var pairs [][][2]int
		for j, line := range p.Lines {
			if !p.On[c][j] {
				continue
			}
			var pp [][2]int
			for _, x := range line {
				for _, y := range line {
					if x != c && y != c && x != y {
						pp = append(pp, [2]int{x, y})
					}
				}
			}
			pairs = append(pairs, pp)
		}
		for i := range pairs {
			for j := i + 1; j < len(pairs); j++ {
				for k := j + 1; k < len(pairs); k++ {
					for _, u := range pairs[i] {
						for _, v := range pairs[j] {
							for _, w := range pairs[k] {
								f := Figure{c, [3]int{u[0], v[0], w[0]}, [3]int{u[1], v[1], w[1]}}
								if p.Collinear(u[0], v[0], w[0]) || p.Collinear(u[1], v[1], w[1]) {
									continue
								}
								if !yield(f) {
									return
								}
							}
						}
					}
				}
			}
		}
	}
}

// CountDesargues returns the number of pairs of triangles in perspective, without order, and how many of them close.
func (p *Plane) CountDesargues() (all, closed int) {
	for f := range p.Figures {
		all++
		if p.Collinear(p.Meets(f)) {
			closed++
		}
	}
	return all / 2, closed / 2
}

// endregion

// region drawing

// Frame has the line m with the points O and I, and the line l, of the section on drawing.
type Frame struct{ M, L, O, I int }

// Sum draws the sum of the points a and b of m with the helping point h, as in eq:dsrg-sum.
func (p *Plane) Sum(f Frame, h, a, b int) int {
	x := p.Meet[f.M][f.L]
	y := p.Meet[p.Join[f.O][h]][f.L]
	q := p.Cross(h, x, a, y)
	z := p.Meet[p.Join[h][b]][f.L]
	return p.Meet[p.Join[q][z]][f.M]
}

// Product draws the product of the points a and b of m with the helping point h, as in eq:dsrg-product.
func (p *Plane) Product(f Frame, h, a, b int) int {
	w := p.Meet[p.Join[f.I][h]][f.L]
	q := p.Cross(f.O, h, b, w)
	z := p.Meet[p.Join[h][a]][f.L]
	return p.Meet[p.Join[q][z]][f.M]
}

// endregion

// Table is a table of eq:dsrg-pappus-table.
type Table struct{ A, B [3]int }

// Allowed tests the conditions of the theorem of Pappus: two different lines, three different points on each, and none
// of the six points on both lines.
func (p *Plane) Allowed(t Table) bool {
	for _, r := range [][3]int{t.A, t.B} {
		if r[0] == r[1] || r[0] == r[2] || r[1] == r[2] || !p.Collinear(r[0], r[1], r[2]) {
			return false
		}
	}
	k, l := p.Join[t.A[0]][t.A[1]], p.Join[t.B[0]][t.B[1]]
	return k != l && !slices.Contains(t.A[:], p.Meet[k][l]) && !slices.Contains(t.B[:], p.Meet[k][l])
}

// CrossPoints returns the points C12, C13 and C23 of the table.
func (p *Plane) CrossPoints(t Table) [3]int {
	c := func(i, j int) int { return p.Cross(t.A[i], t.B[j], t.A[j], t.B[i]) }
	return [3]int{c(0, 1), c(0, 2), c(1, 2)}
}

// region hessenberg

// Hessenberg names the vertices of a figure as in the proof of thm:dsrg-hessenberg. It returns the figure with the new
// names, the tables of the proof, and the case: 1 or 2.
func (p *Plane) Hessenberg(f Figure) (Figure, []Table, int) {
	perms := [][3]int{{0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}}
	for _, s := range perms {
		g := Figure{f.C, [3]int{f.A[s[0]], f.A[s[1]], f.A[s[2]]}, [3]int{f.B[s[0]], f.B[s[1]], f.B[s[2]]}}
		o, a, b, c, a1, b1, c1 := g.C, g.A[0], g.A[1], g.A[2], g.B[0], g.B[1], g.B[2]
		if p.Collinear(a, b1, c1) || p.Collinear(b1, a, c) {
			continue
		}
		s0 := p.Cross(a, c, b1, c1)
		s1 := p.Cross(a, b1, o, c)
		u, v := p.Cross(a, b, o, s0), p.Cross(a1, b1, o, s0)
		tables := []Table{{[3]int{o, b, b1}, [3]int{a, s0, c}}, {[3]int{o, a1, a}, [3]int{b1, s0, c1}}}
		if u != v {
			tables = append(tables, Table{[3]int{a, b1, s1}, [3]int{v, u, s0}})
		}
		return g, tables, 1
	}
	g := f
	if !p.Inscribed(g) {
		g.A, g.B = g.B, g.A
	}
	o, a, b, c, a1, b1, c1 := g.C, g.A[0], g.A[1], g.A[2], g.B[0], g.B[1], g.B[2]
	x := p.Cross(a, b, a1, b1)
	h1, h2 := p.Cross(c, x, o, a), p.Cross(c, x, o, b)
	return g, []Table{
		{[3]int{o, c1, c}, [3]int{x, b1, a1}},
		{[3]int{o, c1, c}, [3]int{x, a1, b1}},
		{[3]int{h1, a1, a}, [3]int{b1, h2, b}},
	}, 2
}

// Inscribed tests that the second triangle is inscribed in the first.
func (p *Plane) Inscribed(f Figure) bool {
	a, b := f.A, f.B
	return p.Collinear(b[0], a[1], a[2]) && p.Collinear(b[1], a[0], a[2]) && p.Collinear(b[2], a[0], a[1])
}

// endregion

// region quaternions

// Quaternion has the coefficients of 1, i, j and k.
type Quaternion [4]*big.Rat

// Q returns the quaternion a + bi + cj + dk.
func Q(a, b, c, d int64) Quaternion {
	return Quaternion{big.NewRat(a, 1), big.NewRat(b, 1), big.NewRat(c, 1), big.NewRat(d, 1)}
}

// Add returns x + y.
func (x Quaternion) Add(y Quaternion) Quaternion {
	var z Quaternion
	for i := range z {
		z[i] = new(big.Rat).Add(x[i], y[i])
	}
	return z
}

// Mul returns the product xy.
func (x Quaternion) Mul(y Quaternion) Quaternion {
	z := Q(0, 0, 0, 0)
	index := [4][4]int{{0, 1, 2, 3}, {1, 0, 3, 2}, {2, 3, 0, 1}, {3, 2, 1, 0}}
	sign := [4][4]int64{{1, 1, 1, 1}, {1, -1, 1, -1}, {1, -1, -1, 1}, {1, 1, -1, -1}}
	for i := range x {
		for j := range y {
			t := new(big.Rat).Mul(x[i], y[j])
			t.Mul(t, big.NewRat(sign[i][j], 1))
			z[index[i][j]].Add(z[index[i][j]], t)
		}
	}
	return z
}

// Neg returns -x.
func (x Quaternion) Neg() Quaternion { return x.Mul(Q(-1, 0, 0, 0)) }

// Inv returns the inverse of x, for x that is not 0.
func (x Quaternion) Inv() Quaternion {
	n := new(big.Rat)
	for _, c := range x {
		n.Add(n, new(big.Rat).Mul(c, c))
	}
	z := Quaternion{x[0], new(big.Rat).Neg(x[1]), new(big.Rat).Neg(x[2]), new(big.Rat).Neg(x[3])}
	for i := range z {
		z[i] = new(big.Rat).Quo(z[i], n)
	}
	return z
}

// Equal tests x = y.
func (x Quaternion) Equal(y Quaternion) bool {
	return slices.EqualFunc(x[:], y[:], func(a, b *big.Rat) bool { return a.Cmp(b) == 0 })
}

// Row is a line ax + by + cz = 0 with the coefficients on the left, or a column (x, y, z) of coordinates.
type Row [3]Quaternion

// Apply returns ax + by + cz.
func (r Row) Apply(v Row) Quaternion {
	return r[0].Mul(v[0]).Add(r[1].Mul(v[1])).Add(r[2].Mul(v[2]))
}

// Scale returns the column v with each entry multiplied by t on the right. It is the same point.
func (v Row) Scale(t Quaternion) Row { return Row{v[0].Mul(t), v[1].Mul(t), v[2].Mul(t)} }

// endregion
