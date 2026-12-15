package gershgorin

import (
	"math"
	"math/cmplx"
	"testing"
)

func real2(rows [][]float64) [][]complex128 {
	out := make([][]complex128, len(rows))
	for i, r := range rows {
		out[i] = make([]complex128, len(r))
		for j, x := range r {
			out[i][j] = complex(x, 0)
		}
	}
	return out
}

func TestDiscsAndGroups(t *testing.T) {
	// The matrix of the example of Section 13.4.
	a := real2([][]float64{{10, 1, 0.5}, {0.5, 8, 1}, {1, 1, 2}})
	discs, err := Discs(a)
	if err != nil {
		t.Fatal(err)
	}
	want := []Disc{{10, 1.5}, {8, 1.5}, {2, 2}}
	for i := range want {
		if discs[i].Center != want[i].Center || math.Abs(discs[i].Radius-want[i].Radius) > 1e-12 {
			t.Fatalf("disc %d = %v, want %v", i, discs[i], want[i])
		}
	}
	g := Groups(discs)
	if len(g) != 2 || g[0].Count != 2 || g[1].Count != 1 || g[1].Rows[0] != 2 {
		t.Fatalf("groups = %v", g)
	}
}

func TestEigenvaluesInDiscs(t *testing.T) {
	// A 2 by 2 matrix with known eigenvalues 1 and 3: [[2, 1], [1, 2]].
	a := real2([][]float64{{2, 1}, {1, 2}})
	discs, _ := Discs(a)
	for _, z := range []complex128{1, 3} {
		if !InUnion(discs, z) {
			t.Fatalf("eigenvalue %v outside the discs", z)
		}
	}
	// A rotation by 90 degrees has the eigenvalues i and -i.
	r := real2([][]float64{{0, -1}, {1, 0}})
	discs, _ = Discs(r)
	for _, z := range []complex128{1i, -1i} {
		if !InUnion(discs, z) {
			t.Fatalf("eigenvalue %v outside the discs", z)
		}
	}
	if InUnion(discs, 2) {
		t.Fatal("2 should be outside")
	}
}

func TestColumnsAndScale(t *testing.T) {
	a := real2([][]float64{{1, 4}, {0.01, 5}})
	cd, _ := ColumnDiscs(a)
	if math.Abs(cd[0].Radius-0.01) > 1e-15 || math.Abs(cd[1].Radius-4) > 1e-15 {
		t.Fatalf("column discs %v", cd)
	}
	s, _ := Scale(a, []float64{1, 0.1})
	sd, _ := Discs(s)
	if math.Abs(sd[0].Radius-0.4) > 1e-12 || math.Abs(sd[1].Radius-0.1) > 1e-12 {
		t.Fatalf("scaled discs %v", sd)
	}
	if len(Groups(sd)) != 2 {
		t.Fatal("scaling should separate the discs")
	}
	if cmplx.Abs(s[0][0]-1) > 0 {
		t.Fatal("diagonal changed")
	}
	if _, err := Discs([][]complex128{{1, 2}}); err != ErrShape {
		t.Fatal("want ErrShape")
	}
}
