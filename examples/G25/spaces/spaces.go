// Package spaces has the programs of G25 Chapter 3. It makes the projective space of a vector space over a field with a
// prime number of elements, tests the axioms of Veblen and Young, computes subspaces and central collineations, and
// searches for the spreads and the packings of the space with fifteen points.
package spaces

import "slices"

// Space is a finite set of points, numbered from 0, with lines. Two points lie on at most one common line.
type Space struct {
	Points  int
	Lines   [][]int // the points of each line, in increasing order
	Vectors [][]int // the coordinates of the points, if the space comes from a vector space
	join    [][]int // join[a][b] is the number of the line through a and b, or -1
}

// Make fills the table of joins.
func Make(points int, lines [][]int) Space {
	s := Space{Points: points, Lines: lines, join: make([][]int, points)}
	for a := range s.join {
		s.join[a] = slices.Repeat([]int{-1}, points)
	}
	for i, l := range lines {
		for _, a := range l {
			for _, b := range l {
				if a != b {
					s.join[a][b] = i
				}
			}
		}
	}
	return s
}

// Linear returns the space of the vector space of dimension n over the integers modulo a prime p. The vector of a point
// has 1 as its first coordinate that is not 0.
func Linear(n, p int) Space {
	size := 1
	for range n {
		size *= p
	}
	var pts [][]int
	number := map[int]int{}
	code := func(v []int) int {
		c := 0
		for _, x := range v {
			c = c*p + x
		}
		return c
	}
	for c := 1; c < size; c++ {
		v := make([]int, n)
		for i, r := n-1, c; i >= 0; i, r = i-1, r/p {
			v[i] = r % p
		}
		if v[slices.IndexFunc(v, func(x int) bool { return x != 0 })] == 1 {
			number[c] = len(pts)
			pts = append(pts, v)
		}
	}
	var lines [][]int
	for a := range pts {
		for b := a + 1; b < len(pts); b++ {
			l := []int{b}
			for t := range p {
				v := make([]int, n)
				for i := range v {
					v[i] = pts[a][i] + t*pts[b][i]
				}
				l = append(l, number[code(normal(v, p))])
			}
			slices.Sort(l)
			if l[0] == a && l[1] == b {
				lines = append(lines, l)
			}
		}
	}
	s := Make(len(pts), lines)
	s.Vectors = pts
	return s
}

// normal scales a vector so that its first coordinate that is not 0 is 1.
func normal(v []int, p int) []int {
	inv := 0
	w := make([]int, len(v))
	for i, x := range v {
		x = (x%p + p) % p
		if inv == 0 && x != 0 {
			for inv = 1; inv*x%p != 1; inv++ {
			}
		}
		w[i] = x * inv % p
	}
	return w
}

// Fifteen returns the space with fifteen points of this chapter. The point k stands for the number k + 1, and three
// numbers are a line if their binary sum without carries is 0.
func Fifteen() Space { return Linear(4, 2) }

// Line returns the points of the line through two different points, or nil.
func (s Space) Line(a, b int) []int {
	if s.join[a][b] < 0 {
		return nil
	}
	return s.Lines[s.join[a][b]]
}

// Meet returns the common point of the lines ab and cd, or -1 if there is none. For equal lines it returns a.
func (s Space) Meet(a, b, c, d int) int {
	k, l := s.join[a][b], s.join[c][d]
	if k == l {
		return a
	}
	for _, x := range s.Lines[k] {
		if slices.Contains(s.Lines[l], x) {
			return x
		}
	}
	return -1
}

// V1 says that any two points lie on a line.
func (s Space) V1() bool {
	for a := range s.Points {
		for b := range a {
			if s.join[a][b] < 0 {
				return false
			}
		}
	}
	return true
}

// V2 tests the axiom of Veblen and Young for all choices of four points.
func (s Space) V2() bool {
	for a := range s.Points {
		for b := range s.Points {
			for c := range s.Points {
				for e := range s.Points {
					if a == b || a == c || a == e || b == c || b == e || c == e {
						continue
					}
					if s.Meet(a, b, c, e) >= 0 && s.Meet(a, c, b, e) < 0 {
						return false
					}
				}
			}
		}
	}
	return true
}

// V3 says that each line has at least three points.
func (s Space) V3() bool {
	return !slices.ContainsFunc(s.Lines, func(l []int) bool { return len(l) < 3 })
}

// Span returns the smallest subspace that contains the given points. It adds one point after another and takes the union
// of the lines through the new point.
func (s Space) Span(pts ...int) []int {
	in := make([]bool, s.Points)
	var x []int
	for _, p := range pts {
		if in[p] {
			continue
		}
		old := x
		x = append([]int{}, old...)
		add := func(q int) {
			if !in[q] {
				in[q] = true
				x = append(x, q)
			}
		}
		add(p)
		for _, q := range old {
			for _, r := range s.Line(p, q) {
				add(r)
			}
		}
	}
	slices.Sort(x)
	return x
}

