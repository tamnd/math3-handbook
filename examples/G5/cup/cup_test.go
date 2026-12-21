package cup

import (
	"fmt"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G5/surfaces"
)

// torus7 returns the 14 triangles {i, i+1, i+3} and {i, i+2, i+3} modulo 7.
func torus7() [][]int {
	var out [][]int
	for i := 0; i < 7; i++ {
		out = append(out, []int{i, (i + 1) % 7, (i + 3) % 7}, []int{i, (i + 2) % 7, (i + 3) % 7})
	}
	return out
}

// rp2Six returns the 10 triangles of the 6-vertex projective plane.
func rp2Six() [][]int {
	return [][]int{{0, 1, 2}, {0, 2, 3}, {0, 3, 4}, {0, 4, 5}, {0, 1, 5},
		{1, 2, 4}, {2, 3, 5}, {1, 3, 4}, {2, 4, 5}, {1, 3, 5}}
}

// boundary returns the facets of the boundary of the n-simplex.
func boundary(n int) [][]int {
	var out [][]int
	for skip := 0; skip <= n; skip++ {
		var f []int
		for v := 0; v <= n; v++ {
			if v != skip {
				f = append(f, v)
			}
		}
		out = append(out, f)
	}
	return out
}

func word(s string) *Complex { return Polygon(surfaces.MustParse(s)) }

func complexes() map[string]*Complex {
	return map[string]*Complex{
		"torus":         Torus(),
		"rp2":           RP2(),
		"klein":         Klein(),
		"torus7":        FromFacets(torus7()),
		"rp2six":        FromFacets(rp2Six()),
		"S3":            FromFacets(boundary(4)),
		"tetrahedron":   FromFacets([][]int{{0, 1, 2, 3}}),
		"word abAB":     word("abAB"),
		"word aa":       word("aa"),
		"word abaB":     word("abaB"),
		"word abABcdCD": word("abABcdCD"),
		"word aabbcc":   word("aabbcc"),
	}
}

func TestDeltaIdentities(t *testing.T) {
	for name, c := range complexes() {
		if err := c.Check(); err != nil {
			t.Errorf("%s: %v", name, err)
		}
		for n := 2; n <= c.Dim(); n++ {
			for k := 0; k < c.Count(n); k++ {
				x := make([]int, c.Count(n))
				x[k] = 1
				for _, v := range c.Boundary(n-1, c.Boundary(n, x)) {
					if v != 0 {
						t.Fatalf("%s: the boundary of a boundary is not 0", name)
					}
				}
			}
		}
	}
}

func random(n, m int, r *rand.Rand) Cochain {
	x := make(Cochain, n)
	for i := range x {
		x[i] = r.Intn(7) - 3
		if m > 0 {
			x[i] = reduce(x[i], m)
		}
	}
	return x
}

func equal(a, b Cochain, m int) bool {
	for i := range a {
		if reduce(a[i]-b[i], m) != 0 {
			return false
		}
	}
	return true
}

func add(a, b Cochain, s, m int) Cochain {
	out := make(Cochain, len(a))
	for i := range a {
		out[i] = reduce(a[i]+s*b[i], m)
	}
	return out
}

// The Leibniz formula delta(phi cup psi) = delta phi cup psi + (-1)^p phi
// cup delta psi (prop:cup-leibniz), for random cochains.
func TestLeibniz(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for name, c := range complexes() {
		for _, m := range []int{0, 2, 5} {
			for p := 0; p < c.Dim(); p++ {
				for q := 0; p+q < c.Dim(); q++ {
					phi := random(c.Count(p), m, r)
					psi := random(c.Count(q), m, r)
					lhs := c.Coboundary(p+q, c.Cup(p, phi, q, psi, m), m)
					s := 1
					if p%2 == 1 {
						s = -1
					}
					rhs := add(c.Cup(p+1, c.Coboundary(p, phi, m), q, psi, m),
						c.Cup(p, phi, q+1, c.Coboundary(q, psi, m), m), s, m)
					if !equal(lhs, rhs, m) {
						t.Errorf("%s: Leibniz fails for p=%d q=%d m=%d", name, p, q, m)
					}
				}
			}
		}
	}
}

