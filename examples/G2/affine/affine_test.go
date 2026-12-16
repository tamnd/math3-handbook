package affine

import (
	"math/big"
	"testing"
)

func r(a, b int64) *big.Rat { return big.NewRat(a, b) }

func eq(p, q Point) bool { return p.X.Cmp(q.X) == 0 && p.Y.Cmp(q.Y) == 0 }

func TestBarycentric(t *testing.T) {
	a, b, c := Pt(0, 0), Pt(3, 0), Pt(0, 3)
	cases := []struct {
		x    Point
		want [3]*big.Rat
	}{
		{Pt(1, 1), [3]*big.Rat{r(1, 3), r(1, 3), r(1, 3)}},
		{Pt(1, 0), [3]*big.Rat{r(2, 3), r(1, 3), r(0, 1)}},
		{Pt(3, 3), [3]*big.Rat{r(-1, 1), r(1, 1), r(1, 1)}},
	}
	for _, tc := range cases {
		w, err := Barycentric(tc.x, a, b, c)
		if err != nil {
			t.Fatal(err)
		}
		for i := range 3 {
			if w[i].Cmp(tc.want[i]) != 0 {
				t.Errorf("Barycentric(%v): weight %d is %v, want %v", tc.x, i, w[i], tc.want[i])
			}
		}
		if got := Combine(w, [3]Point{a, b, c}); !eq(got, tc.x) {
			t.Errorf("Combine gives %v, want %v", got, tc.x)
		}
	}
	if _, err := Barycentric(Pt(1, 1), a, b, Pt(6, 0)); err == nil {
		t.Error("collinear points were accepted")
	}
}

func TestAffineMap(t *testing.T) {
	from := [3]Point{Pt(0, 0), Pt(1, 0), Pt(0, 1)}
	to := [3]Point{Pt(1, 1), Pt(3, 2), Pt(2, 4)}
	f, err := AffineMap(from, to)
	if err != nil {
		t.Fatal(err)
	}
	for i := range 3 {
		if !eq(f(from[i]), to[i]) {
			t.Errorf("f(P%d) = %v, want %v", i, f(from[i]), to[i])
		}
	}
	if got := f(Pt(1, 1)); !eq(got, Pt(4, 5)) {
		t.Errorf("f(1, 1) = %v, want (4, 5)", got)
	}
	// f keeps midpoints and the ratio of parallel segments.
	x, y := Pt(5, -2), Pt(-3, 7)
	half := [3]*big.Rat{r(1, 2), r(1, 2), r(0, 1)}
	m := Combine(half, [3]Point{x, y, x})
	if want := Combine(half, [3]Point{f(x), f(y), f(x)}); !eq(f(m), want) {
		t.Errorf("f(midpoint) = %v, want %v", f(m), want)
	}
}

func TestHull(t *testing.T) {
	var pts []Point
	for x := int64(0); x <= 3; x++ {
		for y := int64(0); y <= 3; y++ {
			pts = append(pts, Pt(x, y))
		}
	}
	pts = append(pts, Pt(1, 1), Pt(2, 1))
	h := Hull(pts)
	want := []Point{Pt(0, 0), Pt(3, 0), Pt(3, 3), Pt(0, 3)}
	if len(h) != len(want) {
		t.Fatalf("hull has %d vertices, want %d", len(h), len(want))
	}
	for i := range want {
		if !eq(h[i], want[i]) {
			t.Errorf("vertex %d is %v, want %v", i, h[i], want[i])
		}
	}
	if h := Hull([]Point{Pt(0, 0), Pt(1, 1), Pt(2, 2)}); len(h) != 2 {
		t.Errorf("collinear points give %d vertices, want 2", len(h))
	}
}

// An affine map with positive determinant sends the hull of a set onto the
// hull of its image, vertex by vertex.
func TestHullAffine(t *testing.T) {
	pts := []Point{Pt(0, 0), Pt(4, 1), Pt(2, 2), Pt(1, 3), Pt(3, 5), Pt(5, 4), Pt(2, 1)}
	f, err := AffineMap([3]Point{Pt(0, 0), Pt(1, 0), Pt(0, 1)}, [3]Point{Pt(1, 1), Pt(3, 2), Pt(2, 4)})
	if err != nil {
		t.Fatal(err)
	}
	var img []Point
	for _, p := range pts {
		img = append(img, f(p))
	}
	h, hi := Hull(pts), Hull(img)
	if len(h) != len(hi) {
		t.Fatalf("the hulls have %d and %d vertices", len(h), len(hi))
	}
	for _, v := range h {
		found := false
		for _, w := range hi {
			found = found || eq(f(v), w)
		}
		if !found {
			t.Errorf("f(%v) is not a vertex of the hull of the image", v)
		}
	}
}
