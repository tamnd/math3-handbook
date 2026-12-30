// Package nerves has the programs of G27 Chapter 2. It computes the nerve of a finite cover of a product of lines
// and circles by open boxes with integer ends, the homology over Z of a finite simplicial complex by the Smith normal
// form, and the coordinates of the canonical map of a point into the nerve.
package nerves

import (
	"fmt"
	"sort"
)

// region boxes

// Axis is one coordinate of the space. Period 0 means the line R, and a period N > 0 means the circle R/NZ.
type Axis struct{ Period int }

// Space is a product of axes, for example two circles for a torus.
type Space []Axis

// Box is the open box (Lo[0], Hi[0]) x (Lo[1], Hi[1]) x ... with integer ends and Lo[i] < Hi[i]. On a circle axis
// the interval is read modulo the period, and Hi[i] - Lo[i] must be at most the period.
type Box struct{ Lo, Hi []int }

func mod(a, n int) int { return ((a % n) + n) % n }

// Check reports an error if a box does not fit the space.
func (s Space) Check(b Box) error {
	if len(b.Lo) != len(s) || len(b.Hi) != len(s) {
		return fmt.Errorf("box %v has the wrong number of coordinates", b)
	}
	for i, ax := range s {
		w := b.Hi[i] - b.Lo[i]
		if w <= 0 || (ax.Period > 0 && w > ax.Period) {
			return fmt.Errorf("box %v has a bad interval on axis %d", b, i)
		}
	}
	return nil
}

// meet is the intersection of some boxes. On a line axis it keeps the largest lower end and the least upper end. On
// a circle axis it keeps, for each k, whether the point k + 1/2 lies in all the intervals. Open intervals with
// integer ends meet exactly when they have a common point k + 1/2, so these data decide whether the meet is empty.
type meet struct {
	lo, hi []int
	circ   [][]bool
}

func (s Space) start(b Box) meet {
	m := meet{lo: append([]int(nil), b.Lo...), hi: append([]int(nil), b.Hi...), circ: make([][]bool, len(s))}
	for i, ax := range s {
		if ax.Period > 0 {
			m.circ[i] = make([]bool, ax.Period)
			for k := range m.circ[i] {
				m.circ[i][k] = mod(k-b.Lo[i], ax.Period) < b.Hi[i]-b.Lo[i]
			}
		}
	}
	return m
}

// with returns the meet of m and the box b, and whether it is nonempty.
func (s Space) with(m meet, b Box) (meet, bool) {
	r := meet{lo: make([]int, len(s)), hi: make([]int, len(s)), circ: make([][]bool, len(s))}
	for i, ax := range s {
		if ax.Period == 0 {
			r.lo[i], r.hi[i] = max(m.lo[i], b.Lo[i]), min(m.hi[i], b.Hi[i])
			if r.lo[i]+1 > r.hi[i] {
				return r, false
			}
			continue
		}
		r.circ[i] = make([]bool, ax.Period)
		hit := false
		for k := range r.circ[i] {
			r.circ[i][k] = m.circ[i][k] && mod(k-b.Lo[i], ax.Period) < b.Hi[i]-b.Lo[i]
			hit = hit || r.circ[i][k]
		}
		if !hit {
			return r, false
		}
	}
	return r, true
}

// Contains reports whether the point x lies in the open box b.
func (s Space) Contains(b Box, x []float64) bool {
	for i := range s {
		if s.height(i, b, x[i]) <= 0 {
			return false
		}
	}
	return true
}

// height is the distance from t to the complement of the interval of b on axis i, read modulo the period on a
// circle. It is positive exactly on the interval.
func (s Space) height(i int, b Box, t float64) float64 {
	lo, w := float64(b.Lo[i]), float64(b.Hi[i]-b.Lo[i])
	y := t - lo
	if p := float64(s[i].Period); p > 0 {
		for y < 0 {
			y += p
		}
		for y >= p {
			y -= p
		}
	}
	if y <= 0 || y >= w {
		return 0
	}
	return min(y, w-y)
}

// endregion

// region nerve

