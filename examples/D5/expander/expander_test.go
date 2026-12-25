package expander

import (
	"math/rand/v2"
	"slices"
	"sync"
	"sync/atomic"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/golay"
	"github.com/tamnd/math3-handbook/examples/D5/linear"
)

// lines returns the graph of ex:expc-lines. The positions are the points (x, y) of the plane over F_p, and the checks
// are the lines of the slopes 0, ..., c-1.
func lines(p, c int) *Graph {
	var left [][]int
	for x := range p {
		for y := range p {
			var checks []int
			for i := range c {
				checks = append(checks, i*p+(y+i*x)%p)
			}
			left = append(left, checks)
		}
	}
	return New(p*c, left)
}

func seeded() *rand.Rand { return rand.New(rand.NewPCG(1, 0)) }

// word returns the word of length n with the letter 1 at the given positions.
func word(n int, ones ...int) []bool {
	y := make([]bool, n)
	for _, i := range ones {
		y[i] = true
	}
	return y
}

func weight(y []bool) int {
	w := 0
	for _, b := range y {
		if b {
			w++
		}
	}
	return w
}

// The text: all sets of at most 6 points expand by more than 3/4, so the flips correct all patterns of 3 errors.
func TestLines(t *testing.T) {
	g := lines(13, 11)
	if n, r := len(g.Left), Rank(g); n != 169 || len(g.Right) != 143 || r != 133 {
		t.Fatalf("n = %d, rank %d", n, r)
	}
	for s := 1; s <= 6; s++ {
		if bad := LossySets(g, s, (11*s+3)/4); len(bad) > 0 {
			t.Fatalf("size %d: %v does not expand", s, bad[0])
		}
	}
	// all patterns with the largest position a, for each a
	var wg sync.WaitGroup
	var patterns atomic.Int64
	for a := range 169 {
		wg.Go(func() {
			try := func(e ...int) {
				y := word(169, e...)
				trace := Flip(g, y)
				if weight(y) != 0 || trace[len(trace)-1] != 0 || len(trace)-1 > trace[0] {
					t.Errorf("errors at %v: %v", e, trace)
				}
				patterns.Add(1)
			}
			try(a)
			for b := range a {
				try(a, b)
				for c := range b {
					try(a, b, c)
				}
			}
		})
	}
	wg.Wait()
	if n := patterns.Load(); n != 169+14196+790244 {
		t.Error(n)
	}
}

func TestSevenFour(t *testing.T) {
	g := New(3, [][]int{{0}, {1}, {0, 1}, {2}, {0, 2}, {1, 2}, {0, 1, 2}})
	for i := range 7 {
		y := word(7, i)
		t.Log(i+1, Flip(g, y), y)
	}
	// exr:expc-flip-seven: an error at position 7 ends at another codeword
	y := word(7, 6)
	if tr := Flip(g, y); !slices.Equal(tr, []int{3, 2, 1, 0}) || !slices.Equal(y, word(7, 0, 1, 3, 6)) {
		t.Error(tr, y)
	}
}

func TestRegular(t *testing.T) {
	rng := seeded()
	for _, k := range [][3]int{{24, 3, 6}, {1000, 5, 10}, {1000, 4, 8}, {60, 3, 5}, {10, 5, 10}, {12, 1, 12}} {
		n, c, d := k[0], k[1], k[2]
		for range 5 {
			g := Regular(n, c, d, rng)
			for _, checks := range g.Left {
				if s := slices.Compact(slices.Sorted(slices.Values(checks))); len(s) != c {
					t.Fatal("double edge")
				}
			}
			for _, positions := range g.Right {
				if len(positions) != d {
					t.Fatal("degree", len(positions))
				}
			}
			r := Rank(g)
			if r > n*c/d || c%2 == 0 && r > n*c/d-1 { // prop:expc-ldpc-rate
				t.Fatal("rank", r)
			}
		}
	}
}

// The graph of fig:expc-ldpc.
func TestSmall(t *testing.T) {
	t.Log(Regular(24, 3, 6, seeded()).Left)
}

// subsets calls f with every set of s elements of 0, ..., n-1.
func subsets(n, s int, f func([]int)) {
	set := make([]int, 0, s)
	var rec func(int)
	rec = func(from int) {
		if len(set) == s {
			f(set)
			return
		}
		for i := from; i < n; i++ {
			set = append(set, i)
			rec(i + 1)
			set = set[:len(set)-1]
		}
	}
	rec(0)
}

func TestLossySets(t *testing.T) {
	rng := seeded()
	for range 5 {
		g := Random(12, 9, 4, rng)
		for s := 1; s <= 5; s++ {
			for loss := range 4 * s {
				want := 0
				subsets(12, s, func(set []int) {
					if 4*s-len(neighbours(g, set)) >= loss {
						want++
					}
				})
				if got := len(LossySets(g, s, loss)); got != want {
					t.Fatalf("size %d, loss %d: %d sets, not %d", s, loss, got, want)
				}
			}
		}
	}
}

func rows(g *Graph) [][]int {
	h := make([][]int, len(g.Right))
	for j, positions := range g.Right {
		h[j] = make([]int, len(g.Left))
		for _, i := range positions {
			h[j][i] = 1
		}
	}
	return h
}

