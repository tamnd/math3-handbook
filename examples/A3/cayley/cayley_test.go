package cayley

import (
	"strconv"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func perms(id perm.Perm, gens ...perm.Perm) *Group[perm.Perm] {
	return Closure(id, gens, perm.Mul, perm.Perm.Key)
}

// dihedral returns D_n as permutations of the vertices 1, ..., n of a
// regular n-gon: r turns the vertex i to i + 1, and s fixes the vertex 1.
func dihedral(n int) *Group[perm.Perm] {
	r, s := make(perm.Perm, n), make(perm.Perm, n)
	for i := 0; i < n; i++ {
		r[i] = (i + 1) % n
		s[i] = (n - i) % n
	}
	return perms(perm.Identity(n), r, s)
}

func TestDihedral(t *testing.T) {
	for n := 3; n <= 12; n++ {
		g := dihedral(n)
		if g.Order() != 2*n {
			t.Errorf("D_%d has %d elements, want %d", n, g.Order(), 2*n)
		}
		tab := g.Table()
		if !IsLatin(tab) || IsAbelian(tab) {
			t.Errorf("D_%d: the table is not a Latin square, or it is symmetric", n)
		}
		r, s := g.Elems[1], g.Elems[2]
		if !perm.Equal(perm.Mul(s, perm.Mul(r, s)), r.Inv()) {
			t.Errorf("D_%d: srs is not r^-1", n)
		}
	}
}

func TestSquare(t *testing.T) {
	r, s := perm.MustParse("(1 2 3 4)", 4), perm.MustParse("(2 4)", 4)
	g := perms(perm.Identity(4), r, s)
	prof := g.OrderProfile()
	if g.Order() != 8 || prof[1] != 1 || prof[2] != 5 || prof[4] != 2 {
		t.Errorf("D_4: order %d, profile %v", g.Order(), prof)
	}
}

func TestS4(t *testing.T) {
	// exr:grp-closure-compute: (1 2 3 4) and (1 2) give all of S_4.
	g := perms(perm.Identity(4), perm.MustParse("(1 2 3 4)", 4), perm.MustParse("(1 2)", 4))
	prof := g.OrderProfile()
	if g.Order() != 24 || prof[1] != 1 || prof[2] != 9 || prof[3] != 8 || prof[4] != 6 {
		t.Errorf("S_4: order %d, profile %v", g.Order(), prof)
	}
	if tab := g.Table(); IsAbelian(tab) || !IsLatin(tab) {
		t.Errorf("S_4: abelian or not Latin")
	}
}

func TestCubeRotations(t *testing.T) {
	// The vertex (x, y, z) of the unit cube has the number x + 2y + 4z.
	rot := func(f func(x, y, z int) (int, int, int)) perm.Perm {
		p := make(perm.Perm, 8)
		for v := 0; v < 8; v++ {
			x, y, z := f(v&1, v>>1&1, v>>2&1)
			p[v] = x + 2*y + 4*z
		}
		return p
	}
	aboutZ := rot(func(x, y, z int) (int, int, int) { return 1 - y, x, z })
	aboutX := rot(func(x, y, z int) (int, int, int) { return x, 1 - z, y })
	g := perms(perm.Identity(8), aboutZ, aboutX)
	if g.Order() != 24 {
		t.Errorf("the cube has %d rotations, want 24", g.Order())
	}
	prof := g.OrderProfile()
	if prof[1] != 1 || prof[2] != 9 || prof[3] != 8 || prof[4] != 6 {
		t.Errorf("cube rotations: profile %v", prof)
	}
}

type mat2 [4]int // a b c d over F_2, the matrix [[a b] [c d]]

func mul2(x, y mat2) mat2 {
	return mat2{
		(x[0]*y[0] + x[1]*y[2]) % 2, (x[0]*y[1] + x[1]*y[3]) % 2,
		(x[2]*y[0] + x[3]*y[2]) % 2, (x[2]*y[1] + x[3]*y[3]) % 2,
	}
}

func TestGL2F2(t *testing.T) {
	key := func(x mat2) string {
		return strconv.Itoa(x[0]) + strconv.Itoa(x[1]) + strconv.Itoa(x[2]) + strconv.Itoa(x[3])
	}
	g := Closure(mat2{1, 0, 0, 1}, []mat2{{1, 1, 0, 1}, {0, 1, 1, 0}}, mul2, key)
	prof := g.OrderProfile()
	if g.Order() != 6 || IsAbelian(g.Table()) || prof[2] != 3 || prof[3] != 2 {
		t.Errorf("GL_2(F_2): order %d, profile %v", g.Order(), prof)
	}
}

func residues(n int, gens ...int) *Group[int] {
	mul := func(a, b int) int { return a * b % n }
	return Closure(1, gens, mul, strconv.Itoa)
}

func TestUnits(t *testing.T) {
	u15 := residues(15, 2, 7, 11, 14)
	prof := u15.OrderProfile()
	if u15.Order() != 8 || !IsAbelian(u15.Table()) || prof[2] != 3 || prof[4] != 4 {
		t.Errorf("U(15): order %d, profile %v", u15.Order(), prof)
	}
	u8 := residues(8, 3, 5, 7)
	if p := u8.OrderProfile(); u8.Order() != 4 || p[2] != 3 {
		t.Errorf("U(8): order %d, profile %v", u8.Order(), p)
	}
	u5 := residues(5, 2)
	if p := u5.OrderProfile(); u5.Order() != 4 || p[4] != 2 {
		t.Errorf("U(5): order %d, profile %v", u5.Order(), p)
	}
}

func TestCyclicOrders(t *testing.T) {
	// In Z/12 the element k has order 12 / gcd(12, k).
	add := func(a, b int) int { return (a + b) % 12 }
	g := Closure(0, []int{1}, add, strconv.Itoa)
	for i, x := range g.Elems {
		gcd := func(a, b int) int {
			for b != 0 {
				a, b = b, a%b
			}
			return a
		}
		if g.ElementOrder(i) != 12/gcd(12, x) {
			t.Errorf("Z/12: %d has order %d", x, g.ElementOrder(i))
		}
	}
}
