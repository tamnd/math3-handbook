package mayervietoris

import (
	"reflect"
	"testing"
)

func triangle() [][]int { return [][]int{{0, 1, 2}} }

// tetraBoundary is the boundary of a tetrahedron, a sphere S^2.
func tetraBoundary() [][]int {
	return [][]int{{0, 1, 2}, {0, 1, 3}, {0, 2, 3}, {1, 2, 3}}
}

// torus7 is the torus with 7 vertices: the triangles {i, i+1, i+3} and
// {i, i+2, i+3} mod 7.
func torus7() [][]int {
	var f [][]int
	for i := 0; i < 7; i++ {
		f = append(f, []int{i, (i + 1) % 7, (i + 3) % 7}, []int{i, (i + 2) % 7, (i + 3) % 7})
	}
	return f
}

// rp2 is the projective plane with 6 vertices, the hemi-icosahedron.
func rp2() [][]int {
	return [][]int{
		{0, 1, 2}, {0, 2, 3}, {0, 3, 4}, {0, 4, 5}, {0, 5, 1},
		{1, 2, 4}, {2, 3, 5}, {3, 4, 1}, {4, 5, 2}, {5, 1, 3},
	}
}

// split returns the star of vertex v and the facets that miss v.
func split(facets [][]int, v int) (star, rest [][]int) {
	for _, f := range facets {
		in := false
		for _, x := range f {
			if x == v {
				in = true
			}
		}
		if in {
			star = append(star, f)
		} else {
			rest = append(rest, f)
		}
	}
	return
}

// TestSubdivide checks the face counts of alg:exc-subdivide: a complex of
// dimension 2 with counts f0, f1, f2 subdivides to f0 + f1 + f2 vertices,
// 2 f1 + 6 f2 edges and 6 f2 triangles, and the Euler characteristic and
// the Betti numbers do not change.
func TestSubdivide(t *testing.T) {
	cases := []struct {
		name   string
		f      [][]int
		betti  []int
		counts [][]int // the counts at levels 1 and 2, as in the table of exr:exc-subdivide-compute
	}{
		{"triangle", triangle(), []int{1, 0, 0}, [][]int{{7, 12, 6}, {25, 60, 36}}},
		{"sphere", tetraBoundary(), []int{1, 0, 1}, [][]int{{14, 36, 24}, {74, 216, 144}}},
		{"torus", torus7(), []int{1, 2, 1}, [][]int{{42, 126, 84}, {252, 756, 504}}},
		{"rp2", rp2(), []int{1, 0, 0}, [][]int{{31, 90, 60}, {181, 540, 360}}},
	}
	for _, c := range cases {
		k := c.f
		cnt := New(k).Counts()
		chi := New(k).Euler()
		if got := Betti(New(k)); !reflect.DeepEqual(got, c.betti) {
			t.Errorf("%s: Betti %v, want %v", c.name, got, c.betti)
		}
		levels := 2
		for l := 1; l <= levels; l++ {
			k = Subdivide(k)
			s := New(k)
			want := []int{cnt[0] + cnt[1] + cnt[2], 2*cnt[1] + 6*cnt[2], 6 * cnt[2]}
			if got := s.Counts(); !reflect.DeepEqual(got, want) {
				t.Errorf("%s level %d: counts %v, want %v", c.name, l, got, want)
			}
			if got := s.Counts(); !reflect.DeepEqual(got, c.counts[l-1]) {
				t.Errorf("%s level %d: counts %v, table has %v", c.name, l, got, c.counts[l-1])
			}
			if s.Euler() != chi {
				t.Errorf("%s level %d: Euler %d, want %d", c.name, l, s.Euler(), chi)
			}
			if got := Betti(s); !reflect.DeepEqual(got, c.betti) {
				t.Errorf("%s level %d: Betti %v, want %v", c.name, l, got, c.betti)
			}
			t.Logf("%s level %d: counts %v", c.name, l, s.Counts())
			cnt = s.Counts()
		}
	}
	tri := New(Subdivide(Subdivide(triangle()))).Counts()
	if !reflect.DeepEqual(tri, []int{25, 60, 36}) {
		t.Errorf("second subdivision of a triangle: %v, want [25 60 36]", tri)
	}
}

// TestSequenceTorus checks the table of Section 7.5: the torus split into
// the star of a vertex and the rest.
func TestSequenceTorus(t *testing.T) {
	star, rest := split(torus7(), 0)
	got := Sequence(star, rest)
	want := []Row{
		{0, 1, 1, 1, 1, 1, 1},
		{1, 1, 0, 2, 2, 0, 2},
		{2, 0, 0, 0, 1, 0, 1},
	}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("torus: %+v, want %+v", got, want)
	}
	if n := len(New(star).Faces[2]); n != 6 {
		t.Errorf("the star has %d triangles, want 6", n)
	}
}

// TestSequenceRP2 splits the projective plane into the star of a vertex, a
// disc, and the triangles that miss it, a Möbius band. The link circle runs
// twice round the band, so phi_1 = 1 over the rationals.
func TestSequenceRP2(t *testing.T) {
	star, rest := split(rp2(), 0)
	got := Sequence(star, rest)
	want := []Row{
		{0, 1, 1, 1, 1, 1, 1},
		{1, 1, 0, 1, 0, 1, 0},
		{2, 0, 0, 0, 0, 0, 0},
	}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("rp2: %+v, want %+v", got, want)
	}
}

// TestSequenceRows checks that the prediction matches b_n(X) for other
// splits: two triangles of the sphere against the rest, and two halves of
// the torus.
func TestSequenceRows(t *testing.T) {
	f := tetraBoundary()
	for _, r := range Sequence(f[:2], f[2:]) {
		if r.Predicted != r.BX {
			t.Errorf("sphere row %+v", r)
		}
	}
	g := torus7()
	for _, r := range Sequence(g[:7], g[7:]) {
		if r.Predicted != r.BX {
			t.Errorf("torus row %+v", r)
		}
	}
}