// Nerve returns the simplices of the nerve of the cover, each as an increasing list of indices of members. The list
// is ordered by dimension and then lexicographically.
func Nerve(s Space, cover []Box) ([][]int, error) {
	for _, b := range cover {
		if err := s.Check(b); err != nil {
			return nil, err
		}
	}
	var out [][]int
	var grow func(simplex []int, m meet)
	grow = func(simplex []int, m meet) {
		out = append(out, append([]int(nil), simplex...))
		for j := simplex[len(simplex)-1] + 1; j < len(cover); j++ {
			if r, ok := s.with(m, cover[j]); ok {
				grow(append(simplex, j), r)
			}
		}
	}
	for i, b := range cover {
		grow([]int{i}, s.start(b))
	}
	sortSimplices(out)
	return out, nil
}

func sortSimplices(out [][]int) {
	sort.Slice(out, func(a, b int) bool {
		if len(out[a]) != len(out[b]) {
			return len(out[a]) < len(out[b])
		}
		for k := range out[a] {
			if out[a][k] != out[b][k] {
				return out[a][k] < out[b][k]
			}
		}
		return false
	})
}

// Closure returns all nonempty subsets of the given simplices, ordered as in Nerve. The vertices of each input
// simplex must be distinct.
func Closure(top [][]int) [][]int {
	seen := map[string]bool{}
	var out [][]int
	for _, t := range top {
		v := append([]int(nil), t...)
		sort.Ints(v)
		for mask := 1; mask < 1<<len(v); mask++ {
			var f []int
			for k := range v {
				if mask&(1<<k) != 0 {
					f = append(f, v[k])
				}
			}
			if key := fmt.Sprint(f); !seen[key] {
				seen[key] = true
				out = append(out, f)
			}
		}
	}
	sortSimplices(out)
	return out
}

// FVector returns the numbers of simplices of dimension 0, 1, 2, and so on.
func FVector(simplices [][]int) []int {
	var f []int
	for _, x := range simplices {
		for len(f) < len(x) {
			f = append(f, 0)
		}
		f[len(x)-1]++
	}
	return f
}

// endregion

// region homology

// SmithDiagonal returns the nonzero diagonal entries d_1 | d_2 | ... of the Smith normal form of the integer matrix
// m, all positive. The matrix is changed.
func SmithDiagonal(m [][]int64) []int64 {
	rows := len(m)
	if rows == 0 {
		return nil
	}
	cols := len(m[0])
	abs := func(a int64) int64 {
		if a < 0 {
			return -a
		}
		return a
	}
	var d []int64
	for t := 0; t < rows && t < cols; t++ {
		// Move a nonzero entry of least absolute value to the place (t, t).
		pi, pj := -1, -1
		for i := t; i < rows; i++ {
			for j := t; j < cols; j++ {
				if m[i][j] != 0 && (pi < 0 || abs(m[i][j]) < abs(m[pi][pj])) {
					pi, pj = i, j
				}
			}
		}
		if pi < 0 {
			break
		}
		for {
			m[t], m[pi] = m[pi], m[t]
			for i := range m {
				m[i][t], m[i][pj] = m[i][pj], m[i][t]
			}
			// Clear the column and the row of the pivot by division with remainder.
			p := m[t][t]
			clean := true
			for i := t + 1; i < rows; i++ {
				if q := m[i][t] / p; q != 0 {
					for j := t; j < cols; j++ {
						m[i][j] -= q * m[t][j]
					}
				}
				clean = clean && m[i][t] == 0
			}
			for j := t + 1; j < cols; j++ {
				if q := m[t][j] / p; q != 0 {
					for i := t; i < rows; i++ {
						m[i][j] -= q * m[i][t]
					}
				}
				clean = clean && m[t][j] == 0
			}
			if clean {
				// The pivot must divide every later entry; if some entry fails, add its row to row t.
				bad := -1
				for i := t + 1; i < rows && bad < 0; i++ {
					for j := t + 1; j < cols; j++ {
						if m[i][j]%p != 0 {
							bad = i
							break
						}
					}
				}
				if bad < 0 {
					break
				}
				for j := t; j < cols; j++ {
					m[t][j] += m[bad][j]
				}
			}
			// A remainder is smaller than the pivot: take the least nonzero entry of row t and column t.
			pi, pj = t, t
			for i := t; i < rows; i++ {
				if m[i][t] != 0 && abs(m[i][t]) < abs(m[pi][pj]) {
					pi, pj = i, t
				}
			}
			for j := t; j < cols; j++ {
				if m[t][j] != 0 && abs(m[t][j]) < abs(m[pi][pj]) {
					pi, pj = t, j
				}
			}
		}
		d = append(d, abs(m[t][t]))
	}
	return d
}

