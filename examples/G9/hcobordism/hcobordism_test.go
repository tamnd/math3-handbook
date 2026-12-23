package hcobordism

import (
	"fmt"
	"math/big"
	"math/rand"
	"testing"
)

// list writes the slides of a reduction, with the handles numbered from 1.
func list(r Reduction) string {
	out := ""
	for _, s := range r.Slides {
		out += fmt.Sprintf("%d>%d:%v ", s.H+1, s.Over+1, s.M)
	}
	if r.Flip {
		out += "flip"
	}
	return out
}

func TestExamples(t *testing.T) {
	one, two := Identity(1), Identity(2)
	for _, x := range []struct {
		d, want Matrix
		list    string
	}{
		{New([]int64{2, 1}, []int64{1, 1}), two, "1>2:-1 2>1:-1 "},
		{New([]int64{1, 5}, []int64{0, 1}), two, "2>1:-5 "},
		{New([]int64{5, 2}, []int64{7, 3}), two, "1>2:-2 2>1:-2 1>2:-1 "},
		{New([]int64{0, 1}, []int64{-1, 0}), two, "1>2:1 2>1:-1 1>2:1 "},
		{New([]int64{0, 1}, []int64{1, 0}), two, "1>2:1 2>1:-1 1>2:1 flip"},
		{New([]int64{7, 5, 3}, []int64{4, 3, 2}, []int64{5, 3, 2}), Identity(3),
			"1>3:-2 2>3:-1 2>1:-2 3>1:-3 3>2:-2 1>3:-1 2>3:1 "},
		{New([]int64{-1}), one, "flip"},
		{New([]int64{2}), New([]int64{2}), ""},
		{New([]int64{2, 0}, []int64{1, 1}), New([]int64{2, 0}, []int64{0, 1}), "1>2:-1 "},
	} {
		r, ok := Reduce(x.d)
		if !ok || !r.D.Equal(x.want) || list(r) != x.list || !Check(x.d, r) {
			t.Errorf("%v: %v, %q", x.d, r.D, list(r))
		}
	}
	if _, ok := Reduce(New([]int64{1, 2}, []int64{2, 4})); ok {
		t.Error("a matrix with determinant 0 was reduced")
	}
}

// TestRandom reduces 500 random matrices of determinant 1. The table is in
// the section on computing.
func TestRandom(t *testing.T) {
	type row struct{ size, count, slides, most, before, after int }
	want := []row{
		{2, 72, 250, 9, 3, 3},
		{3, 72, 660, 14, 2, 2},
		{4, 72, 1167, 22, 2, 4},
		{5, 71, 1716, 36, 2, 5},
		{6, 71, 2525, 56, 2, 5},
		{7, 71, 3637, 71, 2, 9},
		{8, 71, 4762, 88, 2, 10},
	}
	rng := rand.New(rand.NewSource(2026))
	got := make([]row, 7)
	for i := 0; i < 500; i++ {
		c := 2 + i%7
		d := Random(rng, c, 6*c)
		r, ok := Reduce(d)
		if !ok || r.Flip || !r.D.Equal(Identity(c)) || !Check(d, r) {
			t.Fatalf("matrix %d: %v", i, d)
		}
		g := &got[i%7]
		g.size = c
		g.count++
		g.slides += len(r.Slides)
		g.most = max(g.most, len(r.Slides))
		g.before = max(g.before, len(d.Largest().String()))
		g.after = max(g.after, len(r.Largest.String()))
	}
	for i, g := range got {
		if g != want[i] {
			t.Errorf("%+v, mean %.1f", g, float64(g.slides)/float64(g.count))
		}
	}
}

// TestOther uses matrices with determinant -1 and 2.
func TestOther(t *testing.T) {
	rng := rand.New(rand.NewSource(9))
	for i := 0; i < 100; i++ {
		c := 2 + i%7
		d := Random(rng, c, 6*c)
		d.flip()
		if r, ok := Reduce(d); !ok || !r.Flip || !r.D.Equal(Identity(c)) || !Check(d, r) {
			t.Fatalf("determinant -1: %v", d)
		}
		d = Random(rng, c, 6*c)
		for k := range d {
			d[k][0].Mul(d[k][0], big.NewInt(2))
		}
		r, ok := Reduce(d)
		p := int64(1)
		for k := range d {
			p *= r.D[k][k].Int64()
		}
		if !ok || p != 2 || r.Flip || !Check(d, r) {
			t.Fatalf("determinant 2: %v", d)
		}
	}
}
