package cubes

import "fmt"

// Squares is a complex made of squares. Each square is a word in four oriented edges, and a capital letter is an edge
// that is run through from its end to its start.
type Squares []string

// Report is the result of Study.
type Report struct {
	Vertices, Edges, Squares int
	Hyperplanes              [][]int // for each hyperplane, its edges with directions that agree
	Crossings                [][2]int
	Curved                   bool // each link has no loop with fewer than four edges
	Embedded, TwoSided       bool
	NoDirect, NoInter        bool // no direct self-osculation, no pair that crosses and osculates
}

// Special tells if the complex is nonpositively curved and special.
func (r Report) Special() bool {
	return r.Curved && r.Embedded && r.TwoSided && r.NoDirect && r.NoInter
}

type classes []int

func newClasses(n int) classes {
	c := make(classes, n)
	for i := range c {
		c[i] = i
	}
	return c
}

func (c classes) find(i int) int {
	for c[i] != i {
		i = c[i]
	}
	return i
}

func (c classes) join(i, j int) { c[c.find(i)] = c.find(j) }

// Study computes the vertices, the hyperplanes and their pathologies. Each word of glue has two oriented edges whose
// starts are glued to one vertex, also if no square does this.
func Study(complex Squares, glue ...string) Report {
	words := make([][]Letter, len(complex))
	size := 0
	for i, s := range complex {
		if len(s) != 4 {
			panic(fmt.Sprint("no square: ", s))
		}
		words[i] = Parse(s)
		for _, x := range words[i] {
			size = max(size, int(x)|1+1)
		}
	}
	size = (size + 2) / 2 * 2
	used := make([]bool, size)
	corners := map[[2]int]int{} // the edges of the links: pairs of oriented edges with the same start
	vertex, parallel := newClasses(size), newClasses(size)
	for _, w := range words {
		for i, x := range w {
			y := w[(i+1)%4]
			used[x], used[x^1] = true, true
			s, t := int(x^1), int(y)
			corners[[2]int{min(s, t), max(s, t)}]++
			vertex.join(s, t)
			parallel.join(int(x), int(w[(i+2)%4]^1))
		}
	}
	for _, s := range glue {
		w := Parse(s)
		vertex.join(int(w[0]), int(w[1]))
	}
	r := Report{Squares: len(complex), Curved: true, Embedded: true, TwoSided: true, NoDirect: true, NoInter: true}
	joined := func(s, t int) bool { return corners[[2]int{min(s, t), max(s, t)}] > 0 }
	for c, n := range corners {
		if c[0] == c[1] || n > 1 {
			r.Curved = false
		}
		for u := range size {
			if u != c[0] && u != c[1] && c[0] != c[1] && joined(u, c[0]) && joined(u, c[1]) {
				r.Curved = false
			}
		}
	}
	wall := map[int]int{} // the number of the hyperplane of a class
	number := func(e int) int { return wall[parallel.find(e)] }
	for e := range size {
		if !used[e] {
			continue
		}
		if vertex.find(e) == e {
			r.Vertices++
		}
		if e%2 == 1 {
			continue
		}
		r.Edges++
		one, other := parallel.find(e), parallel.find(e^1)
		if one == other {
			r.TwoSided = false
		}
		k, seen := wall[one]
		if !seen {
			k = len(r.Hyperplanes)
			wall[one], wall[other] = k, k
			r.Hyperplanes = append(r.Hyperplanes, nil)
		}
		if first := r.Hyperplanes[k]; len(first) > 0 && parallel.find(first[0]) != one {
			r.Hyperplanes[k] = append(first, e^1)
		} else {
			r.Hyperplanes[k] = append(first, e)
		}
	}
	cross := map[[2]int]bool{}
	for _, w := range words {
		h, k := number(int(w[0])), number(int(w[1]))
		if h == k {
			r.Embedded = false
			continue
		}
		pair := [2]int{min(h, k), max(h, k)}
		if !cross[pair] {
			cross[pair] = true
			r.Crossings = append(r.Crossings, pair)
		}
	}
	for s := range size {
		for t := s + 1; t < size; t++ {
			if !used[s] || !used[t] || vertex.find(s) != vertex.find(t) {
				continue
			}
			if parallel.find(s) == parallel.find(t) && !joined(s, t) {
				r.NoDirect = false
			}
			h, k := number(s), number(t)
			if cross[[2]int{min(h, k), max(h, k)}] && !joined(s, t) {
				r.NoInter = false
			}
		}
	}
	return r
}

// The examples of the text.
var (
	Torus = Squares{"abAB"}
	Klein = Squares{"aabb"}
	// Moebius is a square with one pair of sides glued to a Moebius band.
	Moebius = Squares{"abac"}
	// Direct is a strip of three squares between the paths abc and def, with the cross edges w, x, y, z. The two ends of
	// abc are glued, so that w and z start at one vertex.
	Direct     = Squares{"axDW", "byEX", "czFY"}
	DirectGlue = "Ca"
	// Inter is a ring of three squares. The hyperplanes of p, q, r and of s, t, u cross in the middle square. The end of
	// p is glued to the start of u.
	Inter     = Squares{"aqBP", "srTQ", "tdUC"}
	InterGlue = "Pu"
	// PathSalvetti is the Salvetti complex of the path with four vertices.
	PathSalvetti = Squares{"abAB", "bcBC", "cdCD"}
	// Genus2 is the surface in the product of two graphs with two vertices and three edges. The edges a, b, c and d, e, f
	// are the copies of the edges 1, 3, 5 of the first graph over the two vertices of the second, and g, h, i and j, k, l
	// are the copies of the edges 2, 4, 6 of the second.
	Genus2 = Squares{"ajDG", "bjEG", "bkEH", "ckFH", "clFI", "alDI"}
)
