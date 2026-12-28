package basechange

import (
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G14/projective"
)

// TestLine is the family of the opening, the extensions of O by O(-2) with the class t.
func TestLine(t *testing.T) {
	e := Extension{A: -2, B: 0, Class: [][]int{{0, 1}}}
	if h0, h1 := e.Generic(7); h0 != 0 || h1 != 0 {
		t.Errorf("generic point: %d, %d", h0, h1)
	}
	if got := e.Jumps(7); !slices.Equal(got, []int{0}) {
		t.Errorf("jumps at %v", got)
	}
}

// TestHankel is the family with two jumps in the section on semicontinuity.
func TestHankel(t *testing.T) {
	e := Extension{A: -3, B: 1, Class: [][]int{{0, 1}, {0, 1}, {0, 0, 1}}}
	const p = 7
	if h0, h1 := e.Generic(p); h0 != 0 || h1 != 0 {
		t.Errorf("generic point: %d, %d", h0, h1)
	}
	for c, want := range []int{2, 1, 0, 0, 0, 0, 0} {
		h0, h1 := e.Fibre(p, c)
		if s0, s1 := split(p, e, c); h0 != want || h1 != want || s0 != want || s1 != want {
			t.Errorf("t = %d: %d, %d, want %d twice", c, h0, h1, want)
		}
	}
}

// TestSemicontinuity compares the fibres with the splitting type, and with the generic point, for random families.
func TestSemicontinuity(t *testing.T) {
	const p = 11
	r := rand.New(rand.NewPCG(8, 8))
	jumped := 0
	for range 200 {
		e := Extension{A: -2 - r.IntN(3), B: r.IntN(3)}
		for range e.B - e.A - 1 {
			e.Class = append(e.Class, []int{r.IntN(p), r.IntN(p), r.IntN(p)})
		}
		g0, g1 := e.Generic(p)
		if g0-g1 != e.A+e.B+2 {
			t.Fatalf("%v: wrong characteristic", e)
		}
		jumped += len(e.Jumps(p))
		for c := range p {
			h0, h1 := e.Fibre(p, c)
			if h0 < g0 || h1 < g1 || h0-h1 != g0-g1 {
				t.Fatalf("%v at %d: %d, %d and generic %d, %d", e, c, h0, h1, g0, g1)
			}
			if s0, s1 := split(p, e, c); s0 != h0 || s1 != h1 {
				t.Fatalf("%v at %d: %d, %d, but %d, %d from the splitting type", e, c, h0, h1, s0, s1)
			}
		}
	}
	if jumped == 0 {
		t.Error("no family jumps")
	}
}

// split finds h^0 and h^1 of a fibre from the splitting type of the bundle.
func split(p int, e Extension, c int) (h0, h1 int) {
	corner := projective.Laurent{}
	for i, f := range e.Class {
		if v := value(p, f, c); v != 0 {
			corner[e.B-i-1] = v
		}
	}
	for _, d := range projective.Split(p, [][]projective.Laurent{{{e.A: 1}, corner}, {{}, {e.B: 1}}}) {
		h := projective.LineBundle(1, d)
		h0, h1 = h0+h[0], h1+h[1]
	}
	return h0, h1
}

// TestTorsion compares h^0 of O(nP - nO) with the group law. The curve of the exercise is the first one.
func TestTorsion(t *testing.T) {
	want := []int{1, 4, 1, 8}
	for i, e := range []Cubic{{7, -1, 0}, {7, 1, 1}, {11, 1, 3}, {13, 0, 2}} {
		for n := 1; n <= 7; n++ {
			count := 0
			for _, q := range e.Points() {
				sum := Point{Infinity: true}
				for range n {
					sum = e.Add(sum, q)
				}
				h := e.Sections(n, q)
				if (h == 1) != sum.Infinity || h > 1 {
					t.Errorf("%v: n = %d, point %v: h^0 = %d, nP = %v", e, n, q, h, sum)
				}
				count += h
			}
			if i == 0 && n <= 4 && count != want[n-1] {
				t.Errorf("n = %d: %d points, want %d", n, count, want[n-1])
			}
		}
	}
	if got := len(Cubic{7, -1, 0}.Points()); got != 8 {
		t.Errorf("%d points, want 8", got)
	}
}
