package dbcx

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

type at = [2]int

// nine is the double complex of the opening. The basis at (1, 1) is u, b, s,
// and the basis at (1, 2) is v, h.
func nine() chcx.Double {
	return chcx.Double{
		Dims: map[at]int{
			{0, 0}: 1, {1, 0}: 1, {2, 0}: 1,
			{0, 1}: 1, {1, 1}: 3, {2, 1}: 1,
			{0, 2}: 1, {1, 2}: 2, {2, 2}: 1,
		},
		I: map[at]chcx.Matrix{
			{0, 1}: {{1}, {0}, {0}},
			{1, 0}: {{1}},
			{0, 2}: {{1}, {0}},
			{1, 1}: {{0, 0, 1}},
			{1, 2}: {{0, 1}},
		},
		II: map[at]chcx.Matrix{
			{1, 0}: {{1}, {0}, {0}},
			{1, 1}: {{0, 1, 0}, {0, 0, 1}},
			{2, 1}: {{1}},
		},
	}
}

func TestNine(t *testing.T) {
	c := nine()
	f, g := First(c, 3), Second(c, 3)
	if err := f.C.Check(); err != nil {
		t.Fatal(err)
	}
	for i, want := range []int{1, 2, 5, 3, 1} {
		if f.C.Dim(i) != want {
			t.Errorf("dim Tot^%d = %d, want %d", i, f.C.Dim(i), want)
		}
	}
	// the nonzero places (p, q) of each page
	pages := []struct {
		name string
		f    Filtered
		r    int
		want map[at]int
	}{
		{"I", f, 1, map[at]int{{0, 0}: 1, {0, 1}: 1, {0, 2}: 1, {2, 0}: 1}},
		{"I", f, 2, map[at]int{{0, 0}: 1, {0, 1}: 1, {0, 2}: 1, {2, 0}: 1}},
		{"I", f, 3, map[at]int{{0, 0}: 1, {0, 2}: 1}},
		{"II", g, 1, map[at]int{{0, 0}: 1, {1, 1}: 1}},
		{"II", g, 2, map[at]int{{0, 0}: 1, {1, 1}: 1}},
		{"II", g, 3, map[at]int{{0, 0}: 1, {1, 1}: 1}},
	}
	for _, x := range pages {
		for p := 0; p <= 2; p++ {
			for q := 0; q <= 2; q++ {
				if got := x.f.Page(x.r, p, p+q); got != x.want[at{p, q}] {
					t.Errorf("%s E_%d at (%d, %d) = %d, want %d", x.name, x.r, p, q, got, x.want[at{p, q}])
				}
			}
		}
	}
	for n, want := range []int{1, 0, 1, 0, 0} {
		if f.Cohomology(n) != want || f.Limit(n) != want || g.Limit(n) != want {
			t.Errorf("degree %d: %d, %d, %d, want %d", n, f.Cohomology(n), f.Limit(n), g.Limit(n), want)
		}
	}
}

func TestStaircase(t *testing.T) {
	c := nine()
	s := Staircase(c, 3, 0, 1, []int64{1}) // x
	if s.R != 2 || s.Cocycle || s.End[0] != 1 || s.X[1][0] != 1 {
		t.Errorf("staircase of x: %+v", s)
	}
	s = Staircase(c, 3, 0, 2, []int64{1}) // a
	if !s.Cocycle || s.X[1][0] != 0 || s.X[1][1] != 1 || s.X[1][2] != 0 {
		t.Errorf("staircase of a: %+v", s)
	}
}

// add puts one basis element at each of the places, and joins neighbors in
// the list by d_I or d_II with the coefficient 1.
func add(c chcx.Double, places []at) {
	n := make([]int, len(places))
	for i, x := range places {
		n[i] = c.Dims[x]
		c.Dims[x]++
	}
	for i := range places {
		for j := range places {
			a, b := places[i], places[j]
			switch {
			case b[0] == a[0]+1 && b[1] == a[1]:
				c.I[a][n[j]][n[i]] = 1
			case b[1] == a[1]+1 && b[0] == a[0]:
				c.II[a][n[j]][n[i]] = 1
			}
		}
	}
}

const size, room = 4, 12