// The proof of prop:expc-good: the checks on at most d positions, |N(S)|, and the code of the split graph.
func TestSplit(t *testing.T) {
	rng := seeded()
	g := Random(300, 75, 5, rng)
	h := Split(g, 40)
	if len(h.Right) > 75+300*5/40 {
		t.Error(len(h.Right))
	}
	for _, positions := range h.Right {
		if len(positions) > 40 {
			t.Error(len(positions))
		}
	}
	for range 1000 {
		set := rng.Perm(300)[:1+rng.IntN(50)]
		if len(neighbours(h, set)) < len(neighbours(g, set)) {
			t.Fatal(set)
		}
	}
	both := make([][]int, 300)
	for i := range both {
		both[i] = slices.Clone(h.Left[i])
		for _, j := range g.Left[i] {
			both[i] = append(both[i], len(h.Right)+j)
		}
	}
	if Rank(New(len(h.Right)+75, both)) != Rank(h) {
		t.Error("the split code is not a part of the code")
	}
}

func TestGraphOfText(t *testing.T) {
	g := Regular(1000, 5, 10, seeded())
	if Rank(g) != 500 {
		t.Error("rank")
	}
	for s, want := range map[int]int{1: 5, 2: 7, 3: 10, 4: 13} { // exact values; also 5: 16 and 6: 19
		if got, _ := MinNeighbours(g, s); got != want {
			t.Error(s, got)
		}
	}
	if sets := LossySets(g, 2, 3); len(sets) != 1 || !slices.Equal(sets[0], []int{709, 861}) {
		t.Error(sets)
	}
	y := word(1000, 861) // the text counts this position as 862
	trace := Flip(g, y)
	t.Log("one error at 861:", trace, "wrong at the end:", weight(y))
	for i := range 1000 {
		y := word(1000, i)
		if Flip(g, y); (weight(y) == 0) == (i == 861) {
			t.Error(i)
		}
	}
}

// The experiment of fig:expc-success, with two runs for fig:expc-flip.
func TestSuccess(t *testing.T) {
	rng := seeded()
	g := Regular(1000, 5, 10, rng)
	var corrected []int
	for e := 1; e <= 60; e++ {
		ok := 0
		for k := range 1000 {
			y := word(1000, rng.Perm(1000)[:e]...)
			trace := Flip(g, y)
			if weight(y) == 0 {
				ok++
			} else if trace[len(trace)-1] == 0 {
				t.Error("another codeword")
			}
			if len(trace)-1 > trace[0] {
				t.Error("too many flips")
			}
			if k == 0 && (e == 25 || e == 50) {
				t.Log("run", e, trace, "wrong at the end:", weight(y))
			}
		}
		corrected = append(corrected, ok)
	}
	want := []int{999, 1000, 1000, 997, 994, 992, 997, 994, 994, 993, 992, 985, 989, 986, 989, 989, 986, 985, 980,
		978, 963, 965, 923, 908, 862, 805, 766, 700, 622, 527, 479, 386, 280, 236, 178, 101, 88, 54, 34, 22, 8, 5, 5,
		3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0}
	if !slices.Equal(corrected, want) {
		t.Error(corrected)
	}
}

// The table in the solution of exr:expc-compute. For each c the generator starts again with seed 1.
func TestDegrees(t *testing.T) {
	want := map[int][]int{3: {771, 408, 78, 1}, 4: {900, 592, 168, 9}, 5: {994, 965, 566, 13}, 6: {988, 964, 602, 26},
		7: {999, 988, 309, 0}}
	for c := 3; c <= 7; c++ {
		rng := seeded()
		g := Regular(1000, c, 2*c, rng)
		var corrected []int
		for e := 10; e <= 40; e += 10 {
			ok := 0
			for range 1000 {
				y := word(1000, rng.Perm(1000)[:e]...)
				if Flip(g, y); weight(y) == 0 {
					ok++
				}
			}
			corrected = append(corrected, ok)
		}
		if !slices.Equal(corrected, want[c]) {
			t.Error(c, corrected)
		}
	}
}

// The list of fig:expc-random: upper bounds for the smallest |N(S)|, from sets that Grow finds.
func TestGrow(t *testing.T) {
	for _, c := range []int{3, 5, 10} {
		g := Regular(1000, c, 2*c, seeded())
		best := Grow(g, []int{0}, 200)
		for i := 1; i < 1000; i++ {
			for k, v := range Grow(g, []int{i}, 200) {
				best[k] = min(best[k], v)
			}
		}
		t.Log(c, best)
	}
}

func TestTanner(t *testing.T) {
	var k8 [][2]int
	for u := range 8 {
		for v := u + 1; v < 8; v++ {
			k8 = append(k8, [2]int{u, v})
		}
	}
	h := Tanner(8, k8, golay.HammingCheck(2, 3))
	if len(h) != 24 || len(h[0]) != 28 {
		t.Fatal(len(h))
	}
	masks := make([]uint64, len(h))
	for r, row := range h {
		for j, v := range row {
			masks[r] |= uint64(v) << j
		}
	}
	g := linear.BinaryCheck(masks, 28) // a basis of the null space
	want := map[int]int{0: 1, 6: 1, 9: 4, 10: 4, 11: 4, 12: 3, 13: 8, 14: 14, 15: 8, 16: 3, 17: 4, 18: 4, 19: 4, 22: 1,
		28: 1}
	for j, w := range golay.BinaryWeights(g, 28) {
		if len(g) != 6 || w != want[j] {
			t.Error(j, w)
		}
	}
}
