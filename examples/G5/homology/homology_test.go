package homology

import (
	"fmt"
	"math/big"
	"testing"
)

func groups(gs []Group) string { return fmt.Sprint(gs) }

func factors(fs []*big.Int) string { return fmt.Sprint(fs) }

func check(t *testing.T, name string, facets [][]int, wantCounts []int, want string) {
	t.Helper()
	c := Boundary(facets)
	if got := fmt.Sprint(c.Counts()); got != fmt.Sprint(wantCounts) {
		t.Fatalf("%s: counts %s, want %v", name, got, wantCounts)
	}
	for n := 2; n < len(c.D); n++ {
		p := Mul(c.D[n-1], c.D[n])
		for _, row := range p {
			for _, x := range row {
				if x != 0 {
					t.Fatalf("%s: D_%d D_%d is not 0", name, n-1, n)
				}
			}
		}
	}
	h := Homology(c.Counts(), c.D)
	if got := groups(h); got != want {
		t.Errorf("%s: homology %s, want %s", name, got, want)
	}
	sum := 0
	for n, g := range h {
		if n%2 == 0 {
			sum += g.Rank
		} else {
			sum -= g.Rank
		}
	}
	if sum != Euler(c.Counts()) {
		t.Errorf("%s: alternating sum of Betti numbers %d, Euler %d", name, sum, Euler(c.Counts()))
	}
}

func TestTriangulations(t *testing.T) {
	check(t, "triangle boundary", [][]int{{0, 1}, {0, 2}, {1, 2}}, []int{3, 3}, "[Z Z]")
	check(t, "triangle", [][]int{{0, 1, 2}}, []int{3, 3, 1}, "[Z 0 0]")
	check(t, "tetrahedron boundary", SphereBoundary(3), []int{4, 6, 4}, "[Z 0 Z]")
	check(t, "4-simplex boundary", SphereBoundary(4), []int{5, 10, 10, 5}, "[Z 0 0 Z]")
	check(t, "7-vertex torus", Torus7(), []int{7, 21, 14}, "[Z Z^2 Z]")
	check(t, "6-vertex RP2", RP2Six(), []int{6, 15, 10}, "[Z Z/2 0]")
	check(t, "torus minus a triangle", Torus7()[1:], []int{7, 21, 13}, "[Z Z^2 0]")
	check(t, "three points", [][]int{{0}, {1}, {2}}, []int{3}, "[Z^3]")
	check(t, "theta graph", [][]int{{0, 1}, {0, 2}, {1, 3}, {2, 3}, {0, 3}}, []int{4, 5}, "[Z Z^2]")
}

func TestRanks(t *testing.T) {
	c := Boundary(Torus7())
	if r := len(SNF(c.D[1])); r != 6 {
		t.Errorf("r_1 of the torus is %d, want 6", r)
	}
	if r := len(SNF(c.D[2])); r != 13 {
		t.Errorf("r_2 of the torus is %d, want 13", r)
	}
	p := Boundary(RP2Six())
	if got := factors(SNF(p.D[2])); got != "[1 1 1 1 1 1 1 1 1 2]" {
		t.Errorf("invariant factors of D_2 of RP2: %s", got)
	}
}

func TestSNF(t *testing.T) {
	cases := []struct {
		m    Matrix
		want string
	}{
		{Matrix{{2}}, "[2]"},
		{Matrix{{0, 0}, {0, 0}}, "[]"},
		{Matrix{{2, 0}, {0, 3}}, "[1 6]"},
		{Matrix{{4, 6}, {6, 9}}, "[1]"},
		{Matrix{{-1, 1}, {1, 1}}, "[1 2]"},
		{Matrix{{2, 4, 4}, {-6, 6, 12}, {10, -4, -16}}, "[2 6 12]"},
		{Matrix{{-1, -1, 0}, {1, 0, -1}, {0, 1, 1}}, "[1 1]"},
	}
	for _, c := range cases {
		if got := factors(SNF(c.m)); got != c.want {
			t.Errorf("SNF(%v) = %s, want %s", c.m, got, c.want)
		}
	}
}

// The Delta complexes of prop:shom-torus, prop:shom-rp2 and prop:shom-klein,
// given by their boundary matrices in the bases (v), (a, b, c), (sigma, tau).
func TestDeltaSurfaces(t *testing.T) {
	cases := []struct {
		name   string
		counts []int
		d1, d2 Matrix
		want   string
	}{
		{"torus", []int{1, 3, 2}, Matrix{{0, 0, 0}}, Matrix{{1, 1}, {1, 1}, {-1, -1}}, "[Z Z^2 Z]"},
		{"RP2", []int{2, 3, 2}, Matrix{{-1, -1, 0}, {1, 1, 0}}, Matrix{{-1, 1}, {1, -1}, {1, 1}}, "[Z Z/2 0]"},
		{"Klein", []int{1, 3, 2}, Matrix{{0, 0, 0}}, Matrix{{-1, 1}, {1, 1}, {1, -1}}, "[Z Z + Z/2 0]"},
	}
	for _, c := range cases {
		for _, row := range Mul(c.d1, c.d2) {
			for _, x := range row {
				if x != 0 {
					t.Fatalf("%s: d1 d2 is not 0", c.name)
				}
			}
		}
		if got := groups(Homology(c.counts, []Matrix{nil, c.d1, c.d2})); got != c.want {
			t.Errorf("%s: %s, want %s", c.name, got, c.want)
		}
	}
}

func ExampleHomology() {
	c := Boundary(Torus7())
	fmt.Println(c.Counts(), Homology(c.Counts(), c.D))
	p := Boundary(RP2Six())
	fmt.Println(p.Counts(), Homology(p.Counts(), p.D))
	s := Boundary(SphereBoundary(4))
	fmt.Println(s.Counts(), Homology(s.Counts(), s.D))
	// Output:
	// [7 21 14] [Z Z^2 Z]
	// [6 15 10] [Z Z/2 0]
	// [5 10 10 5] [Z 0 0 Z]
}

func ExampleSNF() {
	fmt.Println(SNF(Matrix{{2, 4, 4}, {-6, 6, 12}, {10, -4, -16}}))
	// Output: [2 6 12]
}
