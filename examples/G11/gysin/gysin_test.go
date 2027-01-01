package gysin

import (
	"math/rand"
	"slices"
	"testing"
)

func groups(b Bundle) []string {
	var s []string
	for _, g := range b.SphereBundle() {
		s = append(s, g.String())
	}
	return s
}

func check(t *testing.T, name string, b Bundle, want []string) {
	t.Helper()
	if got := groups(b); !slices.Equal(got, want) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func TestSmith(t *testing.T) {
	cases := []struct {
		a    [][]int
		want []int
	}{
		{[][]int{{2, 4}, {6, 8}}, []int{2, 4}},
		{[][]int{{2, 0}, {0, 3}}, []int{1, 6}},
		{[][]int{{4, 0}, {0, 6}}, []int{2, 12}},
		{[][]int{{0, 0}, {0, 0}}, nil},
		{[][]int{{3}, {5}}, []int{1}},
		{[][]int{{6, 10, 15}}, []int{1}},
	}
	for _, c := range cases {
		if got := Smith(c.a); !slices.Equal(got, c.want) {
			t.Errorf("Smith(%v) = %v, want %v", c.a, got, c.want)
		}
	}
}

// det returns the determinant of a square integer matrix by Bareiss's
// method, which divides exactly at each step.
func det(a [][]int) int {
	n := len(a)
	b := make([][]int, n)
	for i := range a {
		b[i] = slices.Clone(a[i])
	}
	sign, prev := 1, 1
	for k := 0; k < n-1; k++ {
		if b[k][k] == 0 {
			r := -1
			for i := k + 1; i < n; i++ {
				if b[i][k] != 0 {
					r = i
					break
				}
			}
			if r < 0 {
				return 0
			}
			b[k], b[r] = b[r], b[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				b[i][j] = (b[i][j]*b[k][k] - b[i][k]*b[k][j]) / prev
			}
		}
		prev = b[k][k]
	}
	return sign * b[n-1][n-1]
}

func TestSmithRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for range 2000 {
		n := 1 + rng.Intn(4)
		a := make([][]int, n)
		for i := range a {
			a[i] = make([]int, n)
			for j := range a[i] {
				a[i][j] = rng.Intn(13) - 6
			}
		}
		d := Smith(a)
		for i := 1; i < len(d); i++ {
			if d[i]%d[i-1] != 0 {
				t.Fatalf("Smith(%v) = %v is not a chain of divisors", a, d)
			}
		}
		D := det(a)
		if D == 0 {
			if len(d) == n {
				t.Fatalf("Smith(%v) = %v, but det = 0", a, d)
			}
			continue
		}
		p := 1
		for _, x := range d {
			p *= x
		}
		if len(d) != n || p != abs(D) {
			t.Fatalf("Smith(%v) = %v, but det = %d", a, d, D)
		}
	}
}

func TestCP2(t *testing.T) {
	check(t, "k = 0", CP2(0), []string{"Z", "Z", "Z", "Z", "Z", "Z"})
	check(t, "k = 1", CP2(1), []string{"Z", "0", "0", "0", "0", "Z"})
	check(t, "k = -1", CP2(-1), []string{"Z", "0", "0", "0", "0", "Z"})
	for k := 2; k <= 12; k++ {
		g := groups(CP2(k))
		tk := Group{Torsion: []int{k}}.String()
		if !slices.Equal(g, []string{"Z", "0", tk, "0", tk, "Z"}) {
			t.Errorf("k = %d: %v", k, g)
		}
	}
}

func TestUnitTangent(t *testing.T) {
	check(t, "g = 0, RP^3", Surface(0, 2), []string{"Z", "0", "Z/2", "Z"})
	check(t, "g = 1, T^3", Surface(1, 0), []string{"Z", "Z^3", "Z^3", "Z"})
	check(t, "g = 2", Surface(2, -2), []string{"Z", "Z^4", "Z^4 + Z/2", "Z"})
	check(t, "g = 3", Surface(3, -4), []string{"Z", "Z^6", "Z^6 + Z/4", "Z"})
}

func TestS2xS2(t *testing.T) {
	// e = p x + q y, with x^2 = y^2 = 0 and x y the generator of H^4.
	s := func(p, q int) Bundle {
		return Bundle{Ranks: []int{1, 0, 2, 0, 1}, K: 2,
			Cup: map[int][][]int{0: {{p}, {q}}, 2: {{q, p}}}}
	}
	check(t, "(1, 1)", s(1, 1), []string{"Z", "0", "Z", "Z", "0", "Z"})
	check(t, "(2, 4)", s(2, 4), []string{"Z", "0", "Z + Z/2", "Z", "Z/2", "Z"})
	check(t, "(0, 0)", s(0, 0), []string{"Z", "Z", "Z^2", "Z^2", "Z", "Z"})
}

func TestWinding(t *testing.T) {
	sq := func(x, y float64) (float64, float64) { return x*x - y*y, 2 * x * y }
	conj := func(x, y float64) (float64, float64) { return x, -y }
	// -w^2, the field 1 near the point w = 0 of the Riemann sphere.
	negsq := func(x, y float64) (float64, float64) { return -(x*x - y*y), -2 * x * y }
	// p(z) = z^2 - 1 has two zeros of index 1.
	p := func(x, y float64) (float64, float64) { return x*x - y*y - 1, 2 * x * y }
	cases := []struct {
		name      string
		v         func(x, y float64) (float64, float64)
		x0, y0, r float64
		want      int
	}{
		{"z^2", sq, 0, 0, 1, 2},
		{"conj z", conj, 0, 0, 1, -1},
		{"-w^2", negsq, 0, 0, 0.5, 2},
		{"z^2 - 1 at 1", p, 1, 0, 0.5, 1},
		{"z^2 - 1 at -1", p, -1, 0, 0.5, 1},
		{"z^2 - 1, both", p, 0, 0, 3, 2},
	}
	for _, c := range cases {
		if got := Winding(c.v, c.x0, c.y0, c.r, 2000); got != c.want {
			t.Errorf("%s: winding %d, want %d", c.name, got, c.want)
		}
	}
}
