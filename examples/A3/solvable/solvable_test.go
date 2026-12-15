package solvable

import (
	"fmt"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func ints(orders []*big.Int) string {
	return fmt.Sprint(orders)
}

// dihedral returns D_n as permutations of the n corners 0, ..., n-1.
func dihedral(n int) *Group {
	r := make(perm.Perm, n)
	s := make(perm.Perm, n)
	for i := range r {
		r[i] = (i + 1) % n
		s[i] = (n - i) % n
	}
	return New(n, []perm.Perm{r, s})
}

func symmetric(n int) *Group {
	c := make(perm.Perm, n)
	for i := range c {
		c[i] = (i + 1) % n
	}
	return New(n, []perm.Perm{perm.MustParse("(1 2)", n), c})
}

// quaternion returns Q_8 acting on its 8 elements by left multiplication.
// The element s*u is stored as 4*(1-s)/2 + u, with u = 0, 1, 2, 3 for
// 1, i, j, k.
func quaternion() *Group {
	// mul[u][v] = (sign, unit) of u*v for the units 1, i, j, k.
	type sv struct{ s, u int }
	mul := [4][4]sv{
		{{1, 0}, {1, 1}, {1, 2}, {1, 3}},
		{{1, 1}, {-1, 0}, {1, 3}, {-1, 2}},
		{{1, 2}, {-1, 3}, {-1, 0}, {1, 1}},
		{{1, 3}, {1, 2}, {-1, 1}, {-1, 0}},
	}
	left := func(u int) perm.Perm {
		p := make(perm.Perm, 8)
		for x := 0; x < 8; x++ {
			sx, ux := 1, x%4
			if x >= 4 {
				sx = -1
			}
			m := mul[u][ux]
			s := sx * m.s
			p[x] = m.u
			if s < 0 {
				p[x] += 4
			}
		}
		return p
	}
	return New(8, []perm.Perm{left(1), left(2)})
}

// heisenberg returns the upper unitriangular 3 by 3 matrices over F_p,
// acting on the p^3 column vectors.
func heisenberg(p int) *Group {
	idx := func(x, y, z int) int { return (x*p+y)*p + z }
	a := make(perm.Perm, p*p*p) // (x, y, z) -> (x + y, y, z)
	b := make(perm.Perm, p*p*p) // (x, y, z) -> (x, y + z, z)
	for x := 0; x < p; x++ {
		for y := 0; y < p; y++ {
			for z := 0; z < p; z++ {
				a[idx(x, y, z)] = idx((x+y)%p, y, z)
				b[idx(x, y, z)] = idx(x, (y+z)%p, z)
			}
		}
	}
	return New(p*p*p, []perm.Perm{a, b})
}

func TestDerivedSeries(t *testing.T) {
	cases := []struct {
		name string
		g    *Group
		want string
	}{
		{"S_3", symmetric(3), "[6 3 1]"},
		{"S_4", symmetric(4), "[24 12 4 1]"},
		{"S_5", symmetric(5), "[120 60]"},
		{"S_6", symmetric(6), "[720 360]"},
		{"D_4", dihedral(4), "[8 2 1]"},
		{"D_6", dihedral(6), "[12 3 1]"},
		{"D_8", dihedral(8), "[16 4 1]"},
		{"Q_8", quaternion(), "[8 2 1]"},
		{"H_3", heisenberg(3), "[27 3 1]"},
	}
	for _, c := range cases {
		if got := ints(DerivedSeries(c.g)); got != c.want {
			t.Errorf("%s: derived series %s, want %s", c.name, got, c.want)
		}
	}
}

func TestLowerCentral(t *testing.T) {
	cases := []struct {
		name string
		g    *Group
		want string
	}{
		{"S_3", symmetric(3), "[6 3]"},
		{"S_4", symmetric(4), "[24 12]"},
		{"D_4", dihedral(4), "[8 2 1]"},
		{"D_6", dihedral(6), "[12 3]"},
		{"D_8", dihedral(8), "[16 4 2 1]"},
		{"Q_8", quaternion(), "[8 2 1]"},
		{"H_3", heisenberg(3), "[27 3 1]"},
		{"H_5", heisenberg(5), "[125 5 1]"},
	}
	for _, c := range cases {
		if got := ints(LowerCentral(c.g)); got != c.want {
			t.Errorf("%s: lower central series %s, want %s", c.name, got, c.want)
		}
	}
}

// The six face turns of the Rubik cube on its 48 moving facelets, as in
// the package schreiersims.
var rubik = []string{
	"(1 3 8 6)(2 5 7 4)(9 33 25 17)(10 34 26 18)(11 35 27 19)",
	"(9 11 16 14)(10 13 15 12)(1 17 41 40)(4 20 44 37)(6 22 46 35)",
	"(17 19 24 22)(18 21 23 20)(6 25 43 16)(7 28 42 13)(8 30 41 11)",
	"(25 27 32 30)(26 29 31 28)(3 38 43 19)(5 36 45 21)(8 33 48 24)",
	"(33 35 40 38)(34 37 39 36)(3 9 46 32)(2 12 47 29)(1 14 48 27)",
	"(41 43 48 46)(42 45 47 44)(14 22 30 38)(15 23 31 39)(16 24 32 40)",
}

func TestRubikDerived(t *testing.T) {
	if testing.Short() {
		t.Skip("the cube takes a few seconds")
	}
	var gens []perm.Perm
	for _, s := range rubik {
		gens = append(gens, perm.MustParse(s, 48))
	}
	g := New(48, gens)
	d := Derived(g)
	idx := new(big.Int).Quo(g.Order(), d.Order())
	t.Logf("cube group %v, commutator subgroup %v, index %v", g.Order(), d.Order(), idx)
	if idx.Cmp(big.NewInt(2)) != 0 {
		t.Errorf("index of the commutator subgroup %v, want 2", idx)
	}
	// The commutator subgroup is its own commutator subgroup, so the
	// derived series of the cube group stops there.
	dd := Derived(d)
	if dd.Order().Cmp(d.Order()) != 0 {
		t.Errorf("second derived subgroup %v, want %v", dd.Order(), d.Order())
	}
}
