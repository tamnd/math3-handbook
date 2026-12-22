package spsq

import (
	"maps"
	"math/rand/v2"
	"slices"
	"testing"
)

// opening is the complex of Section 8.1, with the basis in the order
// x2, y2, x1, y1, y1', x0, x0', y0.
func opening() Filtered {
	c := Filtered{P: 5, Layer: []int{2, 2, 1, 1, 1, 0, 0, 0}, Degree: []int{0, 1, 0, 1, 1, 0, 0, 1}, D: zero(8)}
	c.D[5][3], c.D[5][1] = 1, 1 // d x0 = y1 + y2
	c.D[6][4] = 1               // d x0' = y1'
	c.D[2][3] = 1               // d x1 = y1
	return c
}

func zero(m int) [][]int {
	d := make([][]int, m)
	for i := range d {
		d[i] = make([]int, m)
	}
	return d
}

func total(page map[Place]int) int {
	n := 0
	for _, d := range page {
		n += d
	}
	return n
}

func TestOpening(t *testing.T) {
	c := opening()
	for r, want := range []int{8, 6, 4, 2, 2} {
		if got := total(c.Page(r)); got != want {
			t.Errorf("page %d has dimension %d, want %d", r, got, want)
		}
	}
	want := []Pair{{2, 3}, {5, 1}, {6, 4}}
	if got := c.Pairs(); !slices.Equal(got, want) {
		t.Errorf("pairs %v, want %v", got, want)
	}
	page := map[Place]int{{0, 0}: 2, {0, 1}: 1, {1, 0}: 1, {2, -2}: 1, {2, -1}: 1}
	if got := c.Page(1); !maps.Equal(got, page) {
		t.Errorf("page 1 is %v", got)
	}
	page = map[Place]int{{0, 0}: 1, {0, 1}: 1, {2, -2}: 1, {2, -1}: 1}
	if got := c.Page(2); !maps.Equal(got, page) {
		t.Errorf("page 2 is %v", got)
	}
	page = map[Place]int{{0, 1}: 1, {2, -2}: 1}
	if got := c.Page(3); !maps.Equal(got, page) {
		t.Errorf("page 3 is %v", got)
	}
	// Question 1 of the check of Section 8.1: d x0 = y1.
	c.D[5][1] = 0
	for r, want := range []int{8, 6, 4, 4} {
		if got := total(c.Page(r)); got != want {
			t.Errorf("changed complex: page %d has dimension %d, want %d", r, got, want)
		}
	}
}

func TestBockstein(t *testing.T) {
	for _, l := range []int{2, 3} {
		n := 1
		for s := 1; s <= 4; s++ {
			n *= l
			for _, f := range []int{1, 5} {
				c := Bockstein(n*f, l)
				for r := 1; r < s; r++ {
					if !exact(c) {
						t.Fatalf("n=%d: couple %d is not exact", n*f, r)
					}
					if len(c.E[0]) != l*l || slices.Max(c.Differential(0)) != 0 {
						t.Errorf("n=%d: d_%d is not 0", n*f, r)
					}
					c = c.Derive()
				}
				if len(c.E[0]) != l*l || slices.Max(c.Differential(0)) == 0 {
					t.Errorf("n=%d: d_%d is 0", n*f, s)
				}
				c = c.Derive()
				if len(c.E[0]) != 1 || !exact(c) {
					t.Errorf("n=%d: page %d is not 0", n*f, s+1)
				}
			}
		}
	}
	// Example 8.3: k(e) = 2 and d_2(e) = f.
	c := Bockstein(4, 2)
	if c.K[0][1] != 2 || c.J[0][1] != 2 || c.Derive().Differential(0)[1] == 0 {
		t.Error("the example with Z/4")
	}
}

// exact tests an ungraded couple.
func exact(c Couple) bool {
	image := func(f []int) []int { s := slices.Clone(f); slices.Sort(s); return slices.Compact(s) }
	kernel := func(f []int) (z []int) {
		for x, y := range f {
			if y == 0 {
				z = append(z, x)
			}
		}
		return z
	}
	i, j, k := c.I[0], c.J[0], c.K[0]
	return slices.Equal(image(i), kernel(j)) && slices.Equal(image(j), kernel(k)) && slices.Equal(image(k), kernel(i))
}

