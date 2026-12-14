package rref

import (
	"math"
	"testing"
)

func near(u, v []float64) bool {
	if len(u) != len(v) {
		return false
	}
	for i := range u {
		if math.Abs(u[i]-v[i]) > 1e-9 {
			return false
		}
	}
	return true
}

func TestPivotColumns(t *testing.T) {
	pivots, basis := PivotColumns(freeExample, 1e-12)
	if len(pivots) != 2 || pivots[0] != 0 || pivots[1] != 2 {
		t.Fatalf("pivot columns %v, want [0 2]", pivots)
	}
	if !near(basis[0], []float64{1, 2, 1}) || !near(basis[1], []float64{0, 1, 2}) {
		t.Fatalf("basis %v", basis)
	}
}

func TestExtend(t *testing.T) {
	vs := [][]float64{{1, 1, 0}, {0, 1, 1}}
	b := Extend(vs, 3, 1e-12)
	if len(b) != 3 || !near(b[0], vs[0]) || !near(b[1], vs[1]) || !near(b[2], []float64{1, 0, 0}) {
		t.Fatalf("extended basis %v", b)
	}
}

func TestFourSubspaces(t *testing.T) {
	s := FourSubspaces(freeExample, 1e-12)
	if len(s.Column) != 2 || len(s.Row) != 2 || len(s.Null) != 2 || len(s.LeftNull) != 1 {
		t.Fatalf("dimensions %d %d %d %d, want 2 2 2 1", len(s.Column), len(s.Row), len(s.Null), len(s.LeftNull))
	}
	if !near(s.Row[0], []float64{1, 3, 0, 2}) || !near(s.Row[1], []float64{0, 0, 1, 3}) {
		t.Fatalf("row space basis %v", s.Row)
	}
	if !near(s.Null[0], []float64{-3, 1, 0, 0}) || !near(s.Null[1], []float64{-2, 0, -3, 1}) {
		t.Fatalf("null space basis %v", s.Null)
	}
	y := s.LeftNull[0] // y^T A = 0, and y is a multiple of (3, -2, 1)
	for j := 0; j < 4; j++ {
		sum := 0.0
		for i := 0; i < 3; i++ {
			sum += y[i] * freeExample[i][j]
		}
		if math.Abs(sum) > 1e-9 {
			t.Fatalf("y^T A has entry %v in column %d", sum, j)
		}
	}
	if math.Abs(y[0]*(-2)-y[1]*3) > 1e-9 || math.Abs(y[2]*3-y[0]) > 1e-9 {
		t.Fatalf("left null vector %v is not a multiple of (3, -2, 1)", y)
	}
}
