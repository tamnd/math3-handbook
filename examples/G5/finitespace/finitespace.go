// Package finitespace computes with finite T0 spaces (G5 Chapter 1). A finite
// T0 space is a partial order on its points: x <= y when x lies in the
// smallest open set U_y of y. Beat finds the beat points, Core removes them
// one at a time until none is left (alg:htpy-core), and FacePoset gives the
// finite space of the faces of a simplicial complex (alg:htpy-face-poset).
// Isomorphic tests whether two small posets are homeomorphic as spaces.
package finitespace

import "sort"

// Poset is a partial order on the points 0, ..., n-1, with Le[x][y] true
// when x <= y. Names gives a name to each point.
type Poset struct {
	Names []string
	Le    [][]bool
}

// FromCovers builds the poset on n points whose order is the reflexive and
// transitive closure of the relations c[0] < c[1] of the list covers.
func FromCovers(names []string, covers [][2]int) Poset {
	n := len(names)
	le := make([][]bool, n)
	for x := range le {
		le[x] = make([]bool, n)
		le[x][x] = true
	}
	for _, c := range covers {
		le[c[0]][c[1]] = true
	}
	for k := 0; k < n; k++ { // Warshall's closure
		for x := 0; x < n; x++ {
			for y := 0; y < n; y++ {
				if le[x][k] && le[k][y] {
					le[x][y] = true
				}
			}
		}
	}
	return Poset{Names: append([]string(nil), names...), Le: le}
}

// Len returns the number of points.
func (p Poset) Len() int { return len(p.Le) }

// Lt reports whether x < y.
func (p Poset) Lt(x, y int) bool { return x != y && p.Le[x][y] }

// Below returns the points y < x, the set U_x without x.
func (p Poset) Below(x int) []int {
	var s []int
	for y := range p.Le {
		if p.Lt(y, x) {
			s = append(s, y)
		}
	}
	return s
}

// Above returns the points y > x, the set F_x without x.
func (p Poset) Above(x int) []int {
	var s []int
	for y := range p.Le {
		if p.Lt(x, y) {
			s = append(s, y)
		}
	}
	return s
}

// greatest returns the greatest element of s, if s has one.
func (p Poset) greatest(s []int) (int, bool) {
	for _, m := range s {
		ok := true
		for _, y := range s {
			if !p.Le[y][m] {
				ok = false
				break
			}
		}
		if ok {
			return m, true
		}
	}
	return -1, false
}

// least returns the least element of s, if s has one.
func (p Poset) least(s []int) (int, bool) {
	for _, m := range s {
		ok := true
		for _, y := range s {
			if !p.Le[m][y] {
				ok = false
				break
			}
		}
		if ok {
			return m, true
		}
	}
	return -1, false
}

// Beat reports whether x is a beat point. If it is, it returns the point to
// which the retraction sends x: the greatest point below x for a down beat
// point, else the least point above x for an up beat point.
func (p Poset) Beat(x int) (int, bool) {
	if m, ok := p.greatest(p.Below(x)); ok {
		return m, true
	}
	return p.least(p.Above(x))
}

// Remove returns the subspace of the points other than x, with the induced
// order.
func (p Poset) Remove(x int) Poset {
	var keep []int
	for y := range p.Le {
		if y != x {
			keep = append(keep, y)
		}
	}
	return p.Sub(keep)
}

// Sub returns the subspace on the points of keep, in that order.
func (p Poset) Sub(keep []int) Poset {
	q := Poset{Names: make([]string, len(keep)), Le: make([][]bool, len(keep))}
	for i, x := range keep {
		q.Names[i] = p.Names[x]
		q.Le[i] = make([]bool, len(keep))
		for j, y := range keep {
			q.Le[i][j] = p.Le[x][y]
		}
	}
	return q
}

