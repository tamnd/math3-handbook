package duality

import (
	"fmt"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G5/homology"
)

func surface(t *testing.T, name string, facets [][]int) *Surface {
	t.Helper()
	s, err := New(facets)
	if err != nil {
		t.Fatalf("%s: %v", name, err)
	}
	return s
}

func genusTwo() [][]int {
	return ConnectedSum(homology.Torus7(), homology.Torus7(), 7)
}

// genusThree renumbers the surface of genus 2 so that its last triangle
// becomes {0, 1, 3}, the triangle that ConnectedSum removes, and then adds a
// torus.
func genusThree() [][]int {
	g := genusTwo()
	t := g[len(g)-1]
	perm := map[int]int{t[0]: 0, t[1]: 1, t[2]: 3}
	next := 0
	for _, v := range vertices(g) {
		if _, ok := perm[v]; ok {
			continue
		}
		for next == 0 || next == 1 || next == 3 {
			next++
		}
		perm[v] = next
		next++
	}
	for _, f := range g {
		for i := range f {
			f[i] = perm[f[i]]
		}
	}
	return ConnectedSum(g, homology.Torus7(), 11)
}

func product(a, b homology.Matrix) homology.Matrix { return homology.Mul(a, b) }

func isZero(m homology.Matrix, mod int) bool {
	for _, row := range m {
		for _, x := range row {
			if reduce(x, mod) != 0 {
				return false
			}
		}
	}
	return true
}

// TestFundamentalClass checks that the oriented triangles of the torus and of
// the surface of genus 2 add up to a cycle, and that the projective plane has
// no orientation.
func TestFundamentalClass(t *testing.T) {
	for _, c := range []struct {
		name   string
		facets [][]int
	}{{"torus", homology.Torus7()}, {"genus 2", genusTwo()}} {
		s := surface(t, c.name, c.facets)
		mu := s.FundamentalClass()
		if mu == nil {
			t.Fatalf("%s: no orientation", c.name)
		}
		for e, row := range s.C.D[2] {
			sum := 0
			for k, x := range row {
				sum += x * mu[k]
			}
			if sum != 0 {
				t.Errorf("%s: the boundary of the class is %d on the edge %v", c.name, sum, s.C.Simplices[1][e])
			}
		}
		if c.name == "torus" {
			plus := 0
			for _, x := range mu {
				if x == 1 {
					plus++
				}
			}
			if plus != 7 || len(mu) != 14 {
				t.Errorf("torus: %d of %d triangles have the sign +1, want 7 of 14", plus, len(mu))
			}
		}
	}
	if surface(t, "RP2", homology.RP2Six()).Orientable() {
		t.Errorf("RP2 has an orientation")
	}
}

// TestDualTorus checks the plan: the dual of the torus with 7 vertices has 14
// vertices, 21 edges and 7 faces, each face a hexagon. The boundary matrices
// compose to 0, the dual complex has the homology Z, Z^2, Z, and the matrices
// are the transposes of those of the torus, up to the signs of the triangles.
func TestDualTorus(t *testing.T) {
	s := surface(t, "torus", homology.Torus7())
	d := s.DualComplex()
	if d.Counts != [3]int{14, 21, 7} {
		t.Fatalf("counts %v", d.Counts)
	}
	for v, f := range d.Faces {
		if len(f) != 6 {
			t.Errorf("the face of %d has %d sides", v, len(f))
		}
	}
	if !isZero(product(d.D1, d.D2), 0) {
		t.Errorf("D1 D2 is not 0")
	}
	h := homology.Homology([]int{14, 21, 7}, []homology.Matrix{nil, d.D1, d.D2})
	if got := fmt.Sprint(h); got != "[Z Z^2 Z]" {
		t.Errorf("the homology of the dual is %s", got)
	}
	for v := range s.C.Simplices[0] {
		for e := range s.C.Simplices[1] {
			if d.D2[e][v] != -s.C.D[1][v][e] {
				t.Fatalf("D2 of the dual is not minus the transpose of D1 at %d, %d", e, v)
			}
		}
	}
	for tr := range s.C.Simplices[2] {
		for e := range s.C.Simplices[1] {
			if d.D1[tr][e] != s.Sign[tr]*s.C.D[2][e][tr] {
				t.Fatalf("D1 of the dual is not E times the transpose of D2 at %d, %d", tr, e)
			}
		}
	}
}

