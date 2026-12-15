package orbit

import (
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// cubeFaces returns two rotations of a cube as permutations of its faces
// 0: +x, 1: -x, 2: +y, 3: -y, 4: +z, 5: -z. The first turns by a quarter
// about the z-axis (x to y), the second by a quarter about the x-axis (y to z).
func cubeFaces() []perm.Perm {
	return []perm.Perm{
		{2, 3, 1, 0, 4, 5},
		{0, 1, 4, 5, 3, 2},
	}
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func pow(k, n int) int {
	r := 1
	for i := 0; i < n; i++ {
		r *= k
	}
	return r
}

func TestOrbitAndTransversal(t *testing.T) {
	gens := []perm.Perm{perm.MustParse("(1 2 3 4)", 4), perm.MustParse("(2 4)", 4)}
	o, gen, from := Orbit(gens, 0)
	if len(o) != 4 {
		t.Fatalf("D_4 orbit of vertex 1: %v", o)
	}
	for _, y := range o {
		if u := Transversal(gens, 0, y, gen, from); u[0] != y {
			t.Errorf("transversal element for %d sends 1 to %d", y+1, u[0]+1)
		}
	}
	h := []perm.Perm{perm.MustParse("(1 2)", 5), perm.MustParse("(3 4 5)", 5)}
	if got := len(Orbits(h)); got != 2 {
		t.Errorf("<(1 2), (3 4 5)> has %d orbits, want 2", got)
	}
}

func TestOrbitStabilizer(t *testing.T) {
	faces := Elements(cubeFaces())
	if len(faces) != 24 {
		t.Fatalf("the cube has %d rotations, want 24", len(faces))
	}
	o, _, _ := Orbit(cubeFaces(), 4)
	stab := 0
	for _, g := range faces {
		if g[4] == 4 {
			stab++
		}
	}
	if len(o) != 6 || stab != 4 || len(o)*stab != len(faces) {
		t.Errorf("faces: orbit %d, stabilizer %d", len(o), stab)
	}
	// The rotations of a regular tetrahedron are the even permutations of
	// its four vertices: 12 = 4 · 3.
	tet := Elements([]perm.Perm{perm.MustParse("(1 2 3)", 4), perm.MustParse("(1 2)(3 4)", 4)})
	fix := 0
	for _, g := range tet {
		if g[0] == 0 {
			fix++
		}
	}
	if len(tet) != 12 || fix != 3 {
		t.Errorf("tetrahedron: %d rotations, %d fix a vertex", len(tet), fix)
	}
}

func TestNecklaces(t *testing.T) {
	for n := 1; n <= 7; n++ {
		r := make(perm.Perm, n)
		for i := range r {
			r[i] = (i + 1) % n
		}
		for k := 2; k <= 3; k++ {
			gens := []perm.Perm{Induced(r, k)}
			brute := len(Orbits(gens))
			burnside := CountOrbits(Elements(gens))
			sum := 0
			for i := 0; i < n; i++ {
				sum += pow(k, gcd(i, n))
			}
			if brute != burnside || burnside != sum/n {
				t.Errorf("n=%d k=%d: brute %d, Burnside %d, formula %d", n, k, brute, burnside, sum/n)
			}
		}
	}
	// Four beads in two colours: six necklaces (fig:act-necklaces).
	r4 := perm.MustParse("(1 2 3 4)", 4)
	if got := CountOrbits(Elements([]perm.Perm{Induced(r4, 2)})); got != 6 {
		t.Errorf("4 beads, 2 colours: %d necklaces, want 6", got)
	}
}

func TestColourings(t *testing.T) {
	// A 2 by 2 grid turned by quarter turns: its cells 1 2 / 4 3 are cycled.
	grid := perm.MustParse("(1 2 3 4)", 4)
	if got := CountOrbits(Elements([]perm.Perm{Induced(grid, 2)})); got != 6 {
		t.Errorf("2 by 2 grid: %d colourings up to rotation, want 6", got)
	}
	want := map[int]int{2: 10, 3: 57}
	for k, w := range want {
		var gens []perm.Perm
		for _, g := range cubeFaces() {
			gens = append(gens, Induced(g, k))
		}
		elems := Elements(gens)
		if len(elems) != 24 {
			t.Fatalf("the induced group has %d elements", len(elems))
		}
		if got, brute := CountOrbits(elems), len(Orbits(gens)); got != w || brute != w {
			t.Errorf("cube faces, %d colours: Burnside %d, brute %d, want %d", k, got, brute, w)
		}
	}
}

// classes returns the sizes of the conjugacy classes of the group, sorted.
func classes(elems []perm.Perm) []int {
	done := map[string]bool{}
	var sizes []int
	for _, x := range elems {
		if done[x.Key()] {
			continue
		}
		c := 0
		for _, g := range elems {
			y := perm.Mul(g, perm.Mul(x, g.Inv()))
			if !done[y.Key()] {
				done[y.Key()] = true
				c++
			}
		}
		sizes = append(sizes, c)
	}
	sort.Ints(sizes)
	return sizes
}

func equal(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

func TestClassEquation(t *testing.T) {
	s4 := Elements([]perm.Perm{perm.MustParse("(1 2 3 4)", 4), perm.MustParse("(1 2)", 4)})
	d4 := Elements([]perm.Perm{perm.MustParse("(1 2 3 4)", 4), perm.MustParse("(2 4)", 4)})
	d6 := Elements([]perm.Perm{perm.MustParse("(1 2 3 4 5 6)", 6), perm.MustParse("(2 6)(3 5)", 6)})
	a4 := Elements([]perm.Perm{perm.MustParse("(1 2 3)", 4), perm.MustParse("(1 2)(3 4)", 4)})
	cases := []struct {
		name  string
		elems []perm.Perm
		want  []int
	}{
		{"S4", s4, []int{1, 3, 6, 6, 8}},
		{"D4", d4, []int{1, 1, 2, 2, 2}},
		{"D6", d6, []int{1, 1, 2, 2, 3, 3}},
		{"A4", a4, []int{1, 3, 4, 4}},
	}
	for _, c := range cases {
		got := classes(c.elems)
		sum := 0
		for _, s := range got {
			sum += s
			if len(c.elems)%s != 0 {
				t.Errorf("%s: class size %d does not divide %d", c.name, s, len(c.elems))
			}
		}
		if !equal(got, c.want) || sum != len(c.elems) {
			t.Errorf("%s: class sizes %v, want %v", c.name, got, c.want)
		}
		// The probability that two elements commute is (number of classes)/|G|.
		commuting := 0
		for _, x := range c.elems {
			for _, y := range c.elems {
				if perm.Equal(perm.Mul(x, y), perm.Mul(y, x)) {
					commuting++
				}
			}
		}
		if commuting != len(got)*len(c.elems) {
			t.Errorf("%s: %d commuting pairs, want %d", c.name, commuting, len(got)*len(c.elems))
		}
	}
}

func TestCauchyTuples(t *testing.T) {
	// McKay's count for S_3 and p = 3: the triples (a, b, c) with abc = e
	// are 6^2 = 36, and the ones fixed by turning are (x, x, x) with x^3 = e.
	s3 := Elements([]perm.Perm{perm.MustParse("(1 2 3)", 3), perm.MustParse("(1 2)", 3)})
	e := perm.Identity(3)
	tuples, fixed := 0, 0
	for _, a := range s3 {
		for _, b := range s3 {
			for _, c := range s3 {
				if perm.Equal(perm.Mul(a, perm.Mul(b, c)), e) {
					tuples++
					if perm.Equal(a, b) && perm.Equal(b, c) {
						fixed++
					}
				}
			}
		}
	}
	if tuples != 36 || fixed != 3 || (tuples-fixed)%3 != 0 {
		t.Errorf("S_3, p = 3: %d triples, %d fixed", tuples, fixed)
	}
}

func TestCubeDiagonals(t *testing.T) {
	// The vertex (x, y, z) of the unit cube has the number x + 2y + 4z, and
	// the opposite vertex is 7 - v. The four long diagonals are numbered by
	// min(v, 7 - v). Each rotation permutes them, and the 24 rotations give
	// 24 different permutations: the rotations of the cube form S_4.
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
	cube := Elements([]perm.Perm{aboutZ, aboutX})
	diag := func(v int) int { return min(v, 7-v) }
	images := map[string]bool{}
	for _, g := range cube {
		d := make(perm.Perm, 4)
		for v := 0; v < 4; v++ {
			d[v] = diag(g[v])
		}
		if !d.Valid() {
			t.Fatalf("%v does not permute the diagonals", g)
		}
		images[d.Key()] = true
	}
	if len(cube) != 24 || len(images) != 24 {
		t.Errorf("%d rotations give %d permutations of the diagonals, want 24 and 24", len(cube), len(images))
	}
}