// Core removes beat points until none is left (alg:htpy-core). It removes
// the beat point of least index each time, or of greatest index when last
// is true, and returns the core with the names of the removed points in
// order.
func Core(p Poset, last bool) (Poset, []string) {
	var removed []string
	// region core
	for {
		x := -1
		for y := 0; y < p.Len(); y++ {
			if _, ok := p.Beat(y); ok {
				x = y
				if !last {
					break
				}
			}
		}
		if x < 0 {
			return p, removed // no beat point: p is minimal
		}
		removed = append(removed, p.Names[x])
		p = p.Remove(x) // a strong deformation retract of p
	}
	// endregion
}

// FacePoset returns the finite space of the faces of the simplicial complex
// with the given maximal simplices, each a list of vertices
// (alg:htpy-face-poset). The points are the nonempty faces, ordered by
// inclusion, so that the smallest open set of a face is the set of its
// faces. A face is named by its vertices, as "013", so the vertices must be
// 0 to 9; FacePoset panics on other vertices.
func FacePoset(maximal [][]int) Poset {
	for _, s := range maximal {
		for _, v := range s {
			if v < 0 || v > 9 {
				panic("finitespace: FacePoset needs vertices 0 to 9")
			}
		}
	}
	seen := map[string][]int{}
	// region faceposet
	for _, s := range maximal {
		k := len(s)
		for mask := 1; mask < 1<<k; mask++ { // the nonempty subsets of s
			var f []int
			for i := 0; i < k; i++ {
				if mask>>i&1 == 1 {
					f = append(f, s[i])
				}
			}
			sort.Ints(f)
			seen[name(f)] = f
		}
	}
	faces := make([][]int, 0, len(seen))
	for _, f := range seen {
		faces = append(faces, f)
	}
	sort.Slice(faces, func(i, j int) bool { // by dimension, then by name
		if len(faces[i]) != len(faces[j]) {
			return len(faces[i]) < len(faces[j])
		}
		return name(faces[i]) < name(faces[j])
	})
	// endregion
	n := len(faces)
	p := Poset{Names: make([]string, n), Le: make([][]bool, n)}
	for i, f := range faces {
		p.Names[i] = name(f)
		p.Le[i] = make([]bool, n)
		for j, g := range faces {
			p.Le[i][j] = subset(f, g)
		}
	}
	return p
}

// name writes a face as its digits; the vertices are 0 to 9 (see FacePoset).
func name(f []int) string {
	b := make([]byte, len(f))
	for i, v := range f {
		b[i] = byte('0' + v)
	}
	return string(b)
}

func subset(f, g []int) bool {
	for _, v := range f {
		found := false
		for _, w := range g {
			if v == w {
				found = true
				break
			}
		}
		if !found {
			return false
		}
	}
	return true
}

// Isomorphic reports whether there is a bijection between the points of p
// and q that keeps the order both ways, that is a homeomorphism of the two
// finite spaces. It searches by backtracking and suits small posets.
func Isomorphic(p, q Poset) bool {
	n := p.Len()
	if q.Len() != n {
		return false
	}
	deg := func(r Poset, x int) [2]int { return [2]int{len(r.Below(x)), len(r.Above(x))} }
	f := make([]int, n)
	used := make([]bool, n)
	var try func(x int) bool
	try = func(x int) bool {
		if x == n {
			return true
		}
		for y := 0; y < n; y++ {
			if used[y] || deg(p, x) != deg(q, y) {
				continue
			}
			ok := true
			for z := 0; z < x; z++ {
				if p.Le[z][x] != q.Le[f[z]][y] || p.Le[x][z] != q.Le[y][f[z]] {
					ok = false
					break
				}
			}
			if ok {
				f[x], used[y] = y, true
				if try(x + 1) {
					return true
				}
				used[y] = false
			}
		}
		return false
	}
	return try(0)
}

// Contractible reports whether the core of p has one point. By the theorem
// of Stong this holds exactly when the finite T0 space p is contractible.
func Contractible(p Poset) bool {
	c, _ := Core(p, false)
	return c.Len() == 1
}
