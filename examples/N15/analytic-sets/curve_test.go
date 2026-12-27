package analyticsets

import (
	"math/big"
	"testing"
)

func check(t *testing.T, name string, got Poly, want string) {
	t.Helper()
	if got.String() != want {
		t.Errorf("%s is %s, want %s", name, got, want)
	}
}

// The twisted cubic with z0 = 1, z3 = x and the form z1 + 2 z2.
func TestTwistedCubic(t *testing.T) {
	h := Eliminate(3, P(0, 1, 2))
	check(t, "c1", h[1], "0")
	check(t, "c2", h[2], "-6 x^1")
	check(t, "c3", h[3], "-8 x^2 + -1 x^1")
}

// The curve (t^3, t^4, t^5) with the forms z2, z3 and z2 + 2 z3.
func TestSpaceCurve(t *testing.T) {
	w2 := Eliminate(3, Mono(1, 4))
	check(t, "W2, c1", w2[1], "0")
	check(t, "W2, c2", w2[2], "0")
	check(t, "W2, c3", w2[3], "-1 x^4")
	check(t, "the discriminant of W2", Discriminant(w2), "-27 x^8")
	w3 := Eliminate(3, Mono(1, 5))
	check(t, "W3, c3", w3[3], "-1 x^5")
	h := Eliminate(3, Mono(1, 4).Plus(Mono(2, 5), big.NewRat(1, 1)))
	check(t, "c2", h[2], "-6 x^3")
	check(t, "c3", h[3], "-8 x^5 + -1 x^4")
}

// T^2 - x has the discriminant 4x, and T^2 + x T + 1 has x^2 - 4.
func TestDiscriminant(t *testing.T) {
	check(t, "disc(T^2 - x)", Discriminant([]Poly{P(1), nil, P(0, -1)}), "4 x^1")
	check(t, "disc(T^2 + x T + 1)", Discriminant([]Poly{P(1), P(0, 1), P(1)}), "1 x^2 + -4 x^0")
	check(t, "Res(T - x, T - 3)", Resultant([]Poly{P(1), P(0, -1)}, []Poly{P(1), P(-3)}), "1 x^1 + -3 x^0")
}

func TestSheets(t *testing.T) {
	cusp := []Term{{1, 0, 2}, {-1, 3, 0}}
	loop := []Term{{1, 0, 2}, {-1, 2, 0}, {-1, 3, 0}}
	for _, c := range []struct {
		f    []Term
		u, v int64
		want int
	}{{cusp, 0, 1, 2}, {cusp, 1, 0, 3}, {cusp, 5, 1, 2}, {loop, 0, 1, 2}, {loop, 1, 1, 3}, {loop, 1, -1, 3}, {[]Term{{1, 1, 1}}, 1, 0, 0}} {
		if got := Sheets(c.f, c.u, c.v); got != c.want {
			t.Errorf("Sheets(%v, %d, %d) = %d, want %d", c.f, c.u, c.v, got, c.want)
		}
	}
}