// random returns a sum of squares, staircases and single places in the grid
// 0 <= p, q < 4, in a random basis over the field with 3 elements.
func random(r *rand.Rand) chcx.Double {
	c := chcx.Double{Dims: map[at]int{}, I: map[at]chcx.Matrix{}, II: map[at]chcx.Matrix{}}
	for p := 0; p < size; p++ {
		for q := 0; q < size; q++ {
			c.I[at{p, q}] = chcx.Zero(room, room)
			c.II[at{p, q}] = chcx.Zero(room, room)
		}
	}
	for k := 0; k < 9; k++ {
		p, q := r.Intn(size), r.Intn(size)
		if r.Intn(3) == 0 && p+1 < size && q+1 < size {
			add(c, []at{{p, q}, {p + 1, q}, {p, q + 1}, {p + 1, q + 1}})
			continue
		}
		places := []at{{p, q}}
		right := r.Intn(2) == 0
		for n := r.Intn(6); n > 0; n-- { // right, down, right, down, ...
			if right {
				p++
			} else {
				q--
			}
			if p >= size || q < 0 {
				break
			}
			places = append(places, at{p, q})
			right = !right
		}
		add(c, places)
	}
	for x, d := range c.Dims { // cut the matrices to their sizes
		c.I[x] = cut(c.I[x], c.Dims[at{x[0] + 1, x[1]}], d)
		c.II[x] = cut(c.II[x], c.Dims[at{x[0], x[1] + 1}], d)
	}
	for x := range c.I {
		if c.Dims[x] == 0 {
			delete(c.I, x)
			delete(c.II, x)
		}
	}
	for p := 0; p < size; p++ {
		for q := 0; q < size; q++ {
			x := at{p, q}
			for d := c.Dims[x]; d > 1; d-- {
				for k := 0; k < c.Dims[x]; k++ {
					i, j := k, (k+1+r.Intn(c.Dims[x]-1))%c.Dims[x]
					t := int64(1 + r.Intn(2))
					rows(c.I[at{p - 1, q}], i, j, t)
					rows(c.II[at{p, q - 1}], i, j, t)
					cols(c.I[x], i, j, t)
					cols(c.II[x], i, j, t)
				}
			}
		}
	}
	return c
}

func cut(m chcx.Matrix, rows, cols int) chcx.Matrix {
	m = m[:rows]
	for i := range m {
		m[i] = m[i][:cols]
	}
	return m
}

// rows adds t times the row i to the row j; cols takes t times the column j
// from the column i. Together they change the basis at one place.
func rows(m chcx.Matrix, i, j int, t int64) {
	if len(m) == 0 {
		return
	}
	for k := range m[j] {
		m[j][k] = mod(m[j][k]+t*m[i][k], 3)
	}
}

func cols(m chcx.Matrix, i, j int, t int64) {
	for k := range m {
		m[k][i] = mod(m[k][i]-t*m[k][j], 3)
	}
}

func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(9))
	count := map[int]int{}
	for k := 0; k < 100; k++ {
		c := random(r)
		f, g := First(c, 3), Second(c, 3)
		for n := f.C.Low; n < f.C.High(); n++ {
			prod := chcx.Mul(f.C.D(n+1), f.C.D(n), f.C.Dim(n))
			for _, row := range prod {
				for _, v := range row {
					if v%3 != 0 {
						t.Fatal("D D is not 0")
					}
				}
			}
		}
		for n := f.C.Low; n <= f.C.High(); n++ {
			h := f.Cohomology(n)
			if f.Limit(n) != h || g.Limit(n) != h {
				t.Fatalf("complex %d, degree %d: limits %d and %d, cohomology %d", k, n, f.Limit(n), g.Limit(n), h)
			}
		}
		for s := 1; s <= 3; s++ {
			if total(f, s) != total(f, s+1) || total(g, s) != total(g, s+1) {
				count[s]++
			}
		}
	}
	t.Logf("complexes with d_r not 0 in one of the sequences: %v", count)
	if count[2] < 10 || count[3] == 0 {
		t.Errorf("the random complexes are too simple: %v", count)
	}
}

func total(f Filtered, r int) int {
	lo, hi := f.layers()
	sum := 0
	for n := f.C.Low; n <= f.C.High(); n++ {
		for p := lo; p <= hi; p++ {
			sum += f.Page(r, p, n)
		}
	}
	return sum
}