// Associativity and the unit of thm:cup-properties on the cochain level.
func TestAssociativeUnit(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for name, c := range complexes() {
		one := make(Cochain, c.Count(0))
		for i := range one {
			one[i] = 1
		}
		for _, m := range []int{0, 2, 5} {
			for p := 0; p <= c.Dim(); p++ {
				phi := random(c.Count(p), m, r)
				if !equal(c.Cup(0, one, p, phi, m), phi, m) || !equal(c.Cup(p, phi, 0, one, m), phi, m) {
					t.Errorf("%s: 1 is not a unit in degree %d, m=%d", name, p, m)
				}
				for q := 0; p+q <= c.Dim(); q++ {
					for s := 0; p+q+s <= c.Dim(); s++ {
						psi := random(c.Count(q), m, r)
						chi := random(c.Count(s), m, r)
						l := c.Cup(p+q, c.Cup(p, phi, q, psi, m), s, chi, m)
						rr := c.Cup(p, phi, q+s, c.Cup(q, psi, s, chi, m), m)
						if !equal(l, rr, m) {
							t.Errorf("%s: not associative for %d %d %d, m=%d", name, p, q, s, m)
						}
					}
				}
			}
		}
	}
}

// On the torus alpha cup beta generates H^2 and alpha cup alpha = 0.
func TestTorus(t *testing.T) {
	c := Torus()
	alpha := Cochain{1, 0, 1} // a* + c*
	beta := Cochain{0, 1, 1}  // b* + c*
	for _, phi := range []Cochain{alpha, beta} {
		if !equal(c.Coboundary(1, phi, 0), Cochain{0, 0}, 0) {
			t.Fatalf("%v is not a cocycle", phi)
		}
	}
	z, ok := c.FundamentalCycle(2)
	if !ok {
		t.Fatal("no fundamental cycle")
	}
	ab := Eval(c.Cup(1, alpha, 1, beta, 0), z, 0)
	ba := Eval(c.Cup(1, beta, 1, alpha, 0), z, 0)
	if ab != 1 && ab != -1 {
		t.Errorf("alpha cup beta takes %d on the fundamental cycle %v", ab, z)
	}
	if ba != -ab {
		t.Errorf("beta cup alpha takes %d, alpha cup beta %d", ba, ab)
	}
	if !equal(c.Cup(1, alpha, 1, alpha, 0), Cochain{0, 0}, 0) ||
		!equal(c.Cup(1, beta, 1, beta, 0), Cochain{0, 0}, 0) {
		t.Error("alpha cup alpha or beta cup beta is not 0")
	}
	// The same on the 7-vertex torus, with coefficients in Z/3 and Z/2.
	t7 := FromFacets(torus7())
	for _, p := range []int{2, 3} {
		m, err := t7.Table(p)
		if err != nil {
			t.Fatal(err)
		}
		if len(m) != 2 || Rank(m, p) != 2 {
			t.Errorf("torus7 mod %d: table %v", p, m)
		}
		for i := range m {
			for j := range m {
				if reduce(m[i][j]+m[j][i], p) != 0 {
					t.Errorf("torus7 mod %d: table %v is not antisymmetric", p, m)
				}
			}
		}
	}
}

// On RP^2 with Z/2 coefficients alpha cup alpha is not 0.
func TestRP2(t *testing.T) {
	for _, c := range []*Complex{RP2(), FromFacets(rp2Six()), word("aa")} {
		m, err := c.Table(2)
		if err != nil {
			t.Fatal(err)
		}
		if fmt.Sprint(m) != "[[1]]" {
			t.Errorf("RP2 mod 2: table %v, want [[1]]", m)
		}
	}
	alpha := Cochain{1, 0, 1} // a* + c*, the generator of Section 9.3
	sq := RP2().Cup(1, alpha, 1, alpha, 2)
	if fmt.Sprint(sq) != "[0 1]" {
		t.Errorf("alpha cup alpha = %v, want tau* = [0 1]", sq)
	}
}

// On the Klein bottle with Z/2 coefficients the matrix is invertible and
// has a nonzero entry on the diagonal, in each basis.
func TestKlein(t *testing.T) {
	for _, c := range []*Complex{Klein(), word("abaB")} {
		m, err := c.Table(2)
		if err != nil {
			t.Fatal(err)
		}
		if len(m) != 2 || Rank(m, 2) != 2 {
			t.Errorf("Klein mod 2: table %v is not invertible", m)
		}
		if m[0][0] == 0 && m[1][1] == 0 {
			t.Errorf("Klein mod 2: table %v has a zero diagonal", m)
		}
	}
	k := Klein()
	alpha, beta := Cochain{1, 0, 1}, Cochain{0, 1, 1}
	got := fmt.Sprint(k.Cup(1, alpha, 1, alpha, 2), k.Cup(1, alpha, 1, beta, 2),
		k.Cup(1, beta, 1, alpha, 2), k.Cup(1, beta, 1, beta, 2))
	if got != "[0 0] [1 0] [0 1] [1 0]" {
		t.Errorf("Klein products %s", got)
	}
}

