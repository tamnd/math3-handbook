package cohomology

import (
	"math/cmplx"
	"testing"
)

// The boundary of the tetrahedron, a triangulation of S^2.
func sphere() Complex { return FromTop([][]int{{0, 1, 2}, {0, 1, 3}, {0, 2, 3}, {1, 2, 3}}) }

// The six-vertex triangulation of the real projective plane: half of the icosahedron.
func projectivePlane() Complex {
	return FromTop([][]int{{1, 2, 3}, {1, 3, 4}, {1, 4, 5}, {1, 5, 6}, {1, 6, 2},
		{2, 3, 5}, {3, 4, 6}, {4, 5, 2}, {5, 6, 3}, {6, 2, 4}})
}

// grid triangulates the a x b grid of squares with the left and right sides glued. The top is glued to the bottom
// as it is for the torus, or with a flip i -> -i for the Klein bottle.
func grid(a, b int, twist bool) Complex {
	v := func(i, j int) int {
		if j == b {
			j = 0
			if twist {
				i = a - i
			}
		}
		return ((i%a+a)%a)*b + j
	}
	var top [][]int
	for i := 0; i < a; i++ {
		for j := 0; j < b; j++ {
			top = append(top, []int{v(i, j), v(i+1, j), v(i+1, j+1)}, []int{v(i, j), v(i, j+1), v(i+1, j+1)})
		}
	}
	return FromTop(top)
}

func equal(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

func TestBetti(t *testing.T) {
	cases := []struct {
		name  string
		c     Complex
		q, z2 []int
	}{
		{"sphere", sphere(), []int{1, 0, 1}, []int{1, 0, 1}},
		{"torus", grid(3, 3, false), []int{1, 2, 1}, []int{1, 2, 1}},
		{"Klein bottle", grid(4, 4, true), []int{1, 1, 0}, []int{1, 2, 1}},
		{"projective plane", projectivePlane(), []int{1, 0, 0}, []int{1, 1, 1}},
	}
	for _, tc := range cases {
		if got := tc.c.Betti(RankQ); !equal(got, tc.q) {
			t.Errorf("%s over Q: %v, want %v", tc.name, got, tc.q)
		}
		if got := tc.c.Betti(RankZ2); !equal(got, tc.z2) {
			t.Errorf("%s over Z/2: %v, want %v", tc.name, got, tc.z2)
		}
	}
}

// Each complex is a closed surface: each edge lies in exactly two triangles. The boundary of a boundary is 0, and
// over both fields the alternating sum of the Betti numbers is V - E + F.
func TestSurfaces(t *testing.T) {
	for _, c := range []Complex{sphere(), grid(3, 3, false), grid(4, 4, true), projectivePlane()} {
		d2 := c.Boundary(2)
		for i, row := range d2 {
			n := 0
			for _, x := range row {
				if x != 0 {
					n++
				}
			}
			if n != 2 {
				t.Errorf("edge %v lies in %d triangles", c.Faces[1][i], n)
			}
		}
		d1 := c.Boundary(1)
		for i := range d1 {
			for j := range d2[0] {
				s := 0
				for l := range d2 {
					s += d1[i][l] * d2[l][j]
				}
				if s != 0 {
					t.Fatalf("d1 d2 is not 0 at (%d, %d)", i, j)
				}
			}
		}
		chi := len(c.Faces[0]) - len(c.Faces[1]) + len(c.Faces[2])
		for _, rank := range []func([][]int) int{RankQ, RankZ2} {
			b := c.Betti(rank)
			if b[0]-b[1]+b[2] != chi {
				t.Errorf("alternating sum %v, want chi = %d", b, chi)
			}
		}
	}
}

func TestPowers(t *testing.T) {
	for n := 1; n <= 6; n++ {
		F := func(z complex128) complex128 { return cmplx.Pow(z, complex(float64(n), 0)) }
		for _, w := range []complex128{0.6 + 0.3i, -2 + 1i} {
			deg, roots := Degree(F, w)
			if deg != n || len(roots) != n {
				t.Errorf("z^%d at %v: degree %d with %d preimages", n, w, deg, len(roots))
			}
		}
		G := func(z complex128) complex128 { return cmplx.Pow(cmplx.Conj(z), complex(float64(n), 0)) }
		if deg, _ := Degree(G, 0.6+0.3i); deg != -n {
			t.Errorf("conj(z)^%d: degree %d, want %d", n, deg, -n)
		}
	}
}

func TestAntipodal(t *testing.T) {
	deg, roots := Degree(Antipodal, 0.6+0.3i)
	if deg != -1 || len(roots) != 1 {
		t.Errorf("antipodal map: degree %d with %d preimages, want -1 with 1", deg, len(roots))
	}
}

// A polynomial of degree 3 and the rational map z^2 + 1/z both have degree 3. The second one has a pole at 0,
// which is a point of S^2 like any other.
func TestPolynomials(t *testing.T) {
	p := func(z complex128) complex128 { return z*z*z - 2*z + 1 + 1i }
	r := func(z complex128) complex128 { return z*z + 1/z }
	for _, F := range []func(complex128) complex128{p, r} {
		for _, w := range []complex128{0.6 + 0.3i, -1.5 - 0.7i} {
			if deg, roots := Degree(F, w); deg != 3 || len(roots) != 3 {
				t.Errorf("degree %d with %d preimages at %v, want 3 with 3", deg, len(roots), w)
			}
		}
	}
}
