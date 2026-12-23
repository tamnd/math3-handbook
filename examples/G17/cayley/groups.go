package cayley

// Int is an element of the integers.
type Int int

// AddInt is the group law.
func AddInt(g, s Int) Int { return g + s }

// Plane is an element of Z^2.
type Plane struct{ P, Q int }

// PlaneGens has the generators (1, 0) and (0, 1) and their inverses.
var PlaneGens = []Plane{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}

// AddPlane is the group law.
func AddPlane(g, s Plane) Plane { return Plane{g.P + s.P, g.Q + s.Q} }

// FreeGens has the generators a and b of F_2. The capital letters are the inverses.
var FreeGens = []string{"a", "A", "b", "B"}

// MulFree multiplies a reduced word by one letter and reduces.
func MulFree(g, s string) string {
	if n := len(g); n > 0 && g[n-1]^s[0] == 'a'^'A' {
		return g[:n-1]
	}
	return g + s
}

// region groups

// Heis is the upper triangular matrix with the entries A, B next to the
// diagonal and C in the corner.
type Heis struct{ A, B, C int }

// MulHeis is the product of two such matrices.
func MulHeis(g, h Heis) Heis {
	return Heis{g.A + h.A, g.B + h.B, g.C + h.C + g.A*h.B}
}

// BS is the map u -> 2^K u + M/2^J with J >= 0, and with M odd if J > 0.
type BS struct{ K, M, J int }

// MulA and MulT multiply by a^e and t^e, with e = 1 or -1, from the right.
func (g BS) MulA(e int) BS {
	// The new translation part is M/2^J + e 2^K.
	for g.J+g.K < 0 {
		g.M, g.J = 2*g.M, g.J+1
	}
	g.M += e << (g.J + g.K)
	for g.J > 0 && g.M%2 == 0 {
		g.M, g.J = g.M/2, g.J-1
	}
	return g
}

func (g BS) MulT(e int) BS { g.K += e; return g }

// endregion

// HeisGens has x, y and their inverses.
var HeisGens = []Heis{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}}

// HeisGensZ has x, y, z and their inverses.
var HeisGensZ = append([]Heis{{0, 0, 1}, {0, 0, -1}}, HeisGens...)

// PowHeis returns g^n for n >= 0.
func PowHeis(g Heis, n int) Heis {
	h := Heis{}
	for range n {
		h = MulHeis(h, g)
	}
	return h
}

// BSGens names a, a^-1, t, t^-1 by (K, M) = (0, 1), (0, -1), (1, 0), (-1, 0).
var BSGens = []BS{{0, 1, 0}, {0, -1, 0}, {1, 0, 0}, {-1, 0, 0}}

// MulBS multiplies by one of the generators.
func MulBS(g, s BS) BS {
	if s.M != 0 {
		return g.MulA(s.M)
	}
	return g.MulT(s.K)
}
