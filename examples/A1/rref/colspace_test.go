package rref

import "testing"

// The matrix of Section 2.3 with the pivot columns 1 and 3.
var freeExample = Matrix{{1, 3, 0, 2}, {2, 6, 1, 7}, {1, 3, 2, 8}}

func TestInColumnSpace(t *testing.T) {
	ok, x := InColumnSpace(freeExample, []float64{1, 3, 3}, 1e-12)
	if !ok {
		t.Fatal("b = a_1 + a_3 is in the column space")
	}
	for i, row := range freeExample {
		s := 0.0
		for j := range row {
			s += row[j] * x[j]
		}
		if d := s - []float64{1, 3, 3}[i]; d > 1e-12 || d < -1e-12 {
			t.Fatalf("a x = %v at row %d", s, i)
		}
	}
	if ok, _ := InColumnSpace(freeExample, []float64{1, 0, 0}, 1e-12); ok {
		t.Fatal("(1, 0, 0) is not in the column space")
	}
}

func TestInColumnSpaceZero(t *testing.T) {
	ok, x := InColumnSpace(freeExample, []float64{0, 0, 0}, 1e-12)
	if !ok || len(x) != 4 {
		t.Fatal("0 is in every column space")
	}
}
