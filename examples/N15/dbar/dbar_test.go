package dbar

import (
	"math"
	"math/big"
	"testing"
)

func mono(a, b int) Poly { return Poly{{a, b}: big.NewRat(1, 1)} }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s is %v, want %v", name, got, want)
	}
}

// All numbers are integrals divided by π.
func TestLeast(t *testing.T) {
	for _, c := range []struct {
		name        string
		f           Poly
		mu          Moment
		left, right string
	}{
		{"1 on the plane", mono(0, 0), Plane, "1", "1"},
		{"z̄ on the plane", mono(0, 1), Plane, "1/2", "1"},
		{"z̄³ on the plane", mono(0, 3), Plane, "3/2", "6"},
		{"z on the plane", mono(1, 0), Plane, "1", "1"},
		{"z³ on the plane", mono(3, 0), Plane, "6", "6"},
		{"1 on the disc", mono(0, 0), Disc, "1/2", "1"},
		{"z on the disc", mono(1, 0), Disc, "1/12", "1/2"},
	} {
		u := Least(c.f, c.mu)
		if got := Norm2(u, c.mu).RatString(); got != c.left {
			t.Errorf("%s: |u|² is %s, want %s", c.name, got, c.left)
		}
		if got := Norm2(c.f, c.mu).RatString(); got != c.right {
			t.Errorf("%s: |f|² is %s, want %s", c.name, got, c.right)
		}
	}
}

// The least solution for z³ on the plane is z³z̄ - 3z².
func TestProjection(t *testing.T) {
	u := Least(mono(3, 0), Plane)
	if len(u) != 2 || u[[2]int{3, 1}].RatString() != "1" || u[[2]int{2, 0}].RatString() != "-3" {
		t.Errorf("the solution is %v", u)
	}
}

func TestBound(t *testing.T) {
	b := BestT()
	near(t, "the best t", b, 1.594, 5e-4)
	near(t, "the bound", Bound(b), 4.851, 5e-4)
	near(t, "the least value", math.Pi/2, 1.571, 5e-4)
	if Bound(b-0.01) <= Bound(b) || Bound(b+0.01) <= Bound(b) {
		t.Error("the bound is not least at the best t")
	}
}

func TestQuotient(t *testing.T) {
	for m, want := range []float64{0.5, 0.689576, 0.691656, 0.691660, 0.691660} {
		near(t, "the quotient", Quotient(m), want, 1e-6)
	}
}