// Dim returns the dimension of a subspace, the number of elements of a basis minus 1.
func (s Space) Dim(x []int) int {
	var basis []int
	for _, p := range x {
		if !slices.Contains(s.Span(basis...), p) {
			basis = append(basis, p)
		}
	}
	return len(basis) - 1
}

// IsSubspace says whether a set of points contains the line of any two of its points.
func (s Space) IsSubspace(x []int) bool {
	for _, a := range x {
		for _, b := range x {
			if a != b {
				for _, c := range s.Line(a, b) {
					if !slices.Contains(x, c) {
						return false
					}
				}
			}
		}
	}
	return true
}

// Subspaces returns all subspaces of dimension d.
func (s Space) Subspaces(d int) [][]int {
	level := [][]int{nil}
	for range d + 1 {
		seen := map[string]bool{}
		var next [][]int
		for _, x := range level {
			for p := range s.Points {
				if slices.Contains(x, p) {
					continue
				}
				y := s.Span(append(slices.Clone(x), p)...)
				k := string(runes(y))
				if !seen[k] {
					seen[k] = true
					next = append(next, y)
				}
			}
		}
		level = next
	}
	return level
}

func runes(x []int) []rune {
	r := make([]rune, len(x))
	for i, v := range x {
		r[i] = rune(v + 1)
	}
	return r
}

// Central returns the collineation with the centre c that fixes the points of the hyperplane h and maps a to b, by the
// construction of thm:vebl-central. It returns false if the construction meets two different images for one point.
func (s Space) Central(h []int, c, a, b int) ([]int, bool) {
	f := slices.Repeat([]int{-1}, s.Points)
	for _, x := range h {
		f[x] = x
	}
	f[c] = c
	step := func(p, q, x int) int { // the image of x from the pair p, q
		for _, y := range s.Line(p, x) {
			if slices.Contains(h, y) {
				return s.Meet(c, x, q, y)
			}
		}
		return -1
	}
	m := s.Line(c, a)
	for x := range s.Points {
		if f[x] < 0 && !slices.Contains(m, x) {
			f[x] = step(a, b, x)
		}
	}
	for _, x := range m {
		if slices.Contains(h, x) || x == c {
			continue
		}
		for q := range s.Points {
			if slices.Contains(h, q) || slices.Contains(m, q) {
				continue
			}
			y := step(q, f[q], x)
			if f[x] >= 0 && f[x] != y {
				return nil, false
			}
			f[x] = y
		}
	}
	return f, true
}

// IsCollineation says whether a map is a bijection of the points that maps lines onto lines.
func (s Space) IsCollineation(f []int) bool {
	seen := make([]bool, s.Points)
	for _, y := range f {
		if y < 0 || seen[y] {
			return false
		}
		seen[y] = true
	}
	for _, l := range s.Lines {
		k := s.join[f[l[0]]][f[l[1]]]
		for _, x := range l {
			if !slices.Contains(s.Lines[k], f[x]) {
				return false
			}
		}
	}
	return true
}

// Spreads returns all sets of lines that contain each point once. Each spread is a list of numbers of lines.
func (s Space) Spreads() [][]int {
	var all [][]int
	used := make([]bool, s.Points)
	var part []int
	var search func()
	search = func() {
		p := slices.Index(used, false)
		if p < 0 {
			all = append(all, slices.Clone(part))
			return
		}
		for i, l := range s.Lines {
			if l[0] != p || slices.ContainsFunc(l, func(x int) bool { return used[x] }) {
				continue
			}
			for _, x := range l {
				used[x] = true
			}
			part = append(part, i)
			search()
			part = part[:len(part)-1]
			for _, x := range l {
				used[x] = false
			}
		}
	}
	search()
	return all
}

// Packings returns all sets of spreads that contain each line once. Each packing is a list of numbers in Spreads().
func (s Space) Packings(spreads [][]int) [][]int {
	var all [][]int
	used := make([]bool, len(s.Lines))
	var part []int
	var search func()
	search = func() {
		k := slices.Index(used, false)
		if k < 0 {
			all = append(all, slices.Clone(part))
			return
		}
		for i, sp := range spreads {
			if !slices.Contains(sp, k) || slices.ContainsFunc(sp, func(x int) bool { return used[x] }) {
				continue
			}
			for _, x := range sp {
				used[x] = true
			}
			part = append(part, i)
			search()
			part = part[:len(part)-1]
			for _, x := range sp {
				used[x] = false
			}
		}
	}
	search()
	return all
}
