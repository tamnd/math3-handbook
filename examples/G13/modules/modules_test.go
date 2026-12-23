package modules

import (
	"math"
	"math/rand/v2"
	"reflect"
	"testing"
)

var one, x, y, z = Poly{{}: 1}, Poly{{1, 0, 0}: 1}, Poly{{0, 1, 0}: 1}, Poly{{0, 0, 1}: 1}

func minus(f Poly, p int) Poly {
	g := Poly{}
	for e, c := range f {
		g[e] = (p - c) % p
	}
	return g
}

func sizes(strata [][][2]int) []int {
	var n []int
	for _, s := range strata {
		n = append(n, len(s))
	}
	return n
}

func TestOpening(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7, 11} {
		got := Strata([][]Poly{{y}, {minus(x, p)}}, p)
		if n := sizes(got); !reflect.DeepEqual(n, []int{0, p*p - 1, 1}) {
			t.Errorf("p = %d: sizes %v", p, n)
		}
		if got[2][0] != [2]int{0, 0} {
			t.Errorf("p = %d: rank 2 at %v", p, got[2])
		}
	}
}

func TestStrata(t *testing.T) {
	phi := [][]Poly{{x, y, one}, {y, one, x}, {one, x, y}}
	want := map[int][]int{2: {1, 2, 1, 0}, 3: {6, 2, 1, 0}, 5: {19, 5, 1, 0}, 7: {31, 15, 3, 0}, 11: {109, 11, 1, 0}, 13: {133, 33, 3, 0}}
	for p, w := range want {
		if n := sizes(Strata(phi, p)); !reflect.DeepEqual(n, w) {
			t.Errorf("p = %d: sizes %v, want %v", p, n, w)
		}
	}
}

func binomial(n, k int) int {
	if n < k {
		return 0
	}
	b := 1
	for i := range k {
		b = b * (n - i) / (i + 1)
	}
	return b
}

func TestDim(t *testing.T) {
	const p = 5
	for d := -2; d <= 6; d++ {
		// The ideal of the point (1 : 0 : 0) in the plane.
		want := max(binomial(d+2, 2)-1, 0)
		if got := Dim([][]Poly{{z}, {minus(y, p)}}, []int{1, 1}, []int{2}, 2, d, p); got != want {
			t.Errorf("ideal, d = %d: %d, want %d", d, got, want)
		}
		// S modulo the third power of (x_0, x_1), on the line.
		want = max(d+1, 0)
		if d >= 3 {
			want = 0
		}
		cubes := []Poly{{{3, 0, 0}: 1}, {{2, 1, 0}: 1}, {{1, 2, 0}: 1}, {{0, 3, 0}: 1}}
		if got := Dim([][]Poly{cubes}, []int{0}, []int{3, 3, 3, 3}, 1, d, p); got != want {
			t.Errorf("large degrees, d = %d: %d, want %d", d, got, want)
		}
		// No relations: S(2) on a point.
		want = 0
		if d >= -2 {
			want = 1
		}
		if got := Dim([][]Poly{{}}, []int{-2}, nil, 0, d, p); got != want {
			t.Errorf("free, d = %d: %d, want %d", d, got, want)
		}
	}
}

// count returns the number of the m by n matrices of rank r over F_p.
func count(m, n, r, p int) float64 {
	q := func(k int) float64 { return math.Pow(float64(p), float64(k)) }
	c := 1.0
	for i := range r {
		c *= (q(m) - q(i)) * (q(n) - q(i)) / (q(r) - q(i))
	}
	return c
}

func TestRandom(t *testing.T) {
	random := rand.New(rand.NewPCG(8, 13))
	const trials = 2000
	for _, size := range [][2]int{{2, 2}, {2, 3}, {3, 3}} {
		m, n := size[0], size[1]
		for _, p := range []int{3, 5, 7} {
			sum := make([]int, m+1)
			for range trials {
				phi := make([][]Poly, m)
				for i := range phi {
					for range n {
						phi[i] = append(phi[i], Poly{{}: random.IntN(p), {1, 0, 0}: random.IntN(p), {0, 1, 0}: random.IntN(p)})
					}
				}
				for r, s := range Strata(phi, p) {
					sum[r] += len(s)
				}
			}
			for r, s := range sum {
				mean := float64(s) / trials
				want := float64(p*p) * count(m, n, m-r, p) / math.Pow(float64(p), float64(m*n))
				t.Logf("%d by %d, p = %d, rank %d: mean %.3f, expected %.3f", m, n, p, r, mean, want)
				if math.Abs(mean-want) > 0.5 {
					t.Errorf("%d by %d, p = %d, rank %d: mean %.3f, expected %.3f", m, n, p, r, mean, want)
				}
			}
		}
	}
}
