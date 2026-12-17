package wallpaper

import (
	"math"
	"testing"
)

// The catalogue gives seventeen groups, and Identify names each of them.
func TestSeventeen(t *testing.T) {
	order := map[string]int{"p1": 1, "p2": 2, "pm": 2, "pg": 2, "cm": 2, "pmm": 4, "pmg": 4, "pgg": 4,
		"cmm": 4, "p4": 4, "p4m": 8, "p4g": 8, "p3": 3, "p3m1": 6, "p31m": 6, "p6": 6, "p6m": 12}
	seen := map[string]bool{}
	for _, e := range Catalogue {
		g, err := New(e.Lattice[0], e.Lattice[1], e.Gens...)
		if err != nil {
			t.Fatalf("%s: %v", e.Name, err)
		}
		if len(g.Reps) != order[e.Name] {
			t.Errorf("%s: the point group has %d elements, want %d", e.Name, len(g.Reps), order[e.Name])
		}
		if got := Identify(g); got != e.Name {
			t.Errorf("Identify(%s) = %s", e.Name, got)
		}
		seen[Identify(g)] = true
	}
	if len(seen) != 17 {
		t.Errorf("%d names, want 17", len(seen))
	}
}

// The name does not change when we move, turn and scale the pattern, or take
// another basis of the lattice.
func TestConjugate(t *testing.T) {
	R, lam, s := Rot(37), 1.7, Vec{0.31, -0.42}
	for _, e := range Catalogue {
		phi := func(x Vec) Vec { return Add(Scale(lam, R.Apply(x)), s) }
		lin := func(x Vec) Vec { return Scale(lam, R.Apply(x)) }
		u, v := lin(e.Lattice[0]), lin(e.Lattice[1])
		u, v = Add(Scale(2, u), v), Add(u, v)
		var gens []Iso
		for _, f := range e.Gens {
			// phi f phi^-1 has the matrix R A R^T and sends phi(0) = s to phi(f(0)).
			A := R.Mul(f.A).Mul(Mat{{R[0][0], R[1][0]}, {R[0][1], R[1][1]}})
			gens = append(gens, Iso{A, Sub(phi(f.B), A.Apply(s))})
		}
		g, err := New(u, v, gens...)
		if err != nil {
			t.Fatalf("%s: %v", e.Name, err)
		}
		if got := Identify(g); got != e.Name {
			t.Errorf("Identify of a conjugate of %s = %s", e.Name, got)
		}
	}
}

// A reduced basis spans the same lattice, and it satisfies the two
// inequalities of a reduced basis.
func TestReduce(t *testing.T) {
	cases := [][2]Vec{{{5, 3}, {8, 5}}, {{101, 37}, {30, 11}}, {{1, 0}, {1000.5, 0.866}}, {{3, 1}, {1, 3}}}
	for _, c := range cases {
		u, v := Reduce(c[0], c[1])
		if math.Abs(math.Abs(Det(u, v))-math.Abs(Det(c[0], c[1]))) > 1e-9 {
			t.Errorf("Reduce%v changes the area to %v", c, Det(u, v))
		}
		if Norm2(u) > Norm2(v)+1e-9 || 2*math.Abs(Dot(u, v)) > Norm2(u)+1e-9 {
			t.Errorf("Reduce%v = %v, %v is not reduced", c, u, v)
		}
	}
	u, v := Reduce(Vec{5, 3}, Vec{8, 5})
	if Norm2(u) != 1 || Norm2(v) != 1 || Dot(u, v) != 0 {
		t.Errorf("Reduce((5,3), (8,5)) = %v, %v, want two orthogonal unit vectors", u, v)
	}
}

// The lattice types of the catalogue and of the bases of the exercises.
func TestLatticeType(t *testing.T) {
	cases := []struct {
		u, v Vec
		want string
	}{
		{oblique[0], oblique[1], "oblique"},
		{rect[0], rect[1], "rectangular"},
		{centred[0], centred[1], "centred rectangular"},
		{square[0], square[1], "square"},
		{hexagon[0], hexagon[1], "hexagonal"},
		{Vec{2, 0}, Vec{1, 3}, "centred rectangular"},
		{Vec{1, 2}, Vec{2, -1}, "square"},
		{Vec{2, 0}, Vec{1, math.Sqrt(3)}, "hexagonal"},
		{Vec{3, 0}, Vec{1, 2}, "oblique"},
		{Vec{3, 1}, Vec{1, 3}, "centred rectangular"},
		{Vec{4, 0}, Vec{0, 3}, "rectangular"},
	}
	for _, c := range cases {
		if got := LatticeType(c.u, c.v); got != c.want {
			t.Errorf("LatticeType(%v, %v) = %s, want %s", c.u, c.v, got, c.want)
		}
	}
}

// A rotation of order 5, 7 or 8 keeps no lattice: New refuses it.
func TestCrystallographic(t *testing.T) {
	for _, n := range []float64{5, 7, 8, 10, 12} {
		for _, b := range [][2]Vec{oblique, rect, centred, square, hexagon} {
			if _, err := New(b[0], b[1], Iso{A: Rot(360 / n)}); err == nil {
				t.Errorf("a rotation of order %v keeps the lattice %v", n, b)
			}
		}
	}
}

// Each of the seventeen orbifold signatures costs exactly 2.
func TestMagic(t *testing.T) {
	for _, e := range Catalogue {
		if c := Cost(e.Orbifold); math.Abs(c-2) > 1e-12 {
			t.Errorf("%s %s costs %v", e.Name, e.Orbifold, c)
		}
	}
}

// The orbit of a motif under p4 has 4 (2n + 1)^2 copies.
func TestOrbit(t *testing.T) {
	g, _ := New(square[0], square[1], Iso{A: Rot(90)})
	if got := len(g.Orbit([]Vec{{0.1, 0.2}}, 2)); got != 100 {
		t.Errorf("orbit of p4: %d copies, want 100", got)
	}
}