// Group is a finitely generated abelian group Z^Rank + Z/Torsion[0] + Z/Torsion[1] + ..., with Torsion[k] > 1.
type Group struct {
	Rank    int
	Torsion []int64
}

func (g Group) String() string {
	s := fmt.Sprintf("Z^%d", g.Rank)
	for _, t := range g.Torsion {
		s += fmt.Sprintf(" + Z/%d", t)
	}
	return s
}

// Boundary returns the matrix of the boundary map from the k-simplices to the (k-1)-simplices of the complex, with
// the sign (-1)^i on the face that leaves out the i-th vertex. Rows are (k-1)-simplices and columns k-simplices, in
// the order of the list.
func Boundary(simplices [][]int, k int) [][]int64 {
	index := map[string]int{}
	var lower, upper [][]int
	for _, x := range simplices {
		switch len(x) {
		case k:
			index[fmt.Sprint(x)] = len(lower)
			lower = append(lower, x)
		case k + 1:
			upper = append(upper, x)
		}
	}
	m := make([][]int64, len(lower))
	for i := range m {
		m[i] = make([]int64, len(upper))
	}
	for c, x := range upper {
		for i := range x {
			face := append(append([]int(nil), x[:i]...), x[i+1:]...)
			r, ok := index[fmt.Sprint(face)]
			if !ok {
				panic(fmt.Sprintf("face %v of %v is missing", face, x))
			}
			if i%2 == 0 {
				m[r][c]++
			} else {
				m[r][c]--
			}
		}
	}
	return m
}

// Homology returns H_0, ..., H_d of the complex over Z, where d is the largest dimension of a simplex. The list must
// be closed under nonempty subsets.
func Homology(simplices [][]int) []Group {
	f := FVector(simplices)
	top := len(f) - 1
	// diag[k] holds the Smith diagonal of the boundary map from dimension k to dimension k-1.
	diag := make([][]int64, top+2)
	for k := 1; k <= top; k++ {
		diag[k] = SmithDiagonal(Boundary(simplices, k))
	}
	h := make([]Group, top+1)
	for k := 0; k <= top; k++ {
		h[k].Rank = f[k] - len(diag[k]) - len(diag[k+1])
		for _, t := range diag[k+1] {
			if t > 1 {
				h[k].Torsion = append(h[k].Torsion, t)
			}
		}
	}
	return h
}

// endregion

// region canonical map

// Canonical returns the coordinates of the canonical map at the point x, as a map from the index of a member to its
// coordinate. The partition of unity is phi_U = psi_U / (sum of all psi), where psi_U(x) is the product over the axes
// of the distance from x_i to the complement of the interval of U. So phi_U(x) > 0 exactly when x lies in U, and
// the support of phi_U is the closure of U. So this partition is not dominated by the cover in the sense of
// def:pcpt-canonical; it has phi_U > 0 exactly on U, which is all that the carrier and open-star properties need.
// The keys of the result are the members that contain x. The function returns nil if no member contains x.
func Canonical(s Space, cover []Box, x []float64) map[int]float64 {
	w := map[int]float64{}
	total := 0.0
	for j, b := range cover {
		p := 1.0
		for i := range s {
			p *= s.height(i, b, x[i])
		}
		if p > 0 {
			w[j] = p
			total += p
		}
	}
	if total == 0 {
		return nil
	}
	for j := range w {
		w[j] /= total
	}
	return w
}

// endregion

// region examples

// CircleArcs returns the cover of the circle R/nZ by the n arcs (k, k + width) for k = 0, ..., n - 1.
func CircleArcs(n, width int) (Space, []Box) {
	var c []Box
	for k := 0; k < n; k++ {
		c = append(c, Box{[]int{k}, []int{k + width}})
	}
	return Space{{Period: n}}, c
}

// TorusSquares returns the cover of the torus (R/nZ)^2 by the n^2 open squares (i, i + width) x (j, j + width).
func TorusSquares(n, width int) (Space, []Box) {
	var c []Box
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			c = append(c, Box{[]int{i, j}, []int{i + width, j + width}})
		}
	}
	return Space{{Period: n}, {Period: n}}, c
}

// endregion
