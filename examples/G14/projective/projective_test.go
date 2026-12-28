package projective

import (
	"maps"
	"slices"
	"testing"
)

func TestPattern(t *testing.T) {
	for n := 1; n <= 4; n++ {
		for negative := 0; negative < 1<<(n+1); negative++ {
			want := make([]int, n+1)
			switch negative {
			case 0:
				want[0] = 1
			case 1<<(n+1) - 1:
				want[n] = 1
			}
			for _, p := range []int{2, 3, 7} {
				if got := Pattern(p, n, negative); !slices.Equal(got, want) {
					t.Errorf("Pattern(%d, %d, %b) = %v, want %v", p, n, negative, got, want)
				}
			}
		}
	}
}

func TestLineBundle(t *testing.T) {
	plane := [][]int{{0, 0, 10}, {0, 0, 6}, {0, 0, 3}, {0, 0, 1}, {0, 0, 0}, {0, 0, 0}, {1, 0, 0}, {3, 0, 0}, {6, 0, 0},
		{10, 0, 0}, {15, 0, 0}}
	for i, want := range plane {
		if got := LineBundle(2, i-6); !slices.Equal(got, want) {
			t.Errorf("O(%d) on P^2: %v, want %v", i-6, got, want)
		}
	}
	for n := 1; n <= 4; n++ {
		for m := -9; m <= 6; m++ {
			h := LineBundle(n, m)
			if m >= 0 && h[0] != Binomial(m+n, n) || m < 0 && h[n] != Binomial(-m-1, n) {
				t.Errorf("O(%d) on P^%d: %v", m, n, h)
			}
			if c := Characteristic(h); c != polynomial(m+n, n) {
				t.Errorf("O(%d) on P^%d has the characteristic %d", m, n, c)
			}
		}
	}
}

// polynomial returns a(a-1)...(a-b+1)/b!, also for negative a.
func polynomial(a, b int) int {
	c := 1
	for i := range b {
		c = c * (a - i) / (i + 1)
	}
	return c
}

func TestIntersection(t *testing.T) {
	cases := []struct {
		n       int
		degrees []int
		want    []int
	}{
		{2, []int{1}, []int{1, 0}}, {2, []int{3}, []int{1, 1}}, {2, []int{4}, []int{1, 3}},
		{3, []int{3}, []int{1, 0, 0}}, {3, []int{4}, []int{1, 0, 1}}, {3, []int{5}, []int{1, 0, 4}},
		{4, []int{5}, []int{1, 0, 0, 1}},
		{3, []int{2, 3}, []int{1, 4}}, {3, []int{3, 3}, []int{1, 10}}, {4, []int{2, 2, 2}, []int{1, 5}},
	}
	for _, c := range cases {
		if got := Intersection(c.n, c.degrees, 0); !slices.Equal(got, c.want) {
			t.Errorf("type %v in P^%d: %v, want %v", c.degrees, c.n, got, c.want)
		}
		sum := 0
		for _, d := range c.degrees {
			sum += d
		}
		for m := -6; m <= 6; m++ { // the duality of h^0 and the top group
			h, dual := Intersection(c.n, c.degrees, m), Intersection(c.n, c.degrees, sum-c.n-1-m)
			if h[0] != dual[len(dual)-1] {
				t.Errorf("type %v in P^%d: no duality at %d", c.degrees, c.n, m)
			}
		}
	}
	// a plane cubic: 1, 3m sections for m = 0 and m > 0
	for m := -2; m <= 5; m++ {
		want := max(3*m, 0)
		if m == 0 {
			want = 1
		}
		if got := Intersection(2, []int{3}, m)[0]; got != want {
			t.Errorf("O(%d) on a cubic has %d sections", m, got)
		}
	}
}

func TestBott(t *testing.T) {
	for _, c := range [][5]int{{2, 1, 0, 2, 3}, {3, 1, 0, 2, 6}, {3, 2, 0, 3, 4}, {2, 1, 2, -2, 3}, {2, 1, 1, 0, 1}} {
		if got := Bott(c[0], c[1], c[2], c[3]); got != c[4] {
			t.Errorf("Bott(%d, %d, %d, %d) = %d, want %d", c[0], c[1], c[2], c[3], got, c[4])
		}
	}
	for n := 1; n <= 4; n++ {
		for m := -8; m <= 8; m++ {
			for q := 0; q <= n; q++ {
				if Bott(n, 0, q, m) != LineBundle(n, m)[q] || Bott(n, n, q, m) != LineBundle(n, m-n-1)[q] {
					t.Errorf("n = %d, m = %d, q = %d: the ends disagree with line bundles", n, m, q)
				}
			}
			for p := 1; p <= n; p++ { // the characteristic is additive in the sequence for p
				defect := make([]int, n+1)
				for q := range defect {
					defect[q] = Bott(n, p, q, m) + Bott(n, p-1, q, m) - Binomial(n+1, p)*LineBundle(n, m-p)[q]
				}
				if Characteristic(defect) != 0 {
					t.Errorf("n = %d, p = %d, m = %d: the characteristic is not additive", n, p, m)
				}
			}
		}
	}
}

