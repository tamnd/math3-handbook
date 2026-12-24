package handles

import (
	"math/big"
	"math/rand"
	"testing"
)

func e8() *Matrix {
	m := Zero(8, 8)
	for i := range m.A {
		m.A[i][i].SetInt64(2)
	}
	// vertex 0 is the middle, the arms are 1 / 2, 3 / 4, 5, 6, 7
	for _, e := range [][2]int{{0, 1}, {0, 2}, {2, 3}, {0, 4}, {4, 5}, {5, 6}, {6, 7}} {
		m.A[e[0]][e[1]].SetInt64(1)
		m.A[e[1]][e[0]].SetInt64(1)
	}
	return m
}

func same(g, h []Group) bool {
	for i := range g {
		if g[i].Free != h[i].Free || len(g[i].Torsion) != len(h[i].Torsion) {
			return false
		}
		for k, a := range g[i].Torsion {
			if a.Cmp(h[i].Torsion[k]) != 0 {
				return false
			}
		}
	}
	return true
}

func want(t *testing.T, name string, g []Group, free []int, torsion [][]int64) {
	t.Helper()
	w := make([]Group, len(free))
	for i := range w {
		w[i].Free = free[i]
		for _, a := range torsion[i] {
			w[i].Torsion = append(w[i].Torsion, big.NewInt(a))
		}
	}
	if len(g) != len(w) || !same(g, w) {
		t.Errorf("%s: got %v, want %v", name, g, w)
	}
}

// checkCycles tests that the cycles are cycles, and that a multiple of each
// torsion cycle by its order is a boundary.
func checkCycles(t *testing.T, d []*Matrix, g []Group) {
	t.Helper()
	for k := range d {
		if !d[k].Times(g[k].Cycles).IsZero() {
			t.Fatalf("index %d: not a cycle", k)
		}
		for i, a := range g[k].Torsion {
			c := Zero(d[k].Cols, 1)
			for r := range c.A {
				c.A[r][0].Mul(a, g[k].Cycles.A[r][i])
			}
			b := before(c, 0, d[k+1])
			if x, y := Smith(b), Smith(d[k+1]); x.Rank != y.Rank || !sameDiagonal(x, y) {
				t.Fatalf("index %d: %v times a torsion cycle is not a boundary", k, a)
			}
		}
	}
}

func sameDiagonal(x, y *Form) bool {
	for i := 0; i < x.Rank; i++ {
		if x.S.A[i][i].Cmp(y.S.A[i][i]) != 0 {
			return false
		}
	}
	return true
}

func TestExamples(t *testing.T) {
	none := [][]int64{nil, nil, nil, nil, nil}
	lens := []*Matrix{Zero(0, 1), New([]int64{0}), New([]int64{5}), New([]int64{0})}
	want(t, "L(5,2)", Homology(lens), []int{1, 0, 0, 1}, [][]int64{nil, {5}, nil, nil})
	plane := []*Matrix{Zero(0, 1), New([]int64{0}), New([]int64{2})}
	want(t, "projective plane", Homology(plane), []int{1, 0, 0}, [][]int64{nil, {2}, nil})
	klein := []*Matrix{Zero(0, 1), New([]int64{0, 0}), New([]int64{2}, []int64{2})}
	want(t, "Klein bottle", Homology(klein), []int{1, 1, 0}, [][]int64{nil, {2}, nil})
	torus := []*Matrix{Zero(0, 1), Zero(1, 2), Zero(2, 1)}
	want(t, "torus", Homology(torus), []int{1, 2, 1}, none)
}

func TestE8(t *testing.T) {
	q := e8()
	if d := Determinant(q); d.Cmp(big.NewInt(1)) != 0 {
		t.Errorf("determinant %v", d)
	}
	f := Smith(q)
	for i := 0; i < 8; i++ {
		if f.Rank != 8 || f.S.A[i][i].Cmp(big.NewInt(1)) != 0 {
			t.Fatal("the cokernel is not 0")
		}
	}
	r, list := Reduce(q)
	units := 0
	for i := range r.A {
		for j := range r.A[i] {
			if r.A[i][j].CmpAbs(big.NewInt(1)) == 0 {
				units++
			} else if r.A[i][j].Sign() != 0 {
				t.Fatal("an entry that is not a unit")
			}
		}
	}
	t.Logf("E8: %d slides, %d units", len(list), units)
	if len(list) != 25 || units != 8 {
		t.Errorf("%d slides and %d units, the text says 25 and 8", len(list), units)
	}
}

// TestRecord prints the record of the example in Section 7.9.
func TestRecord(t *testing.T) {
	d := New([]int64{2, 3}, []int64{4, 8})
	r, list := Reduce(d)
	for _, s := range list {
		s.Do(d)
		t.Logf("upper %v: %d over %d, %v times: %v", s.Upper, s.From+1, s.Over+1, s.M, d.A)
	}
	if !r.Equal(d) {
		t.Error("the record does not give the result")
	}
}