// TestDualGenusTwoAndRP2 checks the dual complexes of the surface of genus 2
// (with integer signs) and of the projective plane (modulo 2).
func TestDualGenusTwoAndRP2(t *testing.T) {
	s := surface(t, "genus 2", genusTwo())
	d := s.DualComplex()
	if d.Counts != [3]int{26, 39, 11} {
		t.Fatalf("genus 2: counts %v", d.Counts)
	}
	h := homology.Homology([]int{26, 39, 11}, []homology.Matrix{nil, d.D1, d.D2})
	if got := fmt.Sprint(h); got != "[Z Z^4 Z]" {
		t.Errorf("genus 2: the homology of the dual is %s", got)
	}
	if c := surface(t, "genus 3", genusThree()).DualComplex().Counts; c != [3]int{38, 57, 15} {
		t.Errorf("genus 3: counts %v", c)
	}
	r := surface(t, "RP2", homology.RP2Six())
	e := r.DualComplex()
	if e.Counts != [3]int{10, 15, 6} {
		t.Fatalf("RP2: counts %v", e.Counts)
	}
	for v, f := range e.Faces {
		if len(f) != 5 {
			t.Errorf("RP2: the face of %d has %d sides", v, len(f))
		}
	}
	if !isZero(product(e.D1, e.D2), 2) {
		t.Errorf("RP2: D1 D2 is not 0 modulo 2")
	}
	// dim H_1 of the dual with Z/2 is 15 - rank D1 - rank D2 = 1
	if got := 15 - RankMod2(e.D1) - RankMod2(e.D2); got != 1 {
		t.Errorf("RP2: dim H_1 of the dual modulo 2 is %d", got)
	}
}

// TestPairing checks the plan: the pairing of the torus has determinant 1,
// and the pairing of RP^2 with Z/2 coefficients is nondegenerate. It also
// checks the surfaces of genus 2 and 3, and that the matrices are antisymmetric.
func TestPairing(t *testing.T) {
	for _, c := range []struct {
		name   string
		facets [][]int
		rank   int
	}{{"torus", homology.Torus7(), 2}, {"genus 2", genusTwo(), 4}, {"genus 3", genusThree(), 6}} {
		s := surface(t, c.name, c.facets)
		p, err := s.Pairing(0)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if len(p) != c.rank {
			t.Fatalf("%s: %d cocycles, want %d", c.name, len(p), c.rank)
		}
		for i := range p {
			for j := range p {
				if p[i][j] != -p[j][i] {
					t.Errorf("%s: the pairing is not antisymmetric: %v", c.name, p)
				}
			}
		}
		if det := Det(p); det != 1 {
			t.Errorf("%s: det %d of %v", c.name, det, p)
		}
		if c.name == "torus" && fmt.Sprint(p) != "[[0 -1] [1 0]]" {
			t.Errorf("torus: the pairing is %v, want [[0 -1] [1 0]]", p)
		}
		q, err := s.Pairing(2)
		if err != nil {
			t.Fatalf("%s mod 2: %v", c.name, err)
		}
		if RankMod2(q) != c.rank {
			t.Errorf("%s: the pairing modulo 2 is degenerate: %v", c.name, q)
		}
	}
	r := surface(t, "RP2", homology.RP2Six())
	if _, err := r.Pairing(0); err == nil {
		t.Errorf("RP2: an integer pairing without an orientation")
	}
	q, err := r.Pairing(2)
	if err != nil {
		t.Fatalf("RP2: %v", err)
	}
	if fmt.Sprint(q) != "[[1]]" {
		t.Errorf("RP2: the pairing modulo 2 is %v, want [[1]]", q)
	}
}

// TestNotSurface checks that New rejects a list of triangles where an edge
// lies in three triangles, and two tetrahedra boundaries that share a vertex.
func TestNotSurface(t *testing.T) {
	if _, err := New([][]int{{0, 1, 2}, {0, 1, 3}, {0, 1, 4}}); err == nil {
		t.Errorf("three triangles on one edge")
	}
	pinched := append(homology.SphereBoundary(2), [][]int{{0, 4, 5}, {0, 4, 6}, {0, 5, 6}, {4, 5, 6}}...)
	if _, err := New(pinched); err == nil {
		t.Errorf("two spheres that share a vertex")
	}
}

// TestDet checks the determinant on small matrices.
func TestDet(t *testing.T) {
	if d := Det(homology.Matrix{{0, 1}, {-1, 0}}); d != 1 {
		t.Errorf("det %d", d)
	}
	if d := Det(homology.Matrix{{2, 1, 0}, {1, 2, 1}, {0, 1, 2}}); d != 4 {
		t.Errorf("det %d", d)
	}
	if d := Det(homology.Matrix{{0, 0, 1}, {0, 1, 0}, {1, 0, 0}}); d != -1 {
		t.Errorf("det %d", d)
	}
}