// The surface of genus 2: the letter cocycles give the symplectic matrix on
// the fundamental cycle, and modulo 2 the diagonal is 0.
func TestGenusTwo(t *testing.T) {
	w := surfaces.MustParse("abABcdCD")
	c := Polygon(w)
	z, ok := c.FundamentalCycle(2)
	if !ok {
		t.Fatal("no fundamental cycle")
	}
	var phi []Cochain
	for e := 0; e < Letters(w); e++ {
		f, err := LetterCocycle(w, e)
		if err != nil {
			t.Fatal(err)
		}
		phi = append(phi, f)
	}
	s := Eval(c.Cup(1, phi[0], 1, phi[1], 0), z, 0)
	want := [4][4]int{{0, s, 0, 0}, {-s, 0, 0, 0}, {0, 0, 0, s}, {0, 0, -s, 0}}
	for i := 0; i < 4; i++ {
		for j := 0; j < 4; j++ {
			if got := Eval(c.Cup(1, phi[i], 1, phi[j], 0), z, 0); got != want[i][j] {
				t.Errorf("genus 2: entry (%d, %d) is %d, want %d", i, j, got, want[i][j])
			}
		}
	}
	if s != 1 && s != -1 {
		t.Errorf("genus 2: a cup b takes %d", s)
	}
	m, err := c.Table(2)
	if err != nil {
		t.Fatal(err)
	}
	if Rank(m, 2) != 4 {
		t.Errorf("genus 2 mod 2: rank of %v", m)
	}
	for i := range m {
		if m[i][i] != 0 {
			t.Errorf("genus 2 mod 2: diagonal of %v", m)
		}
	}
}

// The surface N_3 = aabbcc: the cup form modulo 2 is nondegenerate.
func TestN3(t *testing.T) {
	m, err := word("aabbcc").Table(2)
	if err != nil {
		t.Fatal(err)
	}
	if len(m) != 3 || Rank(m, 2) != 3 {
		t.Errorf("N3 mod 2: table %v", m)
	}
}

// The groups of the running spaces, and an error when H^2 is not a line.
func TestGroups(t *testing.T) {
	cases := []struct {
		name string
		c    *Complex
		p    int
		want string
	}{
		{"torus mod 2", Torus(), 2, "1 2 1"},
		{"rp2 mod 2", RP2(), 2, "1 1 1"},
		{"rp2 mod 3", RP2(), 3, "1 0 0"},
		{"klein mod 2", Klein(), 2, "1 2 1"},
		{"klein mod 3", Klein(), 3, "1 1 0"},
		{"S2 mod 5", FromFacets(boundary(3)), 5, "1 0 1"},
		{"genus 2 mod 3", word("abABcdCD"), 3, "1 4 1"},
		{"wedge mod 2", FromFacets([][]int{{0, 1}, {1, 2}, {0, 2}, {0, 3}, {3, 4}, {0, 4}}), 2, "1 2 0"},
	}
	for _, tc := range cases {
		var dims []int
		for n := 0; n <= 2; n++ {
			dims = append(dims, len(tc.c.Cohomology(n, tc.p).Basis))
		}
		got := fmt.Sprint(dims[0], dims[1], dims[2])
		if got != tc.want {
			t.Errorf("%s: dimensions %s, want %s", tc.name, got, tc.want)
		}
	}
	if _, err := FromFacets(boundary(3)).Table(2); err != nil {
		t.Errorf("S2: %v", err)
	}
	wedge := FromFacets([][]int{{0, 1}, {1, 2}, {0, 2}, {0, 3}, {3, 4}, {0, 4}})
	if _, err := wedge.Table(2); err == nil {
		t.Error("wedge of circles: Table should fail, H^2 = 0")
	}
}

func ExampleComplex_Table() {
	for _, c := range []struct {
		name string
		c    *Complex
		p    int
	}{{"torus mod 3", Torus(), 3}, {"RP2 mod 2", RP2(), 2}, {"Klein mod 2", Klein(), 2}} {
		m, _ := c.c.Table(c.p)
		fmt.Println(c.name, m)
	}
	// Output:
	// torus mod 3 [[0 2] [1 0]]
	// RP2 mod 2 [[1]]
	// Klein mod 2 [[1 1] [1 0]]
}
