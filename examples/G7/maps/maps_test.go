package maps

import (
	"slices"
	"testing"
)

var x, y, z = X(0), X(1), X(2)

var (
	cremona  = Map{y.Mul(z), x.Mul(z), x.Mul(y)}
	identity = Map{x, y, z}
	circle   = x.Mul(x).Add(y.Mul(y)).Sub(z.Mul(z))
)

func TestCremona(t *testing.T) {
	h, ok := Compose(cremona, cremona)
	if !ok || !h.Equal(identity) {
		t.Fatalf("%v, %v", h, ok)
	}
	for i, p := range [][]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}} {
		if got := h.At(p); got[i] == 0 {
			t.Errorf("the common factor is still there: %v at %v", got, p)
		}
		if got := cremona.At(p); !slices.Equal(got, []int{0, 0, 0}) {
			t.Errorf("Cremona at %v: %v", p, got)
		}
	}
}

// The map a^-1 k a for a linear map a has the common factor of three linear forms after composition with itself.
func TestConjugate(t *testing.T) {
	a := Map{x.Add(y), y.Sub(z), x.Add(z.Mul(Const(3)))}
	// The adjugate of the matrix with the rows (1, 1, 0), (0, 1, -1), (1, 0, 3).
	b := Map{
		x.Mul(Const(3)).Sub(y.Mul(Const(3))).Sub(z),
		y.Mul(Const(3)).Sub(x).Add(z),
		y.Add(z).Sub(x),
	}
	if h, ok := Compose(b, a); !ok || !h.Equal(identity) {
		t.Fatalf("not inverse: %v", h)
	}
	h, _ := Compose(cremona, a)
	h, _ = Compose(b, h)
	hh, ok := Compose(h, h)
	if !ok || !hh.Equal(identity) {
		t.Fatalf("%v", hh)
	}
	for i := range hh {
		if q, ok := hh[i].Div(identity[i]); !ok || q.lift(3).Sub(Const(1)).IsZero() == q.lift(3).Add(Const(1)).IsZero() {
			t.Errorf("a common factor is left in %v", hh[i])
		}
	}
}

func TestComposeEmpty(t *testing.T) {
	// The line x = y = 0 of points [0 : 0 : 1] goes to the point where the Cremona map is not defined.
	if h, ok := Compose(cremona, Map{Const(0), Const(0), x}); ok {
		t.Errorf("composition %v", h)
	}
}

func TestCircleMaps(t *testing.T) {
	s, u := X(0), X(1)
	psi := Map{s.Mul(s).Sub(u.Mul(u)), s.Mul(u).Mul(Const(2)), s.Mul(s).Add(u.Mul(u))}
	if !circle.Subst(psi).IsZero() {
		t.Error("the image is not in the circle")
	}
	for _, phi := range []Map{{x.Add(z), y}, {y, z.Sub(x)}} {
		if h, ok := Compose(phi, psi); !ok || !h.Equal(Map{s, u}) {
			t.Errorf("phi after psi: %v", h)
		}
	}
}

func TestTriples(t *testing.T) {
	p := []int{-1, 0, 1}
	for _, c := range [][2][]int{{{2, 1, 0}, {3, 4, 5}}, {{3, 2, 0}, {5, 12, 13}}, {{4, 3, 0}, {7, 24, 25}}} {
		got := Second(circle, p, c[0], 0)
		if got[2] < 0 {
			for i := range got {
				got[i] = -got[i]
			}
		}
		if !slices.Equal(got, c[1]) {
			t.Errorf("v = %v: %v, want %v", c[0], got, c[1])
		}
	}
	if got := Second(circle, p, []int{0, 1, 0}, 0); !slices.Equal(got, []int{1, 0, -1}) && !slices.Equal(got, p) {
		t.Errorf("the tangent gives %v, want p", got)
	}
}

func TestCensus(t *testing.T) {
	for _, m := range []int{2, 3, 5, 7} {
		over, back := Census(m)
		total, one, p := 1, 0, 0
		for u, pts := range over {
			total += len(pts)
			if u[2] != 0 {
				one++
				if len(pts) != 1 || !slices.Equal(pts[0], back[u]) {
					t.Errorf("over %v: %v, back %v", u, pts, back[u])
				}
			} else if len(pts) != m || back[u] != nil {
				t.Errorf("over %v: %v, back %v", u, pts, back[u])
			}
		}
		if total != (m+1)*(m+1) || one != m*m || len(over) != m*m+2 || len(back) != m*m+m+1 {
			t.Errorf("m = %d: total %d, one to one %d", m, total, one)
		}
		for _, b := range back {
			if slices.Equal(b, []int{1, 0, 0, 0}) {
				p++
			}
		}
		if p != m-1 {
			t.Errorf("m = %d: %d points go to p", m, p)
		}
	}
}
