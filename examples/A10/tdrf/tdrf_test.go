package tdrf

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

// The row 3 -> 2 -> 1 of the chapter: the vertex i of the text is i-1 here.
var (
	row     = Quiver{N: 3, Arrows: [][2]int{{2, 1}, {1, 0}}}
	related = Quiver{N: 3, Arrows: row.Arrows, Zero: [][]int{{0, 1}}}
)

// interval returns the module [i, j].
func interval(i, j int) Rep {
	m := Rep{Dim: make([]int, 3)}
	for v := i; v <= j; v++ {
		m.Dim[v-1] = 1
	}
	for _, a := range row.Arrows {
		var cols []Vector
		if m.Dim[a[0]] == 1 {
			cols = []Vector{make(Vector, m.Dim[a[1]])}
			if m.Dim[a[1]] == 1 {
				cols[0][0] = 1
			}
		}
		m.Map = append(m.Map, cols)
	}
	return m
}

func sum(ms ...Rep) Rep {
	t := Rep{Dim: make([]int, 3), Map: make([][]Vector, 2)}
	for _, m := range ms {
		for v := range t.Dim {
			t.Dim[v] += m.Dim[v]
		}
	}
	for k, a := range row.Arrows {
		before := 0
		for _, m := range ms {
			for _, col := range m.Map[k] {
				y := make(Vector, t.Dim[a[1]])
				copy(y[before:], col)
				t.Map[k] = append(t.Map[k], y)
			}
			before += m.Dim[a[1]]
		}
	}
	return t
}

func at(list []int, i int) int {
	if i < len(list) {
		return list[i]
	}
	return 0
}

var pairs = [][2]int{{1, 1}, {2, 2}, {3, 3}, {1, 2}, {2, 3}, {1, 3}}

func bit(b bool) int {
	if b {
		return 1
	}
	return 0
}

func TestRow(t *testing.T) {
	for _, p := range []int64{2, 5} {
		homs, exts := 0, 0
		for _, x := range pairs {
			for _, y := range pairs {
				e := row.Ext(interval(x[0], x[1]), interval(y[0], y[1]), p)
				i, j, a, b := x[0], x[1], y[0], y[1]
				if at(e, 0) != bit(i <= a && a <= j && j <= b) {
					t.Errorf("Hom(%v, %v) = %d", x, y, at(e, 0))
				}
				if at(e, 1) != bit(a <= i-1 && i-1 <= b && b < j) {
					t.Errorf("Ext^1(%v, %v) = %d", x, y, at(e, 1))
				}
				if at(e, 2) != 0 {
					t.Errorf("Ext^2(%v, %v) = %d", x, y, at(e, 2))
				}
				homs += at(e, 0)
				exts += at(e, 1)
			}
		}
		if homs != 15 || exts != 5 {
			t.Errorf("p = %d: %d and %d pairs", p, homs, exts)
		}
	}
}

func TestRelation(t *testing.T) {
	for _, x := range pairs[:5] {
		for _, y := range pairs[:5] {
			e := related.Ext(interval(x[0], x[1]), interval(y[0], y[1]), 3)
			want := bit(x == [2]int{3, 3} && y == [2]int{1, 1})
			if at(e, 2) != want || len(e) > 3 {
				t.Errorf("Ext(%v, %v) = %v", x, y, e)
			}
		}
	}
}

func TestTilting(t *testing.T) {
	m := sum(interval(1, 1), interval(1, 3), interval(3, 3))
	if e := row.Ext(m, m, 7); at(e, 0) != 5 || at(e, 1) != 0 {
		t.Errorf("Ext(T, T) = %v", e)
	}
	// Sums of three different indecomposable modules without Ext^1.
	count := 0
	for s := 0; s < 64; s++ {
		var ms []Rep
		for k, x := range pairs {
			if s>>k&1 == 1 {
				ms = append(ms, interval(x[0], x[1]))
			}
		}
		if len(ms) != 3 {
			continue
		}
		m := sum(ms...)
		if at(row.Ext(m, m, 2), 1) == 0 {
			count++
		}
	}
	if count != 5 {
		t.Errorf("%d tilting modules, want 5", count)
	}
}

