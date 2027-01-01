package rsk

import "errors"

// A Partition is a weakly decreasing list of positive parts.
type Partition []int

// Equal reports whether p and q have the same parts.
func (p Partition) Equal(q Partition) bool {
	if len(p) != len(q) {
		return false
	}
	for i := range p {
		if p[i] != q[i] {
			return false
		}
	}
	return true
}

// Size returns the sum of the parts.
func (p Partition) Size() int {
	n := 0
	for _, v := range p {
		n += v
	}
	return n
}

// Conjugate returns the partition of the column lengths.
func (p Partition) Conjugate() Partition {
	if len(p) == 0 {
		return Partition{}
	}
	c := make(Partition, p[0])
	for _, v := range p {
		for j := range v {
			c[j]++
		}
	}
	return c
}

func (p Partition) part(i int) int {
	if i < len(p) {
		return p[i]
	}
	return 0
}

// addCell returns p with one more cell in row r (from 0).
func (p Partition) addCell(r int) Partition {
	q := append(Partition(nil), p...)
	if r == len(q) {
		return append(q, 1)
	}
	q[r]++
	return q
}

// union and meet take the larger and the smaller part in each row.
func union(p, q Partition) Partition {
	r := make(Partition, max(len(p), len(q)))
	for i := range r {
		r[i] = max(p.part(i), q.part(i))
	}
	return r
}

func meet(p, q Partition) Partition {
	var r Partition
	for i := 0; i < min(len(p), len(q)); i++ {
		r = append(r, min(p[i], q[i]))
	}
	return r
}

// addedRow returns the row of the one cell of q/p, for p ⊂ q with one cell
// more.
func addedRow(p, q Partition) int {
	for i := range q {
		if q[i] != p.part(i) {
			return i
		}
	}
	return -1
}

// LocalRule returns the partition at the lower right corner of a square of a
// growth diagram from the other three corners: nu at the upper left, mu at
// the upper right, kappa at the lower left, and x tells whether the square
// holds an X.
func LocalRule(nu, mu, kappa Partition, x bool) Partition {
	// region local-rules
	switch {
	case x: // then nu = mu = kappa
		return nu.addCell(0)
	case mu.Equal(nu) && kappa.Equal(nu):
		return nu
	case kappa.Equal(nu):
		return mu
	case mu.Equal(nu):
		return kappa
	case !mu.Equal(kappa):
		return union(mu, kappa)
	default: // mu = kappa = nu plus one cell in row r
		return mu.addCell(addedRow(nu, mu) + 1)
	}
	// endregion
}

// InverseLocalRule returns the upper left corner nu and whether the square
// holds an X, from the other three corners.
func InverseLocalRule(mu, kappa, lambda Partition) (Partition, bool) {
	switch {
	case !mu.Equal(kappa):
		if lambda.Equal(mu) {
			return kappa, false
		}
		if lambda.Equal(kappa) {
			return mu, false
		}
		return meet(mu, kappa), false
	case lambda.Equal(mu):
		return mu, false
	}
	r := addedRow(mu, lambda)
	if r == 0 {
		return mu, true
	}
	nu := append(Partition(nil), mu...)
	nu[r-1]--
	if nu[r-1] == 0 {
		nu = nu[:r-1]
	}
	return nu, false
}

// GrowthByInsertion returns the table g with g[i][j] the shape of the
// insertion tableau of the letters at most j among w_1, ..., w_i.
func GrowthByInsertion(w []int) [][]Partition {
	n := len(w)
	g := make([][]Partition, n+1)
	for i := range g {
		g[i] = make([]Partition, n+1)
		for j := range g[i] {
			var sub []int
			for _, v := range w[:i] {
				if v <= j {
					sub = append(sub, v)
				}
			}
			p, _ := RS(sub)
			g[i][j] = p.Shape()
		}
	}
	return g
}

// GrowthByRules fills the same table from the empty partitions on the top
// and left edges with LocalRule. The square in row i and column j holds an
// X if w_i = j.
func GrowthByRules(w []int) [][]Partition {
	n := len(w)
	g := make([][]Partition, n+1)
	for i := range g {
		g[i] = make([]Partition, n+1)
		for j := range g[i] {
			if i == 0 || j == 0 {
				g[i][j] = Partition{}
				continue
			}
			g[i][j] = LocalRule(g[i-1][j-1], g[i-1][j], g[i][j-1], w[i-1] == j)
		}
	}
	return g
}

// WordFromGrowth reads a permutation back from the partitions on the bottom
// and right edges of a growth diagram, with InverseLocalRule.
func WordFromGrowth(bottom, right []Partition) ([]int, error) {
	n := len(bottom) - 1
	if len(right) != n+1 || !bottom[n].Equal(right[n]) {
		return nil, errors.New("rsk: the edges do not fit")
	}
	g := make([][]Partition, n+1)
	for i := range g {
		g[i] = make([]Partition, n+1)
	}
	for j := 0; j <= n; j++ {
		g[n][j] = bottom[j]
	}
	for i := 0; i <= n; i++ {
		g[i][n] = right[i]
	}
	// Row i is done from right to left, after row i+1. So the corners
	// (i-1, j) and (i, j-1) of the square (i, j) are known when we reach it.
	w := make([]int, n)
	for i := n; i >= 1; i-- {
		for j := n; j >= 1; j-- {
			nu, x := InverseLocalRule(g[i-1][j], g[i][j-1], g[i][j])
			g[i-1][j-1] = nu
			if x {
				if w[i-1] != 0 {
					return nil, errors.New("rsk: two X in one row")
				}
				w[i-1] = j
			}
		}
	}
	for i := 0; i <= n; i++ {
		if len(g[i][0]) != 0 || len(g[0][i]) != 0 {
			return nil, errors.New("rsk: the top and left edges are not empty")
		}
	}
	return w, nil
}

// ChainTableau turns a chain of partitions, each with one cell more than the
// one before, into the standard tableau with the entry k in the k-th new cell.
func ChainTableau(chain []Partition) Tableau {
	t := Tableau{}
	for k := 1; k < len(chain); k++ {
		r := addedRow(chain[k-1], chain[k])
		if r == len(t) {
			t = append(t, nil)
		}
		t[r] = append(t[r], k)
	}
	return t
}
