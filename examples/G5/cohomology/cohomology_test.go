package cohomology

import (
	"fmt"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G5/homology"
)

func str(gs []homology.Group) string { return fmt.Sprint(gs) }

// TestPlanGroups checks the groups that the plan of the chapter names: RP^2
// has H^* = Z, 0, Z/2 with Z and Z/2, Z/2, Z/2 with Z/2, and the Klein bottle
// has H^* = Z, Z, Z/2.
func TestPlanGroups(t *testing.T) {
	if got := str(RP2().Cohomology()); got != "[Z 0 Z/2]" {
		t.Errorf("H^*(RP2; Z) = %s", got)
	}
	if got := fmt.Sprint(RP2().CohomologyModP(2)); got != "[1 1 1]" {
		t.Errorf("dim H^*(RP2; Z/2) = %s", got)
	}
	if got := str(UCT(RP2().Homology(), Cyclic(2))); got != "[Z/2 Z/2 Z/2]" {
		t.Errorf("UCT for RP2 with Z/2: %s", got)
	}
	if got := str(Klein().Cohomology()); got != "[Z Z Z/2]" {
		t.Errorf("H^*(K; Z) = %s", got)
	}
	if got := fmt.Sprint(Klein().CohomologyModP(2)); got != "[1 2 1]" {
		t.Errorf("dim H^*(K; Z/2) = %s", got)
	}
	if got := str(UCTHomology(RP2().Homology(), Cyclic(2))); got != "[Z/2 Z/2 Z/2]" {
		t.Errorf("H_*(RP2; Z/2) = %s", got)
	}
}

// TestTwoMethods checks that the cochain computation and the universal
// coefficient theorem agree on the complexes of Section 6.3 and on the other
// running spaces, with Z and with Z/2, Z/3 and Z/5.
func TestTwoMethods(t *testing.T) {
	cs := append(Running(), RPn(5), RPn(6), Lens(4), Lens(5))
	for _, c := range cs {
		for n := 2; n < len(c.D); n++ {
			for _, row := range homology.Mul(c.D[n-1], c.D[n]) {
				for _, x := range row {
					if x != 0 {
						t.Fatalf("%s: d_%d d_%d is not 0", c.Name, n-1, n)
					}
				}
			}
		}
		h := c.Homology()
		if got, want := str(c.Cohomology()), str(UCT(h, Z())); got != want {
			t.Errorf("%s: cochains give %s, the UCT gives %s", c.Name, got, want)
		}
		for _, p := range []int{2, 3, 5} {
			uct := UCT(h, Cyclic(p))
			dims := c.CohomologyModP(p)
			for n, g := range uct {
				if g.Rank != 0 || len(g.Torsion) != dims[n] {
					t.Errorf("%s: H^%d with Z/%d is %v by the UCT, dimension %d by cochains", c.Name, n, p, g, dims[n])
				}
			}
		}
	}
}

// TestDeltaSquared checks that consecutive coboundary matrices multiply to 0, on the running
// spaces, on the projective spaces RP^1 to RP^6 and on the cellular complexes of the lens spaces
// L(m, r) with 2 <= m <= 7.
func TestDeltaSquared(t *testing.T) {
	spaces := Running()
	for n := 1; n <= 6; n++ {
		spaces = append(spaces, RPn(n))
	}
	for m := 2; m <= 7; m++ {
		spaces = append(spaces, Lens(m))
	}
	for _, c := range spaces {
		delta := c.Coboundary()
		for n := 1; n < len(delta); n++ {
			for _, row := range homology.Mul(delta[n], delta[n-1]) {
				for _, x := range row {
					if x != 0 {
						t.Fatalf("%s: delta^%d delta^%d is not 0", c.Name, n, n-1)
					}
				}
			}
		}
	}
}

// TestRunning lists the integral cohomology of the running spaces.
func TestRunning(t *testing.T) {
	want := map[string]string{
		"torus":  "[Z Z^2 Z]",
		"RP2":    "[Z 0 Z/2]",
		"Klein":  "[Z Z Z/2]",
		"S1vS1":  "[Z Z^2]",
		"torus7": "[Z Z^2 Z]",
		"RP2six": "[Z 0 Z/2]",
		"S2":     "[Z 0 Z]",
		"S3":     "[Z 0 0 Z]",
	}
	for _, c := range Running() {
		if got := str(c.Cohomology()); got != want[c.Name] {
			t.Errorf("%s: %s, want %s", c.Name, got, want[c.Name])
		}
	}
}

