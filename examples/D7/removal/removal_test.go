package removal

import (
	"math"
	"math/bits"
	"math/rand"
	"slices"
	"testing"
)

var roth = []int{0, 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 10}

func hasProgression(a []int) bool {
	for _, x := range a {
		for _, y := range a {
			if x < y && slices.Contains(a, 2*y-x) {
				return true
			}
		}
	}
	return false
}

func TestProgressionFree(t *testing.T) {
	best := ProgressionFree(30)
	for n, want := range roth {
		a := Members(best[n])
		if len(a) != want || hasProgression(a) || len(a) > 0 && a[len(a)-1] > n {
			t.Errorf("n = %d: %v, want size %d", n, a, want)
		}
	}
	t.Log(Members(best[9]), Members(best[14]), Members(best[20]), len(Members(best[30])))
	// a second way for n <= 20: all subsets
	for n := 1; n <= 20; n++ {
		size := 0
		for s := uint64(0); s < 1<<n; s++ {
			if k := bits.OnesCount64(s); k > size && !hasProgression(Members(s)) {
				size = k
			}
		}
		if size != roth[n] {
			t.Errorf("all subsets, n = %d: %d", n, size)
		}
	}
}

func TestSystems(t *testing.T) {
	// all systems of the construction with at most 15 points: m = 1, 3, 5
	for _, m := range []int{1, 3, 5} {
		for s := 1; s < 1<<m; s++ {
			var a []int
			for i := 0; i < m; i++ {
				if s>>i&1 == 1 {
					a = append(a, i)
				}
			}
			tr := Triples(m, a)
			free := ModuloFree(m, a)
			if len(tr) != m*len(a) || SixPoints(tr) != free || OneTriangle(3*m, tr) != free {
				t.Errorf("m = %d, a = %v", m, a)
			}
		}
	}
	// the largest systems with m <= 15, and the example
	want := map[int]int{1: 1, 3: 2, 5: 2, 7: 3, 9: 4, 11: 4, 13: 4, 15: 4, 17: 5, 19: 6}
	for m := 1; m <= 19; m += 2 {
		a := LargestModulo(m)
		tr := Triples(m, a)
		t.Log(m, a, len(tr), 3*m, float64(len(tr))/float64(9*m*m))
		if len(a) != want[m] || !SixPoints(tr) || !OneTriangle(3*m, tr) {
			t.Errorf("m = %d: %v", m, a)
		}
		if len(a) < roth[(m+1)/2] || len(a) > roth[m] {
			t.Errorf("m = %d: the bounds with r_3", m)
		}
	}
	tr := Triples(9, []int{1, 2, 4, 5})
	if len(tr) != 36 || !SixPoints(tr) || !OneTriangle(27, tr) {
		t.Error("the example with 36 triples")
	}
	if SixPoints(Triples(9, []int{1, 2, 3})) {
		t.Error("1, 2, 3 is a progression")
	}
}

func TestMostTriples(t *testing.T) {
	for n, want := range []int{3: 1, 4: 2, 5: 2, 6: 2, 7: 3, 8: 4, 9: 6} {
		if n >= 3 {
			if got := MostTriples(n); got != want {
				t.Errorf("f(%d; 6, 3) = %d, want %d", n, got, want)
			}
		}
	}
}

func hasCorner(n int, s uint64, both bool) bool {
	in := func(x, y int) bool { return x >= 0 && x < n && y >= 0 && y < n && s>>(y*n+x)&1 == 1 }
	for x := 0; x < n; x++ {
		for y := 0; y < n; y++ {
			for d := 1 - n; d < n; d++ {
				if (d > 0 || d < 0 && both) && in(x, y) && in(x+d, y) && in(x, y+d) {
					return true
				}
			}
		}
	}
	return false
}

func TestCorners(t *testing.T) {
	want := map[bool][]int{false: {0, 1, 3, 7, 11, 17, 22}, true: {0, 1, 3, 6, 10, 14, 20}}
	for _, both := range []bool{false, true} {
		for n := 1; n <= 6; n++ {
			s := CornerFree(n, both)
			if bits.OnesCount64(s) != want[both][n] || hasCorner(n, s, both) {
				t.Errorf("n = %d, both = %v: %b", n, both, s)
			}
			if n <= 4 { // a second way: all subsets
				for u := uint64(0); u < 1<<(n*n); u++ {
					if bits.OnesCount64(u) > want[both][n] && !hasCorner(n, u, both) {
						t.Fatalf("n = %d, both = %v: %b is larger", n, both, u)
					}
				}
			}
		}
	}
}

func TestTester(t *testing.T) {
	rnd := rand.New(rand.NewSource(1))
	if !Accept(Tripartite(30, 30, 0), 20, rnd) {
		t.Error("a bipartite graph must be accepted")
	}
	g := Tripartite(20, 90, 90)
	for _, q := range []int{3, 6, 12, 24} {
		reject := 0
		for i := 0; i < 4000; i++ {
			if !Accept(g, q, rnd) {
				reject++
			}
		}
		got, want := float64(reject)/4000, Seen([3]float64{0.1, 0.45, 0.45}, q)
		t.Log(q, got, want)
		if math.Abs(got-want) > 0.04 {
			t.Errorf("q = %d: %f, want %f", q, got, want)
		}
	}
}
