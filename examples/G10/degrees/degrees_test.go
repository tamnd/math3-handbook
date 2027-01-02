package degrees

import (
	"math"
	"math/rand/v2"
	"testing"
)

func allEqual(t *testing.T, name string, d []int, want int) {
	t.Helper()
	for tau, x := range d {
		if x != want {
			t.Fatalf("%s: the count at facet %d is %d, want %d", name, tau, x, want)
		}
	}
}

func identity(nv int) []int {
	f := make([]int, nv)
	for i := range f {
		f[i] = i
	}
	return f
}

// Reflections, the antipodal map and a fold of the cross-polytope spheres.
func TestCrossPolytope(t *testing.T) {
	for n := 1; n <= 4; n++ {
		K := CrossPolytope(n)
		nv := 2 * (n + 1)
		d, err := Degrees(K, K, identity(nv))
		if err != nil {
			t.Fatal(err)
		}
		allEqual(t, "identity", d, 1)
		for j := 0; j <= n; j++ {
			f := identity(nv)
			f[2*j], f[2*j+1] = 2*j+1, 2*j
			d, _ = Degrees(K, K, f)
			allEqual(t, "reflection", d, -1)
		}
		anti := make([]int, nv)
		for v := range anti {
			anti[v] = v ^ 1
		}
		d, _ = Degrees(K, K, anti)
		want := 1
		if n%2 == 0 {
			want = -1
		}
		allEqual(t, "antipodal", d, want) // (-1)^(n+1)
		fold := identity(nv)
		fold[1] = 0
		d, _ = Degrees(K, K, fold)
		allEqual(t, "fold", d, 0)
		// The swap of the first two coordinates is a reflection.
		swap := identity(nv)
		swap[0], swap[1], swap[2], swap[3] = 2, 3, 0, 1
		d, _ = Degrees(K, K, swap)
		allEqual(t, "swap", d, -1)
	}
}

// The m-gon wrapped twice round the triangle, and its suspensions.
func TestWrap(t *testing.T) {
	K, L := Polygon(6), Polygon(3)
	f := []int{0, 1, 2, 0, 1, 2}
	d, err := Degrees(K, L, f)
	if err != nil {
		t.Fatal(err)
	}
	allEqual(t, "wrap", d, 2)
	nK, nL := 6, 3
	for range 2 {
		K, L = Suspend(K, nK), Suspend(L, nL)
		f = append(f, nL, nL+1)
		nK, nL = nK+2, nL+2
		d, err = Degrees(K, L, f)
		if err != nil {
			t.Fatal(err)
		}
		if d[0] != 2 && d[0] != -2 {
			t.Fatalf("suspended wrap: degree %d, want 2 or -2", d[0])
		}
		allEqual(t, "suspended wrap", d, d[0])
	}
}

// A relabelled reflection: the facets are sorted in a new order, so the
// permutation signs change, but the degree does not.
func TestRelabel(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	for n := 1; n <= 3; n++ {
		K := CrossPolytope(n)
		nv := 2 * (n + 1)
		for range 20 {
			p := rng.Perm(nv)
			inv := make([]int, nv)
			for v, w := range p {
				inv[w] = v
			}
			R := Relabel(K, p)
			// The map of R that is the reflection of the coordinate 0.
			f := make([]int, nv)
			for w := range f {
				f[w] = p[inv[w]^boolInt(inv[w] < 2)]
			}
			d, err := Degrees(R, R, f)
			if err != nil {
				t.Fatal(err)
			}
			allEqual(t, "relabelled reflection", d, -1)
		}
	}
}

func boolInt(b bool) int {
	if b {
		return 1
	}
	return 0
}

func TestNotSphere(t *testing.T) {
	// Two triangles that share one edge: the other edges lie in one facet.
	if _, err := Orientation(Complex{{0, 1, 2}, {1, 2, 3}}); err != ErrNotSphere {
		t.Fatalf("two triangles: got %v", err)
	}
}

// The Hopf link: the unit circle in the plane z = 0 and a circle through its
// centre in the plane y = 0.
func TestHopfLink(t *testing.T) {
	m := 500
	p, q := make([]Vec, m), make([]Vec, m)
	for j := range m {
		s := 2 * math.Pi * float64(j) / float64(m)
		p[j] = Vec{math.Cos(s), math.Sin(s), 0}
		q[j] = Vec{1 + math.Cos(s), 0, math.Sin(s)}
	}
	p, q = Tilt(p), Tilt(q)
	g := GaussLink(p, q)
	n, err := CrossLink(p, q)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(g-float64(n)) > 1e-2 || (n != 1 && n != -1) {
		t.Fatalf("Hopf link: Gauss %.5f, crossings %d", g, n)
	}
	// Reversing one curve changes the sign.
	r := make([]Vec, m)
	for j := range m {
		r[j] = q[m-1-j]
	}
	if n2, _ := CrossLink(p, r); n2 != -n {
		t.Fatalf("reversed: %d, want %d", n2, -n)
	}
	t.Logf("Hopf link: Gauss %.6f, crossings %d", g, n)
}

func TestUnlinked(t *testing.T) {
	m := 300
	p, q := make([]Vec, m), make([]Vec, m)
	for j := range m {
		s := 2 * math.Pi * float64(j) / float64(m)
		p[j] = Vec{math.Cos(s), math.Sin(s), 0}
		q[j] = Vec{3 + math.Cos(s), 0.2, math.Sin(s)}
	}
	n, err := CrossLink(p, q)
	if err != nil || n != 0 || math.Abs(GaussLink(p, q)) > 1e-2 {
		t.Fatalf("unlinked: crossings %d, err %v", n, err)
	}
}

// The fibres of (z, w) -> [z^a : w^b] link -ab times, with the orientations
// of Fibre and the stereographic projection Stereo.
func TestFibres(t *testing.T) {
	c1, c2 := complex(1, 0), complex(-0.5, 2)
	for _, ab := range [][2]int{{1, 1}, {1, 2}, {2, 1}, {2, 3}, {3, 2}, {2, 2}, {3, 4}, {4, 6}} {
		a, b := ab[0], ab[1]
		g, n, err := FibreLink(a, b, c1, c2, 200*(a+b))
		if err != nil {
			t.Fatalf("(%d, %d): %v", a, b, err)
		}
		t.Logf("(%d, %d): Gauss %.5f, crossings %d", a, b, g, n)
		if n != -a*b || math.Abs(g-float64(n)) > 1e-3 {
			t.Fatalf("(%d, %d): Gauss %.5f, crossings %d, want %d", a, b, g, n, -a*b)
		}
	}
}