// random returns a filtered complex with m basis elements in the layers
// 0, ..., t-1 and the degrees 0, 1, 2. It starts from a matching and changes
// the basis at random. The matching is the second result.
func random(rng *rand.Rand, p, m, t int) (Filtered, []Pair) {
	layer := make([]int, m)
	for i := range layer {
		layer[i] = rng.IntN(t)
	}
	slices.Sort(layer)
	slices.Reverse(layer)
	c := Filtered{P: p, Layer: layer, Degree: make([]int, m), D: zero(m)}
	for i := range c.Degree {
		c.Degree[i] = rng.IntN(3)
	}
	var match []Pair
	used := make([]bool, m)
	for i := range m {
		for j := range m {
			if !used[i] && !used[j] && c.Degree[j] == c.Degree[i]+1 && layer[j] >= layer[i] && rng.IntN(3) > 0 {
				c.D[i][j] = 1
				used[i], used[j] = true, true
				match = append(match, Pair{i, j})
			}
		}
	}
	// Replace v_i by v_i + a*v_h, for layer h >= layer i in the same degree.
	for range 4 * m {
		i, h, a := rng.IntN(m), rng.IntN(m), rng.IntN(p)
		if i == h || c.Degree[i] != c.Degree[h] || layer[h] < layer[i] {
			continue
		}
		for j := range m { // the new row i
			c.D[i][j] = (c.D[i][j] + a*c.D[h][j]) % p
		}
		for r := range m { // v_i is the new v_i minus a*v_h
			c.D[r][h] = ((c.D[r][h]-a*c.D[r][i])%p + p) % p
		}
	}
	return c, match
}

// couple returns the exact couple of c, by a list of all elements.
func couple(c Filtered) Couple {
	m, top := len(c.D), slices.Max(c.Layer)+1
	size := 1
	for range m {
		size *= c.P
	}
	digits := func(x int) []int {
		v := make([]int, m)
		for i := range v {
			v[i] = x % c.P
			x /= c.P
		}
		return v
	}
	code := func(v []int) int {
		x := 0
		for i := m - 1; i >= 0; i-- {
			x = x*c.P + v[i]
		}
		return x
	}
	add := func(x, y int) int {
		v, w := digits(x), digits(y)
		for i := range v {
			v[i] = (v[i] + w[i]) % c.P
		}
		return code(v)
	}
	d := make([]int, size)
	inside := make([]int, size) // the largest p with x in F^p
	for x := range d {
		w := make([]int, m)
		inside[x] = top
		for i, a := range digits(x) {
			if a != 0 {
				inside[x] = min(inside[x], c.Layer[i])
				subtract(w, c.D[i], c.P-a, c.P)
			}
		}
		d[x] = code(w)
	}
	// The cohomology of F^p/F^q: the number of the class of each cocycle.
	cohomology := func(p, q int) (Group, []int, []int) {
		number := fill(size)
		var bound, rep []int
		for x := range size {
			if inside[x] >= q {
				for y := range size {
					if inside[y] >= p && !slices.Contains(bound, add(d[y], x)) {
						bound = append(bound, add(d[y], x))
					}
				}
			}
		}
		for x := range size {
			if inside[x] < p || inside[d[x]] < q || number[x] >= 0 {
				continue
			}
			for _, b := range bound {
				number[add(x, b)] = len(rep)
			}
			rep = append(rep, x)
		}
		g := make(Group, len(rep))
		for a := range g {
			g[a] = make([]int, len(rep))
			for b := range g[a] {
				g[a][b] = number[add(rep[a], rep[b])]
			}
		}
		return g, number, rep
	}
	var out Couple
	var numD, repD, numE, repE [][]int
	for p := range top + 1 {
		g, n, r := cohomology(p, top)
		out.D, numD, repD = append(out.D, g), append(numD, n), append(repD, r)
		g, n, r = cohomology(p, min(p+1, top))
		out.E, numE, repE = append(out.E, g), append(numE, n), append(repE, r)
	}
	for p := range top + 1 {
		var i, j, k []int
		for _, x := range repD[p] {
			if p == 0 {
				i = append(i, 0)
			} else {
				i = append(i, numD[p-1][x])
			}
			j = append(j, numE[p][x])
		}
		for _, x := range repE[p] {
			if p == top {
				k = append(k, 0)
			} else {
				k = append(k, numD[p+1][d[x]])
			}
		}
		out.I, out.J, out.K = append(out.I, i), append(out.J, j), append(out.K, k)
	}
	return out
}

func TestAgainstCouple(t *testing.T) {
	rng := rand.New(rand.NewPCG(8, 3))
	for trial := range 500 {
		p, m := 2, 3+rng.IntN(4)
		if trial%3 == 0 {
			p, m = 3, 2+rng.IntN(3)
		}
		c, match := random(rng, p, m, 2+rng.IntN(3))
		for i := range m { // d is a differential
			w := make([]int, m)
			for j, a := range c.D[i] {
				subtract(w, c.D[j], p-a, p)
			}
			if last(w) >= 0 {
				t.Fatal("dd is not 0")
			}
		}
		k := couple(c)
		top := len(k.D) - 1
		for r := 1; r <= top+1; r++ {
			page := c.Page(r)
			dim := make([]int, top+1)
			for x, n := range page {
				dim[x.P] += n
			}
			for s := range dim {
				order := 1
				for range dim[s] {
					order *= p
				}
				if len(k.E[s]) != order {
					t.Fatalf("trial %d: page %d, layer %d has order %d, want %d", trial, r, s, len(k.E[s]), order)
				}
			}
			k = k.Derive()
		}
		// The limit has the dimension of the cohomology.
		if got, want := total(c.Page(top+1)), m-2*len(match); got != want {
			t.Fatalf("trial %d: the limit has dimension %d, want %d", trial, got, want)
		}
	}
}
