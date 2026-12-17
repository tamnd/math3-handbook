package mesh

import (
	"math"
	"testing"
)

func TestSlabGenus(t *testing.T) {
	// The boundary of the slab with g holes is closed, has chi = 2 - 2g, and its defects add up to 2 pi chi.
	for g := 0; g <= 3; g++ {
		m := Slab(g)
		if !m.Closed() {
			t.Fatalf("g = %d: the mesh is not closed", g)
		}
		if chi := m.EulerCharacteristic(); chi != 2-2*g {
			t.Errorf("g = %d: chi = %d, want %d", g, chi, 2-2*g)
		}
		if gap := m.GaussBonnetGap(); gap > 1e-9 {
			t.Errorf("g = %d: defects off by %g", g, gap)
		}
		t.Logf("g = %d: V = %d, E = %d, F = %d, defects %.12f", g, len(m.V), len(m.EdgeCounts()), len(m.T), m.DefectSum())
	}
}

func TestOrientation(t *testing.T) {
	// A closed oriented mesh runs through each edge once in each direction.
	for g := 0; g <= 3; g++ {
		seen := make(map[[2]int]int)
		for _, tr := range Slab(g).T {
			for k := 0; k < 3; k++ {
				seen[[2]int{tr[k], tr[(k+1)%3]}]++
			}
		}
		for e, n := range seen {
			if n != 1 || seen[[2]int{e[1], e[0]}] != 1 {
				t.Fatalf("g = %d: edge %v is used %d times", g, e, n)
			}
		}
	}
}

func TestTorusMesh(t *testing.T) {
	// The torus mesh of Chapter 6 has chi = 0 for both cuts of the squares, and its defects add up to 0.
	for _, alt := range []bool{false, true} {
		m := Torus(2, 1, 24, 12, alt)
		if !m.Closed() || m.EulerCharacteristic() != 0 || m.GaussBonnetGap() > 1e-9 {
			t.Errorf("alternate %v: closed %v, chi %d, gap %g", alt, m.Closed(), m.EulerCharacteristic(), m.GaussBonnetGap())
		}
	}
}

func TestDescartes(t *testing.T) {
	// The defects of a convex polyhedron add up to 4 pi: the regular icosahedron has 12 corners of defect pi/3.
	p := (1 + math.Sqrt(5)) / 2
	var m Mesh
	for _, s := range [][2]float64{{1, 1}, {1, -1}, {-1, 1}, {-1, -1}} {
		a, b := s[0], s[1]*p
		m.V = append(m.V, Vec{0, a, b}, Vec{a, b, 0}, Vec{b, 0, a})
	}
	// The faces are the triples of vertices at mutual distance 2.
	n := len(m.V)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			for k := j + 1; k < n; k++ {
				d := func(x, y int) float64 { return m.V[x].Sub(m.V[y]).Norm() }
				if math.Abs(d(i, j)-2) < 1e-9 && math.Abs(d(j, k)-2) < 1e-9 && math.Abs(d(i, k)-2) < 1e-9 {
					m.T = append(m.T, [3]int{i, j, k})
				}
			}
		}
	}
	if len(m.T) != 20 || !m.Closed() || m.EulerCharacteristic() != 2 {
		t.Fatalf("icosahedron: %d faces, closed %v, chi %d", len(m.T), m.Closed(), m.EulerCharacteristic())
	}
	_, d, _ := m.Curvatures()
	for i, x := range d {
		if math.Abs(x-math.Pi/3) > 1e-12 {
			t.Errorf("corner %d: defect %g", i, x)
		}
	}
	if math.Abs(m.DefectSum()-4*math.Pi) > 1e-12 {
		t.Errorf("total defect %g", m.DefectSum())
	}
}
