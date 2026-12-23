package comparison

import "math"

// ShortGenerators chooses vectors of the lattice with the basis b, one after the other. Each is a shortest vector
// that is not in the subgroup of the earlier ones. A proper subgroup does not hold all basis vectors, so no chosen
// vector is longer than the longest basis vector. The rows of the inverse matrix then bound the coordinates.
func ShortGenerators(b [][]float64) [][]float64 {
	n, r := len(b), 0.0
	for _, v := range b {
		r = max(r, norm(v))
	}
	bound := make([]int, n)
	for i, row := range inverse(b) {
		bound[i] = int(r*norm(row) + 1e-9)
	}
	var all [][]int
	c := make([]int, n)
	var walk func(i int)
	walk = func(i int) {
		if i == n {
			if norm(point(b, c)) <= r+1e-9 {
				all = append(all, append([]int{}, c...))
			}
			return
		}
		for c[i] = -bound[i]; c[i] <= bound[i]; c[i]++ {
			walk(i + 1)
		}
	}
	walk(0)
	var out [][]float64
	var sub [][]int // an echelon basis of the subgroup
	for len(all) > 0 {
		var best []int
		size := math.Inf(1)
		rest := all[:0]
		for _, c := range all {
			if member(sub, c) {
				continue
			}
			rest = append(rest, c)
			if s := norm(point(b, c)); s < size-1e-12 {
				best, size = c, s
			}
		}
		if all = rest; best == nil {
			break
		}
		out = append(out, point(b, best))
		sub = insert(sub, append([]int{}, best...))
	}
	return out
}

// LeastAngle returns the least angle between two of the vectors, in degrees.
func LeastAngle(v [][]float64) float64 {
	least := 180.0
	for i := range v {
		for j := range i {
			s := 0.0
			for m := range v[i] {
				s += v[i][m] * v[j][m]
			}
			least = min(least, math.Acos(s/(norm(v[i])*norm(v[j])))*180/math.Pi)
		}
	}
	return least
}

func point(b [][]float64, c []int) []float64 {
	p := make([]float64, len(b[0]))
	for i, v := range b {
		for j := range p {
			p[j] += float64(c[i]) * v[j]
		}
	}
	return p
}

func norm(v []float64) float64 {
	s := 0.0
	for _, x := range v {
		s += x * x
	}
	return math.Sqrt(s)
}

func lead(v []int) int {
	for i, x := range v {
		if x != 0 {
			return i
		}
	}
	return len(v)
}

// member says whether c is an integer combination of the rows of an echelon basis.
func member(sub [][]int, c []int) bool {
	c = append([]int{}, c...)
	for _, row := range sub {
		if l := lead(row); c[l]%row[l] == 0 {
			q := c[l] / row[l]
			for i := range c {
				c[i] -= q * row[i]
			}
		} else {
			return false
		}
	}
	return lead(c) == len(c)
}

// insert adds the vector c to the subgroup, by Euclid's algorithm on the first entries that are not 0.
func insert(sub [][]int, c []int) [][]int {
	var out [][]int
	for i, row := range sub {
		if lead(c) < lead(row) {
			return append(append(out, c), sub[i:]...)
		}
		for l := lead(row); c[l] != 0; {
			q := row[l] / c[l]
			next := make([]int, len(c))
			for i := range c {
				next[i] = row[i] - q*c[i]
			}
			row, c = c, next
		}
		out = append(out, row)
	}
	if lead(c) < len(c) {
		out = append(out, c)
	}
	return out
}

// inverse returns the matrix whose row i gives the coordinate c_i of a vector for the basis b.
func inverse(b [][]float64) [][]float64 {
	n := len(b)
	m := make([][]float64, n)
	for i := range m {
		m[i] = make([]float64, 2*n)
		for j := range n {
			m[i][j] = b[j][i]
		}
		m[i][n+i] = 1
	}
	for c := range n {
		p := c
		for i := c; i < n; i++ {
			if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
				p = i
			}
		}
		m[c], m[p] = m[p], m[c]
		for i := range n {
			if q := m[i][c] / m[c][c]; i != c {
				for j := range m[i] {
					m[i][j] -= q * m[c][j]
				}
			}
		}
		for j, q := 0, m[c][c]; j < 2*n; j++ {
			m[c][j] /= q
		}
	}
	for i := range m {
		m[i] = m[i][n:]
	}
	return m
}
