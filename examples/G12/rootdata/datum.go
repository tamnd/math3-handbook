package rootdata

import "fmt"

// Datum is a root datum with X = Z^Rank and X^v = Z^Rank, paired by the
// standard scalar product. The rows are the simple roots and simple coroots.
type Datum struct {
	Rank           int
	Roots, Coroots [][]int
}

// region invariants

// Quotient describes Z^rank modulo the span of the rows: the orders of its
// finite cyclic parts, and the rank of its free part.
func Quotient(rank int, rows [][]int) (finite []int, free int) {
	diagonal := Smith(rows)
	for _, d := range diagonal {
		if d > 1 {
			finite = append(finite, d)
		}
	}
	return finite, rank - len(diagonal)
}

// Pi1 gives the fundamental group. Center gives the orders of the finite
// cyclic parts of the center, and the dimension of its torus part.
func (d Datum) Pi1() ([]int, int)    { return Quotient(d.Rank, d.Coroots) }
func (d Datum) Center() ([]int, int) { return Quotient(d.Rank, d.Roots) }
func (d Datum) Dual() Datum          { return Datum{d.Rank, d.Coroots, d.Roots} }

// endregion

// Cartan returns the matrix of the numbers alpha_i(alpha_j^v), with the simple
// roots in the order of the usual pictures of the Dynkin diagrams.
func Cartan(kind byte, n int) [][]int {
	c := make([][]int, n)
	for i := range c {
		c[i] = make([]int, n)
		c[i][i] = 2
	}
	join := func(i, j int) { c[i][j], c[j][i] = -1, -1 }
	for i := 0; i+1 < n; i++ {
		join(i, i+1)
	}
	switch kind {
	case 'A':
	case 'B': // the last root is short, its coroot is long
		c[n-2][n-1] = -2
	case 'C':
		c[n-1][n-2] = -2
	case 'D':
		c[n-2][n-1], c[n-1][n-2] = 0, 0
		join(n-3, n-1)
	case 'E': // a chain of n-1 roots, and the last root at the third one
		c[n-2][n-1], c[n-1][n-2] = 0, 0
		join(2, n-1)
	case 'F':
		c[1][2] = -2
	case 'G':
		c[1][0] = -3
	default:
		panic(fmt.Sprintf("unknown type %c", kind))
	}
	return c
}

// Between returns the semisimple root data with the Cartan matrix c, one for
// each lattice X between the root lattice and the weight lattice. The first
// one is simply connected, and the last one has a trivial center.
func Between(c [][]int) []Datum {
	n := len(c)
	var found []Datum
	seen := map[string]bool{}
	elements := classes(c)
	for _, u := range elements {
		for _, v := range elements {
			rows := append([][]int{u, v}, c...)
			b := hermite(rows, n)
			if key := fmt.Sprint(b); !seen[key] {
				seen[key] = true
				found = append(found, fromBasis(c, b))
			}
		}
	}
	for i := range found { // few entries: sort by the order of the center
		for j := i; j > 0 && size(found[j]) > size(found[j-1]); j-- {
			found[j], found[j-1] = found[j-1], found[j]
		}
	}
	return found
}

func size(d Datum) int {
	finite, _ := d.Center()
	n := 1
	for _, k := range finite {
		n *= k
	}
	return n
}

// classes returns one weight for each class of the weight lattice modulo the
// root lattice, in the coordinates of the fundamental weights.
func classes(c [][]int) [][]int {
	n := len(c)
	h := hermite(c, n)
	list := [][]int{make([]int, n)}
	for i := 0; i < n; i++ {
		var next [][]int
		for _, v := range list {
			for k := 0; k < h[i][i]; k++ {
				w := append([]int(nil), v...)
				w[i] = k
				next = append(next, w)
			}
		}
		list = next
	}
	return list
}

// hermite returns the reduced upper triangular basis of the lattice of rank n
// in Z^n that the rows span.
func hermite(rows [][]int, n int) [][]int {
	a := make([][]int, len(rows))
	for i := range rows {
		a[i] = append([]int(nil), rows[i]...)
	}
	for k := 0; k < n; k++ {
		for i := k + 1; i < len(a); i++ {
			for a[i][k] != 0 { // the algorithm of Euclid on two rows
				q := a[k][k] / a[i][k]
				for j := range a[k] {
					a[k][j] -= q * a[i][j]
				}
				a[k], a[i] = a[i], a[k]
			}
		}
		if a[k][k] < 0 {
			for j := range a[k] {
				a[k][j] = -a[k][j]
			}
		}
		for i := 0; i < k; i++ {
			q := a[i][k] / a[k][k]
			if a[i][k]-q*a[k][k] < 0 {
				q--
			}
			for j := range a[i] {
				a[i][j] -= q * a[k][j]
			}
		}
	}
	return a[:n]
}

// fromBasis makes the datum whose character lattice has the rows of b as a
// basis, in the coordinates of the fundamental weights. The matrix b is upper
// triangular.
func fromBasis(c, b [][]int) Datum {
	n := len(c)
	d := Datum{Rank: n}
	for i := range c {
		rest := append([]int(nil), c[i]...)
		root := make([]int, n)
		coroot := make([]int, n)
		for k := 0; k < n; k++ {
			root[k] = rest[k] / b[k][k]
			for j := k; j < n; j++ {
				rest[j] -= root[k] * b[k][j]
			}
			coroot[k] = b[k][i]
		}
		d.Roots = append(d.Roots, root)
		d.Coroots = append(d.Coroots, coroot)
	}
	return d
}
