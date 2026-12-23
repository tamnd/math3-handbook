package cubes

import "slices"

// Partial is a finite complex with a local isometry to a Salvetti complex, as a set of arrows between vertices.
// Step[x][p] is the end of the arrow with the letter x that starts in p, or -1.
type Partial struct {
	G    Graph
	Step [][]int
}

func (p *Partial) join(from int, x Letter, to int) {
	p.Step[x][from], p.Step[x^1][to] = to, from
}

func (p *Partial) addVertex() int {
	for x := range p.Step {
		p.Step[x] = append(p.Step[x], -1)
	}
	return len(p.Step[0]) - 1
}

// region attach

// Attach adds an arrow with the letter x at the vertex q, and all squares that it needs.
func (p *Partial) Attach(q int, x Letter) {
	copyOf := map[int]int{q: p.addVertex()}
	for todo := []int{q}; len(todo) > 0; todo = todo[1:] {
		y := todo[0]
		p.join(y, x, copyOf[y])
		for u := range p.Step {
			z := p.Step[u][y]
			if z < 0 || !p.G.Joined(Letter(u), x) {
				continue
			}
			if _, seen := copyOf[z]; !seen {
				copyOf[z] = p.addVertex()
				todo = append(todo, z)
			}
			p.join(copyOf[y], Letter(u), copyOf[z])
		}
	}
}

// endregion attach

// Read follows the word w from the vertex q, and attaches the arrows that are missing.
func (p *Partial) Read(q int, w []Letter) int {
	for _, x := range w {
		if p.Step[x][q] < 0 {
			p.Attach(q, x)
		}
		q = p.Step[x][q]
	}
	return q
}

// region close

// Close adds an arrow from the end of each longest path of arrows with one letter to its start.
func (p *Partial) Close() {
	for v := range p.G {
		x := Letter(2 * v)
		for start := range p.Step[x] {
			if p.Step[x^1][start] >= 0 {
				continue
			}
			end := start
			for p.Step[x][end] >= 0 {
				end = p.Step[x][end]
			}
			p.join(end, x, start)
		}
	}
}

// endregion close

// NewPartial makes a complex with n vertices and no arrows.
func NewPartial(g Graph, n int) *Partial {
	p := &Partial{G: g, Step: make([][]int, 2*len(g))}
	for range n {
		p.addVertex()
	}
	return p
}

// Size is the number of vertices.
func (p *Partial) Size() int { return len(p.Step[0]) }

// Copy returns a copy of p.
func (p *Partial) Copy() *Partial {
	c := &Partial{G: p.G}
	for _, s := range p.Step {
		c.Step = append(c.Step, slices.Clone(s))
	}
	return c
}

// Local tells if two arrows at one vertex with joined letters always bound a square.
func (p *Partial) Local() bool {
	for x := range p.Step {
		for y := range p.Step {
			if !p.G.Joined(Letter(x), Letter(y)) {
				continue
			}
			for q := range p.Step[x] {
				s, t := p.Step[x][q], p.Step[y][q]
				if s >= 0 && t >= 0 && (p.Step[y][s] < 0 || p.Step[y][s] != p.Step[x][t]) {
					return false
				}
			}
		}
	}
	return true
}

// Whole tells if each arrow is there, so that each letter gives a permutation.
func (p *Partial) Whole() bool {
	for x := range p.Step {
		for q, to := range p.Step[x] {
			if to < 0 || p.Step[x^1][to] != q {
				return false
			}
		}
	}
	return true
}

// LeastIndex returns the least index of a subgroup of the free group on a, b that contains the words of gens and does
// not contain w. It tries all pairs of permutations of at most most points.
func LeastIndex(gens []string, w string, most int) int {
	run := func(a [2][2][]int, s string) int {
		q := 0
		for _, x := range Parse(s) {
			q = a[x/2][x%2][q]
		}
		return q
	}
	for n := 2; n <= most; n++ {
		var all [][2][]int
		permutations(n, func(s []int) {
			inverse := make([]int, n)
			for i, j := range s {
				inverse[j] = i
			}
			all = append(all, [2][]int{slices.Clone(s), inverse})
		})
		for _, a := range all {
			for _, b := range all {
				action := [2][2][]int{a, b}
				fixed := true
				for _, g := range gens {
					fixed = fixed && run(action, g) == 0
				}
				if fixed && run(action, w) != 0 {
					return n
				}
			}
		}
	}
	return 0
}

func permutations(n int, use func([]int)) {
	s := make([]int, n)
	for i := range s {
		s[i] = i
	}
	var go_ func(k int)
	go_ = func(k int) {
		if k == n {
			use(s)
			return
		}
		for i := k; i < n; i++ {
			s[k], s[i] = s[i], s[k]
			go_(k + 1)
			s[k], s[i] = s[i], s[k]
		}
	}
	go_(0)
}