func TestSmith(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for n := 0; n < 200; n++ {
		d := random(rng, rng.Intn(6), rng.Intn(6), 9)
		f := Smith(d)
		if !f.U.Times(d).Times(f.V).Equal(f.S) || !f.U.Times(f.P).Equal(Identity(d.Rows)) {
			t.Fatal("the transformation matrices are wrong")
		}
		if v := Determinant(f.V); v.CmpAbs(big.NewInt(1)) != 0 {
			t.Fatal("V is not invertible")
		}
		for i := range f.S.A {
			for j, x := range f.S.A[i] {
				if (i != j || i >= f.Rank) && x.Sign() != 0 || i == j && i < f.Rank && x.Sign() <= 0 {
					t.Fatal("not a normal form")
				}
			}
			if i > 0 && i < f.Rank && new(big.Int).Rem(f.S.A[i][i], f.S.A[i-1][i-1]).Sign() != 0 {
				t.Fatal("a factor does not divide the next one")
			}
		}
	}
}

func random(rng *rand.Rand, r, c int, size int64) *Matrix {
	m := Zero(r, c)
	for i := range m.A {
		for j := range m.A[i] {
			m.A[i][j].SetInt64(rng.Int63n(2*size+1) - size)
		}
	}
	return m
}

// TestSlides reduces the matrix in the middle of 200 complexes. After each
// slide it computes the homology of the whole complex again.
func TestSlides(t *testing.T) {
	rng := rand.New(rand.NewSource(9))
	steps := 0
	for n := 0; n < 200; n++ {
		d := complexOf(rng)
		h := Homology(d)
		checkCycles(t, d, h)
		r, list := Reduce(d[2])
		for _, s := range list {
			steps++
			if s.Upper {
				Apply(d, 2, s.From, s.Over, s.M)
			} else {
				Apply(d, 1, s.From, s.Over, s.M)
			}
			if !d[1].Times(d[2]).IsZero() || !d[2].Times(d[3]).IsZero() || !same(h, Homology(d)) {
				t.Fatal("a slide changed the homology")
			}
		}
		if !r.Equal(d[2]) {
			t.Fatal("the record does not give the result")
		}
		for i := range r.A {
			if k := nonzero(r.A[i]); k > 1 {
				t.Fatal("a row with two entries")
			}
		}
	}
	t.Logf("%d slides", steps)
	if steps != 860 {
		t.Errorf("%d slides, the text says 860", steps)
	}
}

func nonzero(row []*big.Int) int {
	k := 0
	for _, x := range row {
		if x.Sign() != 0 {
			k++
		}
	}
	return k
}

// complexOf makes a complex of four groups: a sum of short pieces Z -> Z, and
// then 20 random slides in each index.
func complexOf(rng *rand.Rand) []*Matrix {
	c := []int{1 + rng.Intn(3), 2 + rng.Intn(3), 2 + rng.Intn(3), 1 + rng.Intn(3)}
	d := []*Matrix{Zero(0, c[0]), Zero(c[0], c[1]), Zero(c[1], c[2]), Zero(c[2], c[3])}
	used := 0
	for k := 1; k < 4; k++ {
		next := 0
		for i, j := used, 0; i < c[k-1] && j < c[k] && rng.Intn(4) > 0; i, j = i+1, j+1 {
			d[k].A[i][j].SetInt64(1 + rng.Int63n(6))
			next = j + 1
		}
		used = next
	}
	for k := range d {
		for s := 0; s < 20 && c[k] > 1; s++ {
			i := rng.Intn(c[k])
			j := (i + 1 + rng.Intn(c[k]-1)) % c[k]
			Apply(d, k, i, j, big.NewInt(rng.Int63n(3)-1))
		}
	}
	return d
}

// TestLinks is the exercise with 100 random framed links of four components.
// The wanted numbers are the ones in the solution.
func TestLinks(t *testing.T) {
	table := []struct {
		size int64
		want Count
	}{{1, Count{100, 69, 25}}, {3, Count{100, 97, 4}}, {100, Count{100, 100, 0}}}
	for _, l := range table {
		if c := RandomLinks(rand.New(rand.NewSource(2026)), 100, 4, l.size); c != l.want {
			t.Errorf("entries up to %d: %+v, want %+v", l.size, c, l.want)
		}
	}
	for c := 1; c <= 4; c++ {
		n := AllLinks(c, 1)
		t.Logf("all matrices with %d rows, entries up to 1: %+v", c, n)
		if w := (Count{59049, 44868, 16700}); c == 4 && n != w {
			t.Errorf("got %+v, want %+v", n, w)
		}
	}
	// Smith and Determinant must agree on the order of the group.
	rng := rand.New(rand.NewSource(1))
	for n := 0; n < 100; n++ {
		q := random(rng, 4, 4, 3)
		f, order := Smith(q), big.NewInt(1)
		for i := range q.A {
			order.Mul(order, f.S.A[i][i])
		}
		if order.CmpAbs(Determinant(q)) != 0 {
			t.Fatal("the cokernel and the determinant disagree")
		}
	}
}

// TestSum is the list of slides for the sum of L(2, 1) and L(3, 1).
func TestSum(t *testing.T) {
	d := New([]int64{2, 0}, []int64{0, 3})
	for _, s := range []Slide{{true, 1, 0, big.NewInt(1)}, {false, 0, 1, big.NewInt(1)}, {true, 0, 1, big.NewInt(2)}, {false, 1, 0, big.NewInt(2)}} {
		s.Do(d)
		t.Logf("%v", d.A)
	}
	if !d.Equal(New([]int64{6, 0}, []int64{0, 1})) {
		t.Errorf("got %v", d.A)
	}
}