// TestProjective checks prop:coh-rpn for n <= 6: H^k(RP^n; Z) is Z for k = 0,
// Z/2 for even k with 0 < k <= n, Z for k = n odd, and 0 otherwise; with
// Z/2 each group is Z/2.
func TestProjective(t *testing.T) {
	for n := 1; n <= 6; n++ {
		got := RPn(n).Cohomology()
		for k, g := range got {
			want := "0"
			switch {
			case k == 0:
				want = "Z"
			case k == n && n%2 == 1:
				want = "Z"
			case k%2 == 0:
				want = "Z/2"
			}
			if g.String() != want {
				t.Errorf("H^%d(RP^%d) = %s, want %s", k, n, g, want)
			}
		}
		for k, d := range RPn(n).CohomologyModP(2) {
			if d != 1 {
				t.Errorf("H^%d(RP^%d; Z/2) has dimension %d", k, n, d)
			}
		}
	}
}

// TestLens checks H^*(L(m, r)) = Z, 0, Z/m, Z.
func TestLens(t *testing.T) {
	for m := 2; m <= 7; m++ {
		want := fmt.Sprintf("[Z 0 Z/%d Z]", m)
		if got := str(Lens(m).Cohomology()); got != want {
			t.Errorf("L(%d, r): %s, want %s", m, got, want)
		}
	}
}

// TestCyclic checks the table of fig:coh-ext-table: Ext(Z/m, Z/n) and
// Tor(Z/m, Z/n) are Z/d with d = gcd(m, n), and prop:coh-ext-cyclic and
// prop:coh-tor-cyclic for G = Z and G = Z/n.
func TestCyclic(t *testing.T) {
	for m := 1; m <= 6; m++ {
		for n := 1; n <= 6; n++ {
			d := int(gcd(int64(m), int64(n)))
			want := Cyclic(d).String()
			for name, f := range map[string]func(a, b homology.Group) homology.Group{
				"Ext": Ext, "Tor": Tor, "Hom": Hom, "Tensor": Tensor} {
				if got := f(Cyclic(m), Cyclic(n)).String(); got != want {
					t.Errorf("%s(Z/%d, Z/%d) = %s, want %s", name, m, n, got, want)
				}
			}
		}
		if got := Ext(Cyclic(m), Z()).String(); got != Cyclic(m).String() {
			t.Errorf("Ext(Z/%d, Z) = %s", m, got)
		}
		if got := Hom(Cyclic(m), Z()).String(); got != "0" {
			t.Errorf("Hom(Z/%d, Z) = %s", m, got)
		}
		if got := Tor(Cyclic(m), Z()).String(); got != "0" {
			t.Errorf("Tor(Z/%d, Z) = %s", m, got)
		}
	}
	if got := Tensor(Cyclic(2), Cyclic(3)).String(); got != "0" {
		t.Errorf("Z/2 (x) Z/3 = %s", got)
	}
}

// TestPresented checks Ext(A, Z) from a presentation matrix against the
// torsion of A, for the groups of the compute exercise.
func TestPresented(t *testing.T) {
	cases := []struct {
		m          homology.Matrix
		rows, cols int
		a, ext     string
	}{
		{homology.Matrix{{2, 4}, {6, 8}}, 2, 2, "Z/2 + Z/4", "Z/2 + Z/4"},
		{homology.Matrix{{2, 0}, {0, 3}, {0, 0}}, 3, 2, "Z + Z/6", "Z/6"},
		{homology.Matrix{{3, 0}, {0, 0}, {0, 5}}, 3, 2, "Z + Z/15", "Z/15"},
	}
	for _, c := range cases {
		if got := Coker(c.m, c.rows, c.cols).String(); got != c.a {
			t.Errorf("coker %v = %s, want %s", c.m, got, c.a)
		}
		if got := ExtZ(c.m, c.rows, c.cols).String(); got != c.ext {
			t.Errorf("Ext(coker %v, Z) = %s, want %s", c.m, got, c.ext)
		}
	}
}

func ExampleComplex_Cohomology() {
	for _, c := range []Complex{Torus(), RP2(), Klein()} {
		fmt.Println(c.Name, c.Homology(), c.Cohomology(), UCT(c.Homology(), Z()))
	}
	// Output:
	// torus [Z Z^2 Z] [Z Z^2 Z] [Z Z^2 Z]
	// RP2 [Z Z/2 0] [Z 0 Z/2] [Z 0 Z/2]
	// Klein [Z Z + Z/2 0] [Z Z Z/2] [Z Z Z/2]
}

func ExampleUCT() {
	fmt.Println(UCT(RPn(6).Homology(), Z()))
	fmt.Println(UCT(RPn(6).Homology(), Cyclic(2)))
	// Output:
	// [Z 0 Z/2 0 Z/2 0 Z/2]
	// [Z/2 Z/2 Z/2 Z/2 Z/2 Z/2 Z/2]
}