// The row of dimensions of H^n(Phi(X)) at a, b, c in the table of the text.
func TestImages(t *testing.T) {
	want := map[[2]int][2][3]int{
		{1, 1}: {{1, 0, 0}, {}}, {2, 3}: {{0, 1, 0}, {}},
		{1, 3}: {{1, 1, 0}, {}}, {3, 3}: {{0, 1, 1}, {}},
		{2, 2}: {{}, {0, 0, 1}}, {1, 2}: {{1, 0, 0}, {0, 0, 1}},
	}
	parts := []Rep{interval(1, 1), interval(1, 3), interval(3, 3)}
	for x, w := range want {
		for k, part := range parts {
			e := row.Ext(part, interval(x[0], x[1]), 2)
			if at(e, 0) != w[0][k] || at(e, 1) != w[1][k] {
				t.Errorf("%v at %d: %v", x, k, e)
			}
		}
	}
}

func check(t *testing.T, what string, h map[int]chcx.Group, err error, want map[int]chcx.Group) {
	t.Helper()
	if err != nil {
		t.Fatal(what, err)
	}
	for n := -5; n <= 5; n++ {
		g, w := h[n], want[n]
		if g.Rank != w.Rank || len(g.Torsion) != len(w.Torsion) {
			t.Fatalf("%s: H^%d = %v, want %v", what, n, g, w)
		}
		for i := range g.Torsion {
			if g.Torsion[i] != w.Torsion[i] {
				t.Errorf("%s: H^%d = %v, want %v", what, n, g, w)
			}
		}
	}
}

func TestIntegers(t *testing.T) {
	two := chcx.Group{Torsion: []int64{2}}
	six := chcx.Group{Torsion: []int64{6}}
	h, err := Tensor(Cyclic(4), Cyclic(6))
	check(t, "Z/4 tensor Z/6", h, err, map[int]chcx.Group{-1: two, 0: two})
	h, err = RHom(Cyclic(4), Cyclic(6))
	check(t, "RHom(Z/4, Z/6)", h, err, map[int]chcx.Group{0: two, 1: two})
	h, err = RHom(Cyclic(6), Free(1))
	check(t, "dual of Z/6", h, err, map[int]chcx.Group{1: six})
	h, err = chcx.Cohomology(Dual(Dual(Cyclic(6))))
	check(t, "second dual of Z/6", h, err, map[int]chcx.Group{0: six})
}

// The map theta of the text, from the tensor product of the dual of p with x
// to Hom(p, x), has the sign (-1)^(|x||p|) and is an isomorphism of complexes.
func TestEvaluation(t *testing.T) {
	p := chcx.Tensor(Cyclic(4), Cyclic(6)) // the degrees -2, -1, 0
	x := chcx.Complex{Low: -1, Dims: []int{2, 2, 1},
		Diff: []chcx.Matrix{{{2, 0}, {0, 0}}, {{0, 3}}}}
	if err := x.Check(); err != nil {
		t.Fatal(err)
	}
	source, target := chcx.Tensor(Dual(p), x), chcx.Hom(p, x)
	theta := func(n int) chcx.Matrix {
		m := chcx.Zero(target.Dim(n), source.Dim(n))
		column := 0
		for d := -p.High(); d <= -p.Low; d++ { // the degree of xi
			for xi := 0; xi < p.Dim(-d); xi++ {
				for b := 0; b < x.Dim(n-d); b++ {
					row := 0
					for i := p.Low; i < -d; i++ {
						row += p.Dim(i) * x.Dim(i+n)
					}
					s := int64(1)
					if (n-d)*d%2 != 0 {
						s = -1
					}
					m[row+b*p.Dim(-d)+xi][column] = s
					column++
				}
			}
		}
		if column != source.Dim(n) || source.Dim(n) != target.Dim(n) {
			t.Fatalf("degree %d: %d columns, %d, %d", n, column, source.Dim(n), target.Dim(n))
		}
		return m
	}
	for n := source.Low; n < source.High(); n++ {
		k := source.Dim(n)
		left := chcx.Mul(target.D(n), theta(n), k)
		right := chcx.Mul(theta(n+1), source.D(n), k)
		if !chcx.Equal(left, right) {
			t.Errorf("theta is not a morphism in degree %d", n)
		}
	}
}
