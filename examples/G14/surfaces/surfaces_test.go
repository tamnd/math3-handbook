package surfaces

import (
	"slices"
	"testing"
)

func TestQuadric(t *testing.T) {
	q := Quadric()
	for a := range 5 {
		for b := range 5 {
			if got, want := q.Euler([]int{a, b}), (a+1)*(b+1); got != want {
				t.Errorf("Euler(%d, %d) = %d, want %d", a, b, got, want)
			}
			if got, want := q.Genus([]int{a, b}), (a-1)*(b-1); got != want {
				t.Errorf("Genus(%d, %d) = %d, want %d", a, b, got, want)
			}
		}
	}
	if got := q.Dot([]int{2, 3}, []int{1, 4}); got != 11 {
		t.Errorf("(2, 3).(1, 4) = %d, want 11", got)
	}
}

func TestSpace(t *testing.T) {
	square := []int{9, 8, 3, 0, 5, 24, 63}
	genus := []int{0, 0, 0, 1, 4, 10, 20}
	hodge := []int{3, 4, 9, 24, 55, 108, 189}
	for i := range square {
		s := Space(i + 1)
		if got := s.Dot(s.K, s.K); got != square[i] {
			t.Errorf("degree %d: K^2 = %d, want %d", i+1, got, square[i])
		}
		if got := s.Chi - 1; got != genus[i] {
			t.Errorf("degree %d: geometric genus %d, want %d", i+1, got, genus[i])
		}
		if got := s.Hodge(); got != hodge[i] {
			t.Errorf("degree %d: e = %d, want %d", i+1, got, hodge[i])
		}
	}
}

func TestPlane(t *testing.T) {
	for r := range 9 {
		s := Plane(r)
		if got := s.Dot(s.K, s.K); got != 9-r {
			t.Errorf("r = %d: K^2 = %d, want %d", r, got, 9-r)
		}
		if got := s.Hodge(); got != 3+r {
			t.Errorf("r = %d: e = %d, want %d", r, got, 3+r)
		}
	}
	// A quintic with a triple point.
	s := Plane(1)
	c := []int{5, -3}
	if s.Genus(c) != 3 || s.Dot(c, c) != 16 {
		t.Errorf("quintic: genus %d and square %d, want 3 and 16", s.Genus(c), s.Dot(c, c))
	}
}

func TestClasses(t *testing.T) {
	// The numbers of classes with the square -1 on the plane with r points blown up.
	for r, want := range []int{0, 1, 3, 6, 10, 16, 27, 56, 240} {
		if got := len(Classes(r, -1, -1, 7)); got != want {
			t.Errorf("r = %d: %d classes, want %d", r, got, want)
		}
	}
	lines := Classes(6, -1, -1, 7)
	s := Plane(6)
	for _, l := range lines {
		meets := 0
		for _, m := range lines {
			if s.Dot(l, m) == 1 {
				meets++
			}
		}
		if meets != 10 || s.Genus(l) != 0 {
			t.Errorf("the class %v meets %d others and has genus %d, want 10 and 0", l, meets, s.Genus(l))
		}
	}
	if got := len(Classes(6, -2, 0, 7)); got != 72 {
		t.Errorf("%d classes of square -2 orthogonal to K, want 72", got)
	}
}

func TestPoints(t *testing.T) {
	for _, c := range []struct{ p, a, b, want int }{
		{5, 1, 1, 9}, {5, 0, 1, 6}, {7, 1, 1, 5}, {7, 1, 0, 8}, {11, 1, 1, 14}, {13, 1, 1, 18}, {13, 0, 1, 12},
	} {
		if got := Points(c.p, c.b, c.a, 0, 1); got != c.want || !Smooth(c.p, c.a, c.b) {
			t.Errorf("p = %d, (%d, %d): %d points, want %d on a smooth curve", c.p, c.a, c.b, got, c.want)
		}
	}
	for _, c := range [][2]int{{3, 4}, {7, 8}, {11, 8}, {13, 14}} {
		if got := Points(c[0], 1, 0, 0, 0, 0, 1); got != c[1] || !WithinBound(got, c[0], 2) {
			t.Errorf("y^2 = x^5 + 1 for p = %d: %d points, want %d", c[0], got, c[1])
		}
	}
}

func TestEveryNumberOccurs(t *testing.T) {
	for _, p := range []int{5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47} {
		var counts []int
		for a := range p {
			for b := range p {
				if Smooth(p, a, b) {
					counts = append(counts, Points(p, b, a, 0, 1))
				}
			}
		}
		for n := range 2*p + 3 {
			if slices.Contains(counts, n) != WithinBound(n, p, 1) {
				t.Errorf("p = %d: %d points occur or are allowed, but not both", p, n)
			}
		}
	}
}
