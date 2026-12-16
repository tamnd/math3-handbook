package incidence

import "testing"

// The three models of Section 1.2.
var (
	three = Structure{N: 3, Lines: [][]int{{0, 1}, {0, 2}, {1, 2}}}
	four  = Structure{N: 4, Lines: [][]int{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}}}
	fano  = Structure{N: 7, Lines: [][]int{
		{0, 1, 4}, {0, 2, 5}, {0, 3, 6}, {1, 2, 6}, {2, 3, 4}, {1, 3, 5}, {4, 5, 6}}}
)

func TestModels(t *testing.T) {
	for name, s := range map[string]Structure{"three": three, "four": four, "fano": fano} {
		if err := s.CheckAxioms(); err != nil {
			t.Errorf("%s: %v", name, err)
		}
	}
	if three.HasParallelProperty() {
		t.Error("three: the parallel property holds")
	}
	if !four.HasParallelProperty() {
		t.Error("four: the parallel property fails")
	}
	if fano.HasParallelProperty() {
		t.Error("fano: the parallel property holds")
	}
	// In the Fano plane each point off a line has no parallel to it.
	for l := range fano.Lines {
		for p := 0; p < 7; p++ {
			if fano.on()[l][p] {
				continue
			}
			if k := fano.Parallels(l, p); k != 0 {
				t.Errorf("fano: line %d, point %d has %d parallels", l, p, k)
			}
		}
	}
}

func TestFailures(t *testing.T) {
	// Two lines through the points 0 and 1.
	twice := Structure{N: 3, Lines: [][]int{{0, 1}, {0, 1, 2}, {1, 2}}}
	if twice.CheckAxioms() == nil {
		t.Error("twice: no failure found")
	}
	// All points on one line.
	flat := Structure{N: 3, Lines: [][]int{{0, 1, 2}}}
	if flat.CheckAxioms() == nil {
		t.Error("flat: no failure found")
	}
}

func TestAffinePlanes(t *testing.T) {
	fields := []Field{PrimeField(2), PrimeField(3), Four(), PrimeField(5), PrimeField(7)}
	for _, f := range fields {
		q := f.Q
		s := AffinePlane(f)
		if err := s.CheckAxioms(); err != nil {
			t.Errorf("q = %d: %v", q, err)
		}
		if !s.HasParallelProperty() {
			t.Errorf("q = %d: the parallel property fails", q)
		}
		if s.N != q*q || len(s.Lines) != q*q+q {
			t.Errorf("q = %d: %d points and %d lines", q, s.N, len(s.Lines))
		}
		for i, l := range s.Lines {
			if len(l) != q {
				t.Errorf("q = %d: line %d has %d points", q, i, len(l))
			}
		}
	}
}

func TestFourIsAField(t *testing.T) {
	f := Four()
	for a := 1; a < 4; a++ {
		inv := 0
		for b := 1; b < 4; b++ {
			if f.Mul[a][b] == 1 {
				inv++
			}
		}
		if inv != 1 {
			t.Errorf("%d has %d inverses", a, inv)
		}
		for b := 0; b < 4; b++ {
			for c := 0; c < 4; c++ {
				if f.Mul[a][f.Add[b][c]] != f.Add[f.Mul[a][b]][f.Mul[a][c]] {
					t.Errorf("distributive law fails at %d, %d, %d", a, b, c)
				}
				if f.Mul[a][f.Mul[b][c]] != f.Mul[f.Mul[a][b]][c] {
					t.Errorf("associative law fails at %d, %d, %d", a, b, c)
				}
			}
		}
	}
}
