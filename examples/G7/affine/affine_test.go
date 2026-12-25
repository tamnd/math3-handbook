package affine

import (
	"maps"
	"testing"
)

func TestImplicit(t *testing.T) {
	for _, c := range []struct {
		name string
		u, v []int64
		want Poly
	}{
		{"node", []int64{-1, 0, 1}, []int64{0, -1, 0, 1}, Poly{{0, 2}: 1, {3, 0}: -1, {2, 0}: -1}},
		{"cusp", []int64{0, 0, 1}, []int64{0, 0, 0, 1}, Poly{{0, 2}: 1, {3, 0}: -1}},
		{"parabola twice", []int64{0, 0, 1}, []int64{0, 0, 0, 0, 1}, Poly{{0, 2}: 1, {2, 1}: -2, {4, 0}: 1}},
	} {
		if got := Implicit(c.u, c.v); !maps.Equal(got, c.want) {
			t.Errorf("%s: got %v, want %v", c.name, got, c.want)
		}
	}
}

// For u = t^3 - 3t + 1 and v = t^2 + 2 the equation is
// (x - 1)^2 = (y - 2)(y - 5)^2, since u - 1 = t(t^2 - 3).
func TestImplicitValues(t *testing.T) {
	r := Implicit([]int64{1, -3, 0, 1}, []int64{2, 0, 1})
	for x := int64(-20); x <= 20; x++ {
		for y := int64(-20); y <= 20; y++ {
			want := (x-1)*(x-1) - (y-2)*(y-5)*(y-5)
			if got := r.Eval(x, y); got != want {
				t.Errorf("(%d, %d): got %d, want %d", x, y, got, want)
			}
		}
	}
}

var (
	cusp      = Func(func(a []int) int { return a[1]*a[1] - a[0]*a[0]*a[0] })
	node      = nodeTwist(1)
	hyperbola = Func(func(a []int) int { return a[0]*a[1] - 1 })
	sl2       = Func(func(a []int) int { return a[0]*a[3] - a[1]*a[2] - 1 })
)

// nodeTwist is y^2 = x^3 + c x^2.
func nodeTwist(c int) Func {
	return func(a []int) int { return a[1]*a[1] - a[0]*a[0]*a[0] - c*a[0]*a[0] }
}

func TestPoints(t *testing.T) {
	for _, p := range []int{3, 5, 7, 11} {
		for _, c := range []struct {
			name    string
			fs      []Func
			n, want int
		}{
			{"line", nil, 1, p},
			{"cusp", []Func{cusp}, 2, p},
			{"node", []Func{node}, 2, p - 1},
			{"hyperbola", []Func{hyperbola}, 2, p - 1},
			{"SL2", []Func{sl2}, 4, p*p*p - p},
		} {
			got := len(Points(c.fs, c.n, p))
			t.Logf("p = %d: %s has %d points", p, c.name, got)
			if got != c.want {
				t.Errorf("p = %d: %s has %d points, want %d", p, c.name, got, c.want)
			}
		}
	}
}

// The curve y^2 = x^3 + c x^2 has p - 1 points if c is a square in Z/p and
// p + 1 points if it is not, for c != 0 and odd p.
func TestNode(t *testing.T) {
	if got := len(Points([]Func{node}, 2, 2)); got != 2 {
		t.Errorf("p = 2: %d points, want 2", got)
	}
	for _, p := range []int{3, 5, 7, 11, 13, 17, 19, 23, 29, 31} {
		square := map[int]bool{}
		for s := 1; s < p; s++ {
			square[s*s%p] = true
		}
		for c := 1; c < p; c++ {
			want := p + 1
			if square[c] {
				want = p - 1
			}
			if got := len(Points([]Func{nodeTwist(c)}, 2, p)); got != want {
				t.Errorf("p = %d, c = %d: %d points, want %d", p, c, got, want)
			}
		}
	}
}