func TestKoszul(t *testing.T) {
	for _, prime := range []int{2, 3, 5} {
		for n := 1; n <= 3; n++ {
			for p := 0; p <= n; p++ {
				for m := 0; m <= 5; m++ {
					want := Bott(n, p, 0, m)
					if got := KoszulKernel(prime, n, p, m); got != want {
						t.Errorf("p = %d: kernel for n = %d, p = %d, m = %d is %d, want %d", prime, n, p, m, got, want)
					}
				}
			}
		}
	}
}

func TestSplit(t *testing.T) {
	one := Laurent{0: 1}
	cases := []struct {
		m    [][]Laurent
		want []int
	}{
		{[][]Laurent{{{1: 1}, {}}, {{}, {-1: 1}}}, []int{1, -1}},
		{[][]Laurent{{{-1: 1}, one}, {{}, {1: 1}}}, []int{0, 0}},
		{[][]Laurent{{{1: 1}, one}, {{}, {-1: 1}}}, []int{1, -1}},
		{[][]Laurent{{{-2: 1}, one, {}}, {{}, {1: 1}, one}, {{}, {}, {4: 1}}}, []int{3, 0, 0}},
	}
	for _, c := range cases {
		if got := Split(7, c.m); !slices.Equal(got, c.want) {
			t.Errorf("Split(%v) = %v, want %v", c.m, got, c.want)
		}
	}
}

// All extensions of O(3) by O(-3) over F_7: the middle has the matrix with the rows (t^-3, f) and (0, t^3), and f has
// the exponents -2, ..., 2.
func TestExtensions(t *testing.T) {
	count := map[int]int{}
	for c := range 7 * 7 * 7 * 7 * 7 {
		f := Laurent{}
		for e, x := -2, c; e <= 2; e, x = e+1, x/7 {
			if x%7 != 0 {
				f[e] = x % 7
			}
		}
		s := Split(7, [][]Laurent{{{-3: 1}, f}, {{}, {3: 1}}})
		if s[0]+s[1] != 0 {
			t.Fatalf("degree of %v is not 0", s)
		}
		count[s[0]]++
	}
	want := map[int]int{0: 14406, 1: 2352, 2: 48, 3: 1}
	for a, n := range want {
		if count[a] != n {
			t.Errorf("type (%d, %d) occurs %d times, want %d", a, -a, count[a], n)
		}
	}
}

// All matrices (t^-3, f; 0, t^3) over F_7 with exponents of f from -2 to 2.
// The type is (3-r, r-3), where r is the rank of the matrix (c_{j-i}).
func TestAllTypes(t *testing.T) {
	const prime = 7
	counts := map[int]int{}
	for code := 0; code < 7*7*7*7*7; code++ {
		c := make([]int, 5) // c[e+2] is the coefficient of t^e
		f := Laurent{}
		for i, rest := 0, code; i < 5; i, rest = i+1, rest/7 {
			c[i] = rest % 7
			if c[i] != 0 {
				f[i-2] = c[i]
			}
		}
		got := Split(prime, [][]Laurent{{{-3: 1}, f}, {{}, {3: 1}}})
		if got[0]+got[1] != 0 {
			t.Fatalf("degree of %v is not 0: %v", f, got)
		}
		m := [][]int{{c[2], c[3], c[4]}, {c[1], c[2], c[3]}, {c[0], c[1], c[2]}}
		det := m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) -
			m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) +
			m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
		if (det%prime != 0) != (got[0] == 0) {
			t.Fatalf("type of %v is %v, determinant %d", f, got, det)
		}
		counts[got[0]]++
	}
	want := map[int]int{0: 14406, 1: 2352, 2: 48, 3: 1}
	if !maps.Equal(counts, want) {
		t.Errorf("counts are %v, want %v", counts, want)
	}
}
