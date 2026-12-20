package finitespace

import (
	"fmt"
	"testing"
)

// circle4 is the four point model of the circle: a and b are open points,
// below both c and d.
func circle4() Poset {
	return FromCovers([]string{"a", "b", "c", "d"}, [][2]int{{0, 2}, {0, 3}, {1, 2}, {1, 3}})
}

// five adds the point e above c to the four point model of the circle.
func five() Poset {
	return FromCovers([]string{"a", "b", "c", "d", "e"}, [][2]int{{0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 4}})
}

func TestCircleIsOwnCore(t *testing.T) {
	p := circle4()
	for x := 0; x < p.Len(); x++ {
		if _, ok := p.Beat(x); ok {
			t.Fatalf("%s is a beat point", p.Names[x])
		}
	}
	c, removed := Core(p, false)
	if c.Len() != 4 || len(removed) != 0 || Contractible(p) {
		t.Fatalf("core has %d points after removing %v", c.Len(), removed)
	}
}

func TestFivePoints(t *testing.T) {
	p := five()
	m, ok := p.Beat(4)
	if !ok || p.Names[m] != "c" {
		t.Fatalf("e should be a down beat point with target c")
	}
	m, ok = p.Beat(2)
	if !ok || p.Names[m] != "e" {
		t.Fatalf("c should be an up beat point with target e")
	}
	for _, last := range []bool{false, true} {
		c, removed := Core(p, last)
		if c.Len() != 4 || len(removed) != 1 || !Isomorphic(c, circle4()) {
			t.Fatalf("core %v after removing %v", c.Names, removed)
		}
	}
	if r := p.Remove(4); !Isomorphic(r, circle4()) {
		t.Fatal("removing e should give the circle")
	}
}

func TestTriangle(t *testing.T) {
	p := FacePoset([][]int{{0, 1, 2}})
	if p.Len() != 7 {
		t.Fatalf("the triangle has %d faces", p.Len())
	}
	for _, last := range []bool{false, true} {
		c, removed := Core(p, last)
		if c.Len() != 1 || len(removed) != 6 {
			t.Fatalf("last=%v: core %v after removing %v", last, c.Names, removed)
		}
	}
	// no vertex is a beat point, since the vertex 0 lies below the edges
	// 01 and 02 and neither is below the other; the edge 01 lies below the
	// triangle only, so it is the first beat point
	_, removed := Core(p, false)
	if removed[0] != "01" {
		t.Fatalf("first removed %s", removed[0])
	}
}

func TestTriangleBoundary(t *testing.T) {
	p := FacePoset([][]int{{0, 1}, {1, 2}, {0, 2}})
	if p.Len() != 6 {
		t.Fatalf("the boundary has %d faces", p.Len())
	}
	for x := 0; x < p.Len(); x++ {
		if _, ok := p.Beat(x); ok {
			t.Fatalf("%s is a beat point", p.Names[x])
		}
	}
	if Isomorphic(p, circle4()) {
		t.Fatal("6 points cannot be homeomorphic to 4")
	}
}

func TestIsomorphic(t *testing.T) {
	// the face poset of the boundary of a square with the order reversed
	// is again a cycle of 8 points
	p := FacePoset([][]int{{0, 1}, {1, 2}, {2, 3}, {0, 3}})
	q := Poset{Names: p.Names, Le: make([][]bool, p.Len())}
	for x := range q.Le {
		q.Le[x] = make([]bool, p.Len())
		for y := range q.Le {
			q.Le[x][y] = p.Le[y][x]
		}
	}
	if !Isomorphic(p, q) {
		t.Fatal("the 8 point circle is not isomorphic to its opposite")
	}
	if Isomorphic(circle4(), five()) {
		t.Fatal("4 and 5 points")
	}
}

// complexes are the small simplicial complexes of the compute exercise.
var complexes = []struct {
	name    string
	maximal [][]int
}{
	{"point", [][]int{{0}}},
	{"edge", [][]int{{0, 1}}},
	{"path of 3 vertices", [][]int{{0, 1}, {1, 2}}},
	{"boundary of a triangle", [][]int{{0, 1}, {1, 2}, {0, 2}}},
	{"triangle", [][]int{{0, 1, 2}}},
	{"boundary of a square", [][]int{{0, 1}, {1, 2}, {2, 3}, {0, 3}}},
	{"two triangles on an edge", [][]int{{0, 1, 2}, {1, 2, 3}}},
	{"two triangle boundaries at a vertex", [][]int{{0, 1}, {1, 2}, {0, 2}, {0, 3}, {3, 4}, {0, 4}}},
	{"theta graph, subdivided", [][]int{{0, 2}, {1, 2}, {0, 3}, {1, 3}, {0, 4}, {1, 4}}},
	{"boundary of a tetrahedron", [][]int{{0, 1, 2}, {0, 1, 3}, {0, 2, 3}, {1, 2, 3}}},
}

// TestOrderOfRemoval checks the theorem of Stong on the examples: the cores
// from two orders of removal are homeomorphic.
func TestOrderOfRemoval(t *testing.T) {
	for _, k := range complexes {
		p := FacePoset(k.maximal)
		a, _ := Core(p, false)
		b, _ := Core(p, true)
		if !Isomorphic(a, b) {
			t.Errorf("%s: cores of %d and %d points", k.name, a.Len(), b.Len())
		}
	}
}

// ExampleCore lists the sizes of the face posets and of their cores, the
// table of the compute exercise.
func ExampleCore() {
	for _, k := range complexes {
		p := FacePoset(k.maximal)
		c, _ := Core(p, false)
		fmt.Printf("%s: %d -> %d\n", k.name, p.Len(), c.Len())
	}
	// Output:
	// point: 1 -> 1
	// edge: 3 -> 1
	// path of 3 vertices: 5 -> 1
	// boundary of a triangle: 6 -> 6
	// triangle: 7 -> 1
	// boundary of a square: 8 -> 8
	// two triangles on an edge: 11 -> 1
	// two triangle boundaries at a vertex: 11 -> 11
	// theta graph, subdivided: 11 -> 11
	// boundary of a tetrahedron: 14 -> 14
}

// ExampleCore_triangle gives the order in which alg:htpy-core removes the
// faces of a triangle.
func ExampleCore_triangle() {
	c, removed := Core(FacePoset([][]int{{0, 1, 2}}), false)
	fmt.Println(removed, c.Names)
	// Output: [01 0 1 02 2 12] [012]
}

// TestFacePosetVertices checks that FacePoset refuses a vertex that its face
// names cannot write.
func TestFacePosetVertices(t *testing.T) {
	defer func() {
		if recover() == nil {
			t.Error("FacePoset accepted the vertex 10")
		}
	}()
	FacePoset([][]int{{9, 10}})
}
