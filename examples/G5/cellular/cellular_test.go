package cellular

import (
	"fmt"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G5/surfaces"
)

func check(t *testing.T, name string, c Complex, want string) {
	t.Helper()
	if !c.DD() {
		t.Fatalf("%s: the boundary of a boundary is not 0", name)
	}
	h := c.Homology()
	if got := fmt.Sprint(h); got != want {
		t.Errorf("%s: homology %s, want %s", name, got, want)
	}
	if a, b := EulerCells(c.Counts), EulerBetti(h); a != b {
		t.Errorf("%s: chi from cells %d, from Betti numbers %d", name, a, b)
	}
}

func TestProjective(t *testing.T) {
	check(t, "RP5", RPn(5), "[Z Z/2 0 Z/2 0 Z]")
	check(t, "RP4", RPn(4), "[Z Z/2 0 Z/2 0]")
	check(t, "RP3", RPn(3), "[Z Z/2 0 Z]")
	check(t, "CP3", CPn(3), "[Z 0 Z 0 Z 0 Z]")
	check(t, "lens m=5 n=2", Lens(5, 2), "[Z Z/5 0 Z]")
	check(t, "lens m=3 n=3", Lens(3, 3), "[Z Z/3 0 Z/3 0 Z]")
	for n := 0; n <= 10; n++ {
		want := 1 - n%2
		if got := EulerCells(RPn(n).Counts); got != want {
			t.Errorf("chi(RP%d) = %d, want %d", n, got, want)
		}
		if got := EulerCells(CPn(n).Counts); got != n+1 {
			t.Errorf("chi(CP%d) = %d, want %d", n, got, n+1)
		}
	}
}

func TestSurfaces(t *testing.T) {
	check(t, "S2", Word(surfaces.MustParse("aA")), "[Z 0 Z]")
	check(t, "T2", Word(surfaces.MustParse("abAB")), "[Z Z^2 Z]")
	check(t, "M2", Word(surfaces.MustParse("abABcdCD")), "[Z Z^4 Z]")
	check(t, "M3", Word(surfaces.MustParse("abABcdCDefEF")), "[Z Z^6 Z]")
	check(t, "RP2", Word(surfaces.MustParse("aa")), "[Z Z/2 0]")
	check(t, "K", Word(surfaces.MustParse("abaB")), "[Z Z + Z/2 0]")
	check(t, "N3", Word(surfaces.MustParse("aabbcc")), "[Z Z^2 + Z/2 0]")
}

func TestProducts(t *testing.T) {
	check(t, "S2xS1", Product(Sphere(2), Sphere(1)), "[Z Z Z Z]")
	check(t, "S2xS2", Product(Sphere(2), Sphere(2)), "[Z 0 Z^2 0 Z]")
	check(t, "T3", Torus(3), "[Z Z^3 Z^3 Z]")
	check(t, "T4", Torus(4), "[Z Z^4 Z^6 Z^4 Z]")
	check(t, "RP2xS1", Product(RPn(2), Sphere(1)), "[Z Z + Z/2 Z/2 0]")
	check(t, "RP2xRP2", Product(RPn(2), RPn(2)), "[Z Z/2 + Z/2 Z/2 Z/2 0]")
}

func TestPolyhedra(t *testing.T) {
	for _, p := range []struct {
		name    string
		v, e, f int
	}{
		{"tetrahedron", 4, 6, 4}, {"cube", 8, 12, 6}, {"octahedron", 6, 12, 8},
		{"dodecahedron", 20, 30, 12}, {"icosahedron", 12, 30, 20},
	} {
		if got := EulerCells([]int{p.v, p.e, p.f}); got != 2 {
			t.Errorf("%s: V - E + F = %d", p.name, got)
		}
	}
	// The boundary of the 4-cube, the tesseract, has f = (16, 32, 24, 8).
	if got := EulerCells([]int{16, 32, 24, 8}); got != 0 {
		t.Errorf("boundary of the 4-cube: %d", got)
	}
}

// Example prints the cellular homology of RP^n and CP^n for n up to 10, the
// table of the compute exercise.
func Example() {
	for n := 1; n <= 10; n++ {
		fmt.Printf("RP%d %v chi %d\n", n, RPn(n).Homology(), EulerCells(RPn(n).Counts))
	}
	for n := 1; n <= 3; n++ {
		fmt.Printf("CP%d %v chi %d\n", n, CPn(n).Homology(), EulerCells(CPn(n).Counts))
	}
	// Output:
	// RP1 [Z Z] chi 0
	// RP2 [Z Z/2 0] chi 1
	// RP3 [Z Z/2 0 Z] chi 0
	// RP4 [Z Z/2 0 Z/2 0] chi 1
	// RP5 [Z Z/2 0 Z/2 0 Z] chi 0
	// RP6 [Z Z/2 0 Z/2 0 Z/2 0] chi 1
	// RP7 [Z Z/2 0 Z/2 0 Z/2 0 Z] chi 0
	// RP8 [Z Z/2 0 Z/2 0 Z/2 0 Z/2 0] chi 1
	// RP9 [Z Z/2 0 Z/2 0 Z/2 0 Z/2 0 Z] chi 0
	// RP10 [Z Z/2 0 Z/2 0 Z/2 0 Z/2 0 Z/2 0] chi 1
	// CP1 [Z 0 Z] chi 2
	// CP2 [Z 0 Z 0 Z] chi 3
	// CP3 [Z 0 Z 0 Z 0 Z] chi 4
}
